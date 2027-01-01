"""Actual gateway image coordinator; no network, model, or paid generation."""
import asyncio,base64,io,json,zlib
from PIL import Image
import pytest
from test_sophia_gateway import connection
from sophia_visual import normalized_jpeg
from types import SimpleNamespace as NS

def jpeg(size=(240,240)):
    out=io.BytesIO();Image.new('RGB',size,(230,20,40)).save(out,'JPEG');return out.getvalue()
def frame(turn='turn',asset='a'*64,ident='frame'):
    return {'type':'visual_response','turn_id':turn,'data':{'presentation':{'id':ident,'images':[{'asset_id':asset}], 'metadata':{'state':'ready'}}}}
def events(c):return [json.loads(s) for s in c.device.sent if isinstance(s,str)]
async def configured():
    c=connection();v=c.visual;v.configure({'host_stream':{'image_display':1}});v.invalidate('turn')
    v.context_received({'context':2,'accepting':True});v.loader=lambda asset:asyncio.sleep(0,result=jpeg());return c,v
async def sent(v):
    for _ in range(200):
        if v.stats['status'] in {'awaiting_render','failed'}:return
        await asyncio.sleep(.01)
    pytest.fail('bounded image transfer stalled')
async def finish(c):
    for task in list(c.tasks):task.cancel()
    await asyncio.gather(*list(c.tasks),return_exceptions=True)

def test_cached_jpeg_wire_crc_and_real_ack_only_then_presented():
    async def run():
        c,v=await configured()
        try:
            v.offer(frame());await sent(v);wire=events(c)
            assert wire[0]['type']=='gobot_host_image_begin' and wire[-1]['type']=='gobot_host_image_end'
            data=b''.join(base64.b64decode(w['data']) for w in wire[1:-1])
            assert len(data)==wire[0]['bytes'] and zlib.crc32(data)==wire[0]['crc32']
            assert all(len(json.dumps(w))<4096 and c.token not in json.dumps(w) for w in wire)
            assert Image.open(io.BytesIO(data)).size==(240,240) and not v.stats['rendered']
            ack={'context':v.context,'revision':v.revision,'state':'decoded'}
            await v.receipt(ack);assert not v.stats['rendered']
            await v.receipt({**ack,'state':'rendered','evidence':'invented'});assert not v.stats['rendered']
            await v.receipt({**ack,'revision':True,'state':'rendered'});assert not v.stats['rendered']
            await v.receipt({**ack,'state':'rendered','evidence':'native_framebuffer_invalidated'})
            assert v.stats['rendered']
            commands=[json.loads(s) for s in c.brain.sent]
            assert commands[-1]['type']=='image_display_ack' and commands[-1]['turn_id']=='turn'
        finally:await finish(c)
    asyncio.run(run())

def test_old_firmware_and_wrong_turn_never_fetch_or_send():
    async def run():
        c=connection();v=c.visual;calls=[]
        async def load(a):calls.append(a);return jpeg()
        v.loader=load;v.configure({'host_stream':{'image_display':True}});v.invalidate('turn')
        v.offer(frame());await asyncio.sleep(0);assert not calls and not events(c) and not v.supported
        v.configure({'host_stream':{'image_display':1}});v.context_received({'context':2,'accepting':True})
        v.invalidate('other');v.offer(frame());await asyncio.sleep(0);assert not calls and not events(c)
        await finish(c)
    asyncio.run(run())

def test_new_question_cancels_slow_asset_and_old_ack():
    async def run():
        c,v=await configured();gate=asyncio.Event()
        async def load(a):await gate.wait();return jpeg()
        v.loader=load;v.offer(frame());await asyncio.sleep(.01);v.invalidate('new');gate.set()
        await asyncio.sleep(.02);assert not events(c)
        await v.receipt({'context':2,'revision':2,'state':'rendered','evidence':'native_framebuffer_invalidated'})
        assert not v.stats['rendered'];await finish(c)
    asyncio.run(run())

def test_local_listening_barrier_keeps_image_until_thinking_and_then_invalidates():
    async def run():
        c,v=await configured()
        try:
            v.context_received({'context':3,'accepting':False});v.offer(frame());await asyncio.sleep(.02)
            assert not events(c)
            v.context_received({'context':3,'accepting':True});await sent(v)
            before=len(events(c));v.context_received({'context':4,'accepting':False})
            v.invalidate('new-user-question')
            v.context_received({'context':4,'accepting':True});await asyncio.sleep(.03)
            assert len(events(c))==before and v.frame is None
        finally:await finish(c)
    asyncio.run(run())

def test_same_turn_idle_gap_retains_found_photo_and_resumes_under_new_native_context():
    async def run():
        c,v=await configured();gate=asyncio.Event()
        async def load(asset):await gate.wait();return jpeg()
        v.loader=load
        try:
            v.offer(frame());await asyncio.sleep(.01)
            v.context_received({'context':3,'accepting':False})
            assert v.frame is not None and v.turn=='turn' and not events(c)
            gate.set();v.context_received({'context':3,'accepting':True});await sent(v)
            assert all(e['context']==3 for e in events(c))
            assert events(c)[-1]['type']=='gobot_host_image_end'
        finally:await finish(c)
    asyncio.run(run())

@pytest.mark.parametrize('text',['Я хочу посмотреть на лису','Хочу увидеть лису'])
def test_natural_public_visual_desire_is_explicit_without_new_generation_permission(text):
    from gobot.presentation import PresentationDecision
    assert PresentationDecision().detect(text).kind=='image'
    assert PresentationDecision().detect('Не хочу посмотреть на лису') is None

@pytest.mark.parametrize('raw',[b'bad',b'x'*65537,jpeg((241,240))],ids=['corrupt','oversize','dimensions'])
def test_bad_assets_are_bounded(raw):
    with pytest.raises(Exception):normalized_jpeg(raw)

def test_missing_image_keeps_valid_stage_one_without_error_card():
    async def run():
        c,v=await configured()
        try:
            v.offer(frame());await sent(v);old=v.frame
            missing=frame(ident='missing');missing['data']['presentation']['images']=[]
            v.offer(missing);assert v.frame is old
            c.fence_interruption('test');assert v.frame is None
        finally:await finish(c)
    asyncio.run(run())

def test_real_turn_started_replaces_listening_previous_turn_for_visual_routing():
    async def run():
        c,v=await configured()
        try:
            await c.cloud_event({'type':'turn_started','turn_id':'new','data':{}})
            v.offer(frame());assert not events(c)
            v.offer(frame(turn='new'));await sent(v);assert events(c)
        finally:await finish(c)
    asyncio.run(run())

def test_brain_accepts_only_current_authorized_image_and_once():
    from gobot.realtime_ws_api import physical_image_receipt
    marks=[];turn=NS(id='turn',cancelled=False,visual_outcome={'asset_delivered':True,'frame_id':'frame','presented':False})
    s=NS(current=turn,timer_scope_authorized=lambda:True,mark_turn=lambda *args:marks.append(args))
    ack={'turn_id':'turn','frame_id':'frame','evidence':'native_framebuffer_invalidated'}
    for bad in [{**ack,'turn_id':'old'},{**ack,'frame_id':'old'},{**ack,'evidence':'decoded'}]:
        assert not physical_image_receipt(s,bad)
    s.timer_scope_authorized=lambda:False;assert not physical_image_receipt(s,ack)
    s.timer_scope_authorized=lambda:True;turn.cancelled=True;assert not physical_image_receipt(s,ack)
    turn.cancelled=False;assert physical_image_receipt(s,ack) and turn.visual_outcome['presented']
    assert not physical_image_receipt(s,ack) and len(marks)==1

def test_failed_asset_is_journalled_without_url_or_screen_error_and_voice_survives():
    async def run():
        c,v=await configured()
        async def fail(asset):raise ValueError('secret private upstream URL')
        v.loader=fail
        try:
            v.offer(frame());await sent(v)
            assert v.stats['status']=='failed' and not events(c) and c.output is None
            journal=[json.loads(s) for s in c.brain.sent]
            assert journal[-1]['reason']=='image_delivery_failed'
            assert 'secret' not in json.dumps(journal) and 'upstream' not in json.dumps(journal)
        finally:await finish(c)
    asyncio.run(run())

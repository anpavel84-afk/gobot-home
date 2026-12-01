"""Finite image-only hardware peer. No Brain/provider calls, speech, PCM storage.

Run only after owned production Gateway is stopped and device/Brain are idle.
Uses existing TLS/enrollment and the actual SophiaConnection/ESP JPEG decoder.
Synthetic color image proves transport/decode/render, not an assistant answer
or human LCD acceptance. Production Gateway must be restored by the caller.
"""
import argparse,asyncio,io,json,ssl,time,re,sqlite3
from pathlib import Path
from contextlib import suppress
from uuid import uuid4
from PIL import Image
from sophia_hardware_fixture import (ROOT,FixtureBrain,SophiaConnection,OpusOutput,
    authorize,validate_hello,serve,wait_until)

class ImageBrain(FixtureBrain):
    async def send(self,raw):
        if isinstance(raw,str):
            obj=json.loads(raw)
            if obj.get('type')=='image_display_ack':
                self.report['image_receipt']=True;return
            if obj.get('type')=='telemetry' and obj.get('event')=='visual_delivery':return
        await super().send(raw)

def sample():
    image=Image.new('RGB',(240,240));image.putdata([(x,round(y*.9),90) for y in range(240) for x in range(240)])
    out=io.BytesIO();image.save(out,'JPEG');return out.getvalue()

async def run(args):
    if not args.execute or not 30<=args.seconds<=120:raise ValueError('bounded_explicit_fixture_required')
    config=json.loads(args.config.read_text(encoding='utf-8'))
    if config.get('port')!=18789 or config.get('brain_url')!='http://127.0.0.1:18781':raise ValueError('existing_config_required')
    report={'real_provider_calls':0,'raw_audio_saved':False,'human_acceptance':False,'synthetic_tone_seconds':3,
        'synthetic_image':True,'errors':[],'image_receipt':False,'pass':False,
        'empty_fixture_transports':0,'fixture_pcm24_samples':0,'actual_wake_events':0,
        'playback_started':[],'whole_playback_finished':[],'segments_finished':[],'capture_floors':[]}
    cached=None
    if args.asset:
        if not re.fullmatch('[a-f0-9]{64}',args.asset):raise ValueError('invalid_cached_asset')
        database=ROOT/'data/visual-cache/index.sqlite'
        with sqlite3.connect(database.resolve().as_uri()+'?mode=ro',uri=True) as db:
            row=db.execute('select metadata from assets where id=? and expires>?',(args.asset,time.time())).fetchone()
        if not row or not any(host in json.loads(row[0]).get('source_url','') for host in
            ('https://commons.wikimedia.org/','https://www.flickr.com/','https://flickr.com/','https://openverse.org/')):
            raise ValueError('unexpired_public_source_asset_required')
        cached=ROOT/'data/visual-cache'/(args.asset+'-device.jpg')
        if cached.is_symlink() or not cached.is_file() or cached.stat().st_size>65536:raise ValueError('invalid_cached_asset_file')
    done=asyncio.Event();attempted=False
    async def handler(ws):
        nonlocal attempted
        if ws.request.path!='/xiaozhi/v1/' or not authorize(ws.request.headers,config):
            await ws.close(1008,'enrolled_device_required');return
        if attempted:await ws.close(1013,'one_image_fixture_attempt');return
        attempted=True;brain=ImageBrain(report)
        c=SophiaConnection(config,'',session_id='image-fixture-'+uuid4().hex,
            conversation_id='image-fixture',encoder_factory=OpusOutput,connector=lambda *a,**k:brain)
        task=tone_task=None
        try:
            hello=json.loads(await asyncio.wait_for(ws.recv(),8))
            task=asyncio.create_task(c.run(ws,hello,validate_hello))
            await wait_until(lambda:c.cloud_ready.is_set() and c.stats['received_packets']>=3,15)
            if not c.visual.supported:raise ValueError('native_image_capability_missing')
            await c.cloud_event({'type':'turn_started','turn_id':'fixture-turn','data':{}})
            await c.screen('thinking','Локальная проверка изображения. Без облака.')
            await wait_until(lambda:c.visual.accepting,5)
            load_gate=asyncio.Event()
            if not args.pause_image:load_gate.set()
            async def load(asset):
                await load_gate.wait()
                return sample()
            c.visual.loader=load
            offer={'type':'visual_response','turn_id':'fixture-turn','data':{'presentation':{
                'id':'fixture-image','images':[{'asset_id':'a'*64}], 'metadata':{'state':'ready','image_fit':'contain'}}}}
            await c.cloud_event(offer)
            if args.pause_image:
                await wait_until(lambda:c.visual.stats['status']=='loading',3)
                await c.screen('ready')
                await wait_until(lambda:not c.visual.accepting,5)
                if c.visual.frame is None:raise ValueError('same_turn_picture_lost_at_idle_gap')
                report['same_turn_idle_gap_retained']=True
                await c.screen('thinking')
                await wait_until(lambda:c.visual.accepting,5)
            tone_task=asyncio.create_task(brain.sound('image-fixture-tone',3))
            await wait_until(lambda:c.output is not None,5)
            load_gate.set()
            await wait_until(lambda:c.visual.stats['rendered'] and report['image_receipt'],12)
            report['native_image']=dict(c.visual.stats)
            report['image_during_output']=c.output is not None
            if cached:
                async def cached_load(asset):return await asyncio.to_thread(cached.read_bytes)
                c.visual.loader=cached_load
                await c.cloud_event({'type':'visual_response','turn_id':'fixture-turn','data':{'presentation':{
                    'id':'fixture-cached-photo','images':[{'asset_id':args.asset}], 'metadata':{'state':'ready','image_fit':'cover'}}}})
                await wait_until(lambda:c.visual.pending and c.visual.pending['frame_id']=='fixture-cached-photo'
                    and c.visual.stats['rendered'] and c.visual.stats.get('status')=='rendered',12)
                report['cached_public_photo_rendered']=True
                report['native_refinement']=dict(c.visual.stats)
                report['refinement_during_output']=c.output is not None
            count=c.stats['received_packets'];await asyncio.sleep(.5)
            if c.stats['received_packets']<=count:raise ValueError('capture_stalled_during_image')
            await tone_task
            await wait_until(lambda:'image-fixture-tone' in report['whole_playback_finished'],10)
            await c.screen('ready')
            await wait_until(lambda:not c.visual.accepting,5)
            report['local_clear_confirmed']=True;report['pass']=True
        except Exception as error:report['errors'].append(type(error).__name__+':'+str(error)[:80])
        finally:
            if tone_task:tone_task.cancel();await asyncio.gather(tone_task,return_exceptions=True)
            if task:task.cancel();await asyncio.gather(task,return_exceptions=True)
            with suppress(Exception):await ws.close()
            done.set()
    tls=ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER);tls.minimum_version=ssl.TLSVersion.TLSv1_2
    tls.load_cert_chain(args.config.parent/'server.pem',args.config.parent/'server.key')
    async with serve(handler,config['bind'],18789,ssl=tls,max_size=16384,max_queue=8,
        ping_interval=20,ping_timeout=10,compression=None):
        with suppress(TimeoutError):await asyncio.wait_for(done.wait(),args.seconds)
    args.report.parent.mkdir(exist_ok=True,parents=True)
    args.report.write_text(json.dumps(report,indent=2),encoding='utf-8')
    print(json.dumps(report));return 0 if report['pass'] else 1
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--config',type=Path,default=ROOT/'data/hardware/gobot-v1/gateway.json')
    p.add_argument('--report',type=Path,required=True);p.add_argument('--seconds',type=int,default=100)
    p.add_argument('--asset',help='Optional unexpired public-source cached photo for Stage 2; no fetch/generation')
    p.add_argument('--pause-image',action='store_true',help='Reproduce same-turn idle gap during a delayed asset read')
    p.add_argument('--execute',action='store_true');raise SystemExit(asyncio.run(run(p.parse_args())))

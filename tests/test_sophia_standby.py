"""Real standby coordinators, inert IO; no speech/model/device operations."""
import asyncio,copy,json
from types import SimpleNamespace as NS
import pytest
from gobot.direct_standby import DirectStandby
from gobot.standby_contract import valid_snapshot
from gobot.device_contract import WeatherPreferences
from test_sophia_gateway import connection

def events(socket):return [json.loads(item) for item in socket.sent if isinstance(item,str)]

def snapshot(**changes):
    return {'revision':1,'utc':1795956060,'utc_offset_minutes':-180,'weather_available':True,
        'temperature_tenths':242,'weather_icon':1,'observed_at':1795956060,**changes}

@pytest.mark.parametrize('changes',[{'revision':True},{'utc':float('nan')},{'utc_offset_minutes':-900},
    {'weather_available':1},{'observed_at':1795956060-1801},{'temperature_tenths':701},
    {'weather_icon':8},{'url':'https://untrusted.test'},{'weather_available':False}])
def test_strict_wire_cannot_carry_actions_or_invalid_fields(changes):
    assert not valid_snapshot(snapshot(**changes))

def fake():
    now=[1795956060.];mono=[1000.];events=[];calls=[];records=[]
    place=WeatherPreferences(enabled=True,location_name='Fixture Home',latitude=1,longitude=2)
    async def current(p):
        calls.append((p.latitude,p.longitude))
        return {'temperature':24.2,'observed_at':now[0],'timezone':'America/Sao_Paulo','weather_code':2}
    s=NS(source='device',attached=True,closed=False,timer_scope_authorized=lambda:True,
        offer=NS(device_id='board',client_id='board'),
        manager=NS(brain=NS(configuration=NS(devices=NS(scoped_owner=lambda *a:'scope',profile=lambda owner:NS(weather=place)),weather=NS(current=current))),
            journal=NS(session_event=lambda *a:records.append(a[-1]))),
        capabilities=NS(enabled_now=lambda name:True),memory_flow=NS(archive_configuration={'policy':{'timezone':'America/Sao_Paulo'}}),
        spawn=asyncio.create_task,emit=lambda kind,**data:events.append((kind,data)))
    return s,DirectStandby(s,clock=lambda:now[0],monotonic=lambda:mono[0]),now,mono,events,calls,place

def test_clock_weather_has_bounded_source_poll_and_no_voice_or_tools():
    async def run():
        s,d,now,mono,events,calls,place=fake()
        d.configure({'type':'standby_capabilities','display_supported':False})
        d.tick();assert d.task is None and not events and not calls
        d.configure({'type':'standby_capabilities','display_supported':True});await d.task
        assert valid_snapshot(events[-1][1]) and events[-1][1]['utc_offset_minutes']==-180
        assert events[-1][1]['temperature_tenths']==242 and len(calls)==1
        now[0]+=60;mono[0]+=60;d.tick();await d.task
        assert len(calls)==1 and len(events)==2
        s.capabilities.enabled_now=lambda name:False
        now[0]+=60;mono[0]+=60;d.tick();await d.task
        assert not events[-1][1]['weather_available'] and len(calls)==1
        assert all(kind=='standby_snapshot' for kind,data in events)
        assert 'Fixture Home' not in json.dumps(events) and 'latitude' not in json.dumps(events)
        assert d.receipt({'type':'standby_display_ack','revision':d.revision,'rendered':True,'evidence':'native_framebuffer_invalidated'})
        assert not d.receipt({'type':'standby_display_ack','revision':1,'rendered':True,'evidence':'native_framebuffer_invalidated'})
        d.detach();assert d.cached is None and not d.stats['supported']
    asyncio.run(run())

def test_profile_change_during_source_wait_cannot_publish_previous_home():
    async def run():
        s,d,now,mono,events,calls,place=fake();gate=asyncio.Event()
        async def slow(p):
            await gate.wait();return {'temperature':25,'observed_at':now[0],'weather_code':0}
        s.manager.brain.configuration.weather.current=slow
        d.configure({'type':'standby_capabilities','display_supported':True})
        await asyncio.sleep(.01)
        place.location_name='Changed Home';gate.set();await d.task
        assert not events and d.cached is None
    asyncio.run(run())

def test_browser_or_revoked_scope_never_starts_standby_source():
    async def run():
        s,d,now,mono,events,calls,place=fake();s.source='browser'
        d.configure({'type':'standby_capabilities','display_supported':True});assert d.task is None
        s.source='device';s.timer_scope_authorized=lambda:False;d.tick()
        assert d.task is None and not calls
    asyncio.run(run())

def test_gateway_requires_negotiation_and_matching_render_ack_without_audio_changes():
    async def run():
        c=connection();d=c.standby
        await d.snapshot(snapshot());assert not c.device.sent
        d.configure({'host_stream':{'standby_display':True}});assert not d.supported
        d.configure({'host_stream':{'standby_display':1}})
        await d.announce();assert events(c.brain)[-1]['type']=='standby_capabilities'
        await c.cloud_event({'type':'standby_snapshot','data':snapshot()})
        wire=events(c.device)[-1]
        assert wire['type']=='gobot_host_standby' and wire['session_id']==c.transport and wire['epoch']==c.epoch
        await d.snapshot(snapshot());assert len(c.device.sent)==1
        ack={**wire,'rendered':True,'evidence':'native_framebuffer_invalidated'}
        await d.receipt({**ack,'revision':True});assert not d.stats['rendered']
        await d.receipt(ack);assert events(c.brain)[-1]['type']=='standby_display_ack'
        assert not c.forward and c.output is None and c.ring.cursor is None
    asyncio.run(run())

def test_actual_terminal_can_enable_standby_without_paid_reply(tmp_path,settings):
    from test_owner_terminal_direct import setup_terminal
    from test_realtime_ws import cleanup
    async def run():
        original,board,manager,s,provider=await setup_terminal(tmp_path,settings)
        try:
            s.standby.configure({'type':'standby_capabilities','display_supported':True})
            await s.standby.task
            emitted=[e for e in s.events if e['type']=='standby_snapshot']
            assert emitted and valid_snapshot(emitted[-1]['data'])
            assert not any(e['type']=='response.create' for socket in provider.sockets for e in socket.sent)
            assert not s.input_open and not s.experts.jobs
        finally:await cleanup(original,board,manager)
    asyncio.run(run())

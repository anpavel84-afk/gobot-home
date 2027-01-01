"""Actual native tool path with temporary SQLite and fake relay/provider."""
import asyncio
import json

import pytest

from gobot.smart_home_relay import RelayConfig, RelayService
from test_sophia_relay import Relay, Store
from test_realtime_ws import cleanup
from test_unified_google_expert import setup


@pytest.mark.parametrize('actual,argument,permission,expected',[
    ('София, включи кондей','София, включи кондей',True,True),
    ('София, включи кондей','включи кондиционер',True,True),
    ('Расскажи о погоде','включи кондиционер',True,False),
    ('Не включай кондиционер','включи кондиционер',True,False),
    ('Включи кондиционер','включи кондиционер',False,False),
])
def test_native_requires_actual_command_and_live_owner_guard(tmp_path,settings,actual,argument,permission,expected):
    async def run():
        original,board,manager,s=await setup(tmp_path,settings)
        relay=Relay()
        config=RelayConfig('testClient0123456789','testSecret01234567890123456789012',
            'testDevice0123456789','eu',s.offer.device_id,s.offer.client_id)
        s.manager.brain.tools.relay=RelayService(s.manager.brain.memory,store=Store(config),client_factory=lambda _:relay)
        s.can_configure_device=lambda:permission
        async def no_response():pass
        s.response=no_response
        try:
            turn=await s.new_turn(query=actual)
            await s.tool('relay-1','gobot_tool',json.dumps({'query':argument}),turn)
            if expected:
                await s.tool('relay-2','gobot_tool',json.dumps({'query':argument}),turn)
                outputs=[json.loads(e['item']['output']) for e in s.ws.sent if e.get('item',{}).get('call_id')=='relay-1']
                assert outputs[0]['evidence']['verified']
                assert relay.sent==[True]
            else:assert not relay.sent and relay.reads==0
            assert not s.experts.jobs
        finally:await cleanup(original,board,manager)
    asyncio.run(run())


@pytest.mark.parametrize('mode,query,state',[
    ('fast','София, включи кондей',True),
    ('fast','Включи, комдей',True),
    ('expert','Выключи кондиционер',False),
    ('fast','Отключи кондей',False),
])
def test_input_executes_without_model_tool_and_preserves_mode(tmp_path,settings,mode,query,state):
    async def run():
        original,board,manager,s=await setup(tmp_path,settings)
        relay=Relay(initial=not state)
        config=RelayConfig('testClient0123456789','testSecret01234567890123456789012',
            'testDevice0123456789','eu',s.offer.device_id,s.offer.client_id)
        s.manager.brain.tools.relay=RelayService(s.manager.brain.memory,store=Store(config),client_factory=lambda _:relay)
        s.can_configure_device=lambda:True
        s.selected_mode=mode
        try:
            turn=await s.new_turn(query=query)
            assert relay.sent==[state]
            assert turn.mode_action_ack['executed'] and turn.mode_action_ack['text']
            assert s.selected_mode==mode and not s.experts.jobs
            await s.input_text(turn,query)
            assert relay.sent==[state]
        finally:await cleanup(original,board,manager)
    asyncio.run(run())


@pytest.mark.parametrize('query',['Очень.', 'Тофия.', 'Включи конвейер', 'ключи от машины','где ключи кондей','не ключи коней',
    '«ключи кондей»','ключи кондей через час','ключи кондей и свет','Россия. Включи кондей',
    'Не включай кондей','Если жарко, включи кондей'])
def test_ambiguous_or_nonimperative_speech_does_not_activate_relay(query):
    from gobot.quick_intents import resolve_quick
    quick=resolve_quick(query)
    assert quick is None or quick.slots.get('capability')!='smart_home.ekaza_air_conditioner'


@pytest.mark.parametrize('query,state',[
    ('София, включи тендей.',True),
    ('Ключи Кандей.',True),
    ('Ключи, конвей.',True),
    ('Включи Кандень.',True),
    ('Выключи конвей.',False),
    ('Ключи, кондей.',True),
    ('София, ключи, коней.',True),
    ('Ключи кондиционер',True),
    ('София, ключи кондёр',True),
    ('Выключи коней',False),
    ('Отключи кондей',False),
    ('София, выключи, пожалуйста, кондей.',False),
    ('Включи кондиционер',True),
])
def test_provisioned_terminal_without_general_settings_permission(tmp_path,settings,query,state):
    from test_owner_terminal_direct import setup_terminal
    async def run():
        original,board,manager,s,provider=await setup_terminal(tmp_path,settings)
        relay=Relay(initial=not state)
        config=RelayConfig('testClient0123456789','testSecret01234567890123456789012',
            'testDevice0123456789','eu',s.offer.device_id,s.offer.client_id)
        s.manager.brain.tools.relay=RelayService(s.manager.brain.memory,store=Store(config),client_factory=lambda _:relay)
        try:
            assert not s.can_configure_device()
            await s.admission(explicit_wake=True)
            turn=await s.new_turn(query=query)
            assert relay.sent==[state], getattr(turn,'mode_action_ack',None)
            assert turn.mode_action_ack['executed']
            await s.response()
            response=[e['response'] for e in s.ws.sent if e['type']=='response.create'][-1]
            assert response['tool_choice']=='none' and response['tools']==[]
            assert response['conversation']=='none'
            expected='Питание кондиционера '+('включено.' if state else 'выключено.')
            assert response['input']==[{'type':'message','role':'user','content':[
                {'type':'input_text','text':expected}]}]
            assert not s.can_configure_device()
        finally:await cleanup(original,board,manager)
    asyncio.run(run())

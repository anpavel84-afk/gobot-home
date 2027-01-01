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

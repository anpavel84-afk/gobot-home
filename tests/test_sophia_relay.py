"""Free relay transport, attribution, duplicate and uncertain-outcome checks."""
from dataclasses import replace
import json

import httpx
import pytest

from gobot.memory import Memory
from gobot.models import ChatRequest
from gobot.smart_home_relay import (RelayConfig, RelayConfigStore, RelayError,
    RelayService, TuyaRelayClient, relay_reply)


@pytest.fixture
def config():
    return RelayConfig('testClient0123456789', 'testSecret01234567890123456789012',
                       'testDevice0123456789', 'eu', 'spotpear-test', 'spotpear-test')


class Store:
    def __init__(self, config): self.config=config
    def load(self): return self.config


class Relay:
    def __init__(self, initial=False):
        self.state_value=initial;self.sent=[];self.reads=0;self.error=None;self.after_read=None
    def connect(self): pass
    def state(self):
        self.reads+=1
        if self.after_read:self.after_read()
        return self.state_value
    def set_state(self,state):
        self.sent.append(state)
        if self.error:raise self.error
        self.state_value=state


@pytest.fixture
def ready(config,tmp_path):
    memory=Memory(tmp_path/'db.sqlite')
    relay=Relay()
    service=RelayService(memory,store=Store(config),client_factory=lambda _:relay)
    req=ChatRequest(text='София, включи кондиционер',device_id='spotpear-test',client_id='spotpear-test',remember=False)
    return service,relay,req


def test_readback_and_duplicate_survive_service_restart(ready):
    service,relay,req=ready
    result=service.execute(req,'on',is_current=lambda:True)
    assert result['verified'] and relay.sent==[True] and relay.reads==2
    restarted=RelayService(service.memory,store=service.store,client_factory=lambda _:relay)
    assert restarted.execute(req,'on',is_current=lambda:True)['replayed']
    assert relay.sent==[True] and relay.reads==2
    assert not restarted.execute(req,'off',is_current=lambda:True)['executed']


def test_already_on_never_sends_a_toggle(ready):
    service,relay,req=ready;relay.state_value=True
    result=service.execute(req,'on',is_current=lambda:True)
    assert result['verified'] and not result['changed'] and not relay.sent


@pytest.mark.parametrize('change',[{'device_id':'other'},{'client_id':'other'},
    {'text':'не включай кондиционер'},{'text':'как сказать «включи кондиционер»'},
    {'text':'включи кондиционер и выключи свет'},{'text':'потом включи кондиционер'}])
def test_scope_or_noncommand_cannot_send(ready,change):
    service,relay,req=ready
    result=service.execute(req.model_copy(update=change),'on',is_current=lambda:True)
    assert not result['executed'] and relay.reads==0 and not relay.sent


@pytest.mark.parametrize('guard',[None,lambda:False])
def test_missing_or_cancelled_authority_cannot_send(ready,guard):
    service,relay,req=ready
    assert not service.execute(req,'on',is_current=guard)['executed']
    assert not relay.sent and not relay.reads


def test_stop_after_network_read_prevents_mutation(ready):
    service,relay,req=ready;current=[True]
    relay.after_read=lambda:current.__setitem__(0,False)
    result=service.execute(req,'on',is_current=lambda:current[0])
    assert not result['executed'] and not relay.sent


def test_unknown_write_is_never_automatically_retried(ready):
    service,relay,req=ready;relay.error=RelayError('relay_source_unavailable')
    result=service.execute(req,'on',is_current=lambda:True)
    assert not result['verified'] and result['command_may_have_been_sent']
    assert 'не подтверждено' in relay_reply(result)
    replay=service.execute(req,'on',is_current=lambda:True)
    assert replay['replayed'] and relay.sent==[True]


def test_stale_readback_is_not_success(ready):
    service,relay,req=ready
    relay.set_state=lambda state:relay.sent.append(state)
    result=service.execute(req,'on',is_current=lambda:True)
    assert not result['verified'] and result['reason']=='relay_state_unconfirmed'


def test_signed_transport_uses_fixed_host_and_minimal_boolean_command(config):
    requests=[];state=[False]
    def handler(request):
        requests.append(request)
        assert request.url.host=='openapi.tuyaeu.com'
        assert request.headers['sign_method']=='HMAC-SHA256'
        assert len(request.headers['sign'])==64
        if request.url.path=='/v1.0/token':result={'access_token':'testToken0123456789'}
        elif request.method=='POST':
            assert json.loads(request.content)=={'commands':[{'code':'switch_1','value':True}]}
            state[0]=True;result=True
        else:result={'id':config.device_id,'online':True,'category':'kg',
                     'status':[{'code':'switch_1','value':state[0]}],'local_key':'never-return-this'}
        return httpx.Response(200,json={'success':True,'result':result})
    client=TuyaRelayClient(config,transport=httpx.MockTransport(handler))
    client.connect();assert client.state() is False
    client.set_state(True);assert client.state() is True
    assert len(requests)==4


@pytest.mark.parametrize('result',[
    {'id':'wrong','online':True,'category':'kg','status':[]},
    {'online':False}, {'online':True,'category':'kg','status':[{'code':'switch_1','value':1}]},
    {'online':True,'category':'light','status':[{'code':'switch_1','value':True}]}])
def test_wrong_target_or_offline_or_untyped_state_rejected(config,result):
    result={'id':config.device_id,**result}
    client=TuyaRelayClient(config,transport=httpx.MockTransport(
        lambda _:httpx.Response(200,json={'success':True,'result':result})))
    with pytest.raises(RelayError):client.state()


def test_provider_error_is_redacted_and_not_retried(config):
    calls=[]
    def handler(req):
        calls.append(req)
        return httpx.Response(503,text='private credential from provider')
    client=TuyaRelayClient(config,transport=httpx.MockTransport(handler))
    with pytest.raises(RelayError,match='^relay_source_unavailable$'):client.connect()
    assert len(calls)==1


def test_secret_config_does_not_allow_arbitrary_provider_url(config):
    with pytest.raises(RelayError):replace(config,region='http://127.0.0.1')
    assert config.client_secret not in repr(config)


def test_store_writes_protected_bytes_only(config,tmp_path):
    # Test codec, not a substitute for production Windows DPAPI.
    import base64
    store=RelayConfigStore(tmp_path/'relay.dpapi',protect=lambda b:b'protected:'+base64.b64encode(b),
        unprotect=lambda b:base64.b64decode(b.removeprefix(b'protected:')))
    assert store.load() is None
    store.save(config)
    assert config.client_secret.encode() not in store.path.read_bytes()
    assert store.load()==config

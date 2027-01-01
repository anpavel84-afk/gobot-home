"""Free provisioning checks: owner boundary, secret redaction, exact board scope."""
from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient
import pytest

from gobot.smart_home_admin import attach_relay_admin
from gobot.smart_home_relay import RelayError


class Admin:
    def __init__(self):self.revision='unchanged'
    def _actor(self, actor):
        if actor!='owner':raise HTTPException(403,'owner_required')
    def read(self):return {'target':'spotpear-test','owner':'spotpear-test@guest','revision':self.revision}


class Store:
    value=None
    def load(self):return self.value
    def save(self, value):self.value=value


@pytest.fixture
def setup(tmp_path):
    app=FastAPI();admin=Admin();store=Store();calls=[]
    def authenticate(request,write=False):
        if request.headers.get('x-test-owner')!='yes':raise HTTPException(403,'owner_required')
        if write and request.headers.get('origin')!='https://owner.invalid':raise HTTPException(403,'origin_required')
        return 'owner'
    class Client:
        def __init__(self,config):self.config=config
        def connect(self):calls.append('connect')
        def state(self):calls.append('read');return True
    attach_relay_admin(app,tmp_path,authenticate=authenticate,admin_service=admin,
                       store=store,client_factory=Client)
    return TestClient(app),store,admin,calls


def body():
    return {'client_id':'testClient0123456789','client_secret':'testSecret01234567890123456789012',
            'device_id':'testDevice0123456789','region':'eu','confirm':True}


HEADERS={'x-test-owner':'yes','origin':'https://owner.invalid'}
PATH='/api/sophia/admin/relay'


def test_setup_checks_source_without_switching_and_binds_server_board(setup):
    client,store,admin,calls=setup
    result=client.post(PATH,json=body(),headers=HEADERS)
    assert result.status_code==200 and result.json()['power_commands_sent']==0
    assert calls==['connect','read']
    assert store.value.allowed_device==store.value.allowed_client=='spotpear-test'
    public=client.get(PATH,headers=HEADERS)
    assert public.json()['configured']
    assert body()['client_secret'] not in public.text and body()['device_id'] not in public.text
    assert client.post(PATH,json=body(),headers=HEADERS).status_code==409
    assert calls==['connect','read']


@pytest.mark.parametrize('headers',[{}, {'x-test-owner':'yes'}])
def test_guests_and_cross_origin_cannot_configure(setup,headers):
    client,store,admin,calls=setup
    assert client.post(PATH,json=body(),headers=headers).status_code==403
    assert not calls and store.value is None


@pytest.mark.parametrize('change',[{'allowed_device':'other'}, {'confirm':False},
    {'region':'http://127.0.0.1'}, {'client_secret':42}, {'device_id':'../../other'}])
def test_browser_cannot_choose_principal_url_or_invalid_secret(setup,change):
    client,store,admin,calls=setup
    result=client.post(PATH,json={**body(),**change},headers=HEADERS)
    assert result.status_code==422 and store.value is None and not calls
    assert body()['client_secret'] not in result.text


def test_profile_change_during_read_prevents_save(setup,monkeypatch):
    client,store,admin,calls=setup
    original=admin.read
    def read():
        if calls:admin.revision='changed'
        return original()
    monkeypatch.setattr(admin,'read',read)
    result=client.post(PATH,json=body(),headers=HEADERS)
    assert result.status_code==409 and store.value is None

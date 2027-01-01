"""One explicitly enrolled relay, signed Tuya requests and no automatic retries.

Provider credentials never enter model slots or evidence. This module is not a
general URL/DP executor. An uncertain operation is durably claimed, never replayed.
"""
from dataclasses import dataclass, field
import hashlib
import hmac
import json
from pathlib import Path
import re
import threading
import time
from uuid import uuid4

import httpx

from .secrets_store import _dpapi


CAPABILITY = 'smart_home.ekaza_air_conditioner'
REGIONS = {'eu': 'https://openapi.tuyaeu.com', 'us': 'https://openapi.tuyaus.com',
           'ue': 'https://openapi-ueaz.tuyaus.com', 'we': 'https://openapi-weaz.tuyaeu.com'}
CONFIG = Path(__file__).resolve().parents[3]/'data/secrets/sophia-relay.dpapi'


class RelayError(Exception):
    pass


@dataclass(frozen=True, repr=False)
class RelayConfig:
    client_id: str
    client_secret: str = field(repr=False)
    device_id: str
    region: str
    allowed_device: str
    allowed_client: str

    def __post_init__(self):
        if (self.region not in REGIONS or not re.fullmatch(r'[A-Za-z0-9]{10,80}', self.client_id)
                or not re.fullmatch(r'[A-Za-z0-9_-]{16,128}', self.client_secret)
                or not re.fullmatch(r'[A-Za-z0-9]{10,80}', self.device_id)
                or not all(re.fullmatch(r'[A-Za-z0-9_.:@-]{1,160}', x)
                           for x in (self.allowed_device, self.allowed_client))):
            raise RelayError('relay_configuration_invalid')


class RelayConfigStore:
    def __init__(self, path=CONFIG, *, protect=_dpapi, unprotect=None):
        self.path = Path(path)
        self.protect = protect
        self.unprotect = unprotect or (lambda b: _dpapi(b, decrypt=True))

    def load(self):
        if not self.path.exists():
            return None
        try:
            if self.path.stat().st_size > 16384:
                raise ValueError()
            return RelayConfig(**json.loads(self.unprotect(self.path.read_bytes())))
        except Exception:
            raise RelayError('relay_configuration_unavailable') from None

    def save(self, config):
        from dataclasses import asdict
        protected = self.protect(json.dumps(asdict(config)).encode())
        self.path.parent.mkdir(parents=True, exist_ok=True)
        temporary = self.path.with_name(self.path.name+'.'+uuid4().hex+'.tmp')
        temporary.write_bytes(protected)
        temporary.replace(self.path)


class TuyaRelayClient:
    def __init__(self, config, *, transport=None, clock=time.time):
        self.config = config
        self.transport = transport
        self.clock = clock
        self.token = ''

    def request(self, method, path, value=None, *, token=True):
        body = b'' if value is None else json.dumps(value, separators=(',', ':')).encode()
        timestamp = str(int(self.clock()*1000))
        signable = method+'\n'+hashlib.sha256(body).hexdigest()+'\n\n'+path
        secret = self.config.client_secret.encode()
        signature = hmac.new(secret, (self.config.client_id+(self.token if token else '')+
                                     timestamp+signable).encode(), hashlib.sha256).hexdigest().upper()
        headers = {'client_id': self.config.client_id, 'sign': signature, 't': timestamp,
                   'sign_method': 'HMAC-SHA256', 'Content-Type': 'application/json'}
        if token:
            headers['access_token'] = self.token
        try:
            with httpx.Client(transport=self.transport, timeout=3., follow_redirects=False,
                              trust_env=False) as client:
                with client.stream(method, REGIONS[self.config.region]+path,
                                   headers=headers, content=body) as response:
                    response.raise_for_status()
                    data = bytearray()
                    for chunk in response.iter_bytes():
                        data.extend(chunk)
                        if len(data) > 65536:
                            raise RelayError('relay_source_response_limit')
                    result = json.loads(data)
        except RelayError:
            raise
        except Exception:
            raise RelayError('relay_source_unavailable') from None
        if not isinstance(result, dict) or result.get('success') is not True:
            raise RelayError('relay_provider_rejected')
        return result.get('result')

    def connect(self):
        result = self.request('GET', '/v1.0/token?grant_type=1', token=False)
        if (not isinstance(result, dict) or not isinstance(result.get('access_token'), str)
                or not re.fullmatch(r'[A-Za-z0-9_-]{8,512}', result['access_token'])):
            raise RelayError('relay_token_unavailable')
        self.token = result['access_token']

    def state(self):
        result = self.request('GET', '/v1.0/devices/'+self.config.device_id)
        if (not isinstance(result, dict) or result.get('id') != self.config.device_id
                or result.get('category') != 'kg'):
            raise RelayError('relay_device_identity_mismatch')
        if result.get('online') is not True:
            raise RelayError('relay_offline')
        values = [x.get('value') for x in result.get('status', [])
                  if isinstance(x, dict) and x.get('code') == 'switch_1']
        if len(values) != 1 or type(values[0]) is not bool:
            raise RelayError('relay_switch_not_supported')
        return values[0]

    def set_state(self, state):
        if type(state) is not bool:
            raise RelayError('relay_state_invalid')
        result = self.request('POST', '/v1.0/devices/'+self.config.device_id+'/commands',
                              {'commands': [{'code': 'switch_1', 'value': state}]})
        if result is not True:
            raise RelayError('relay_command_unconfirmed')


class RelayService:
    def __init__(self, memory, *, store=None, client_factory=TuyaRelayClient):
        self.memory = memory
        self.store = store or RelayConfigStore(Path(memory.path).parent/'secrets/sophia-relay.dpapi')
        self.client_factory = client_factory
        self.lock = threading.Lock()

    def execute(self, req, desired, *, is_current=None):
        """Native owner-bound callback is required; model text alone cannot write."""
        config = self.store.load()
        if config is None:
            return None
        fail = lambda reason: {'executed': False, 'verified': False, 'abstained': True,
                               'reason': reason, 'method': 'tuya_relay', 'capability': CAPABILITY}
        if (req.device_id != config.allowed_device or req.client_id != config.allowed_client
                or not callable(is_current) or not is_current()):
            return fail('relay_owner_permission_required')
        from .skill_catalogue import unavailable_request
        original = unavailable_request(req.text)
        if (desired not in {'on', 'off'} or not original
                or original.get('capability') != CAPABILITY or original.get('desired_state') != desired):
            return fail('relay_confirmed_user_command_required')
        operation = hashlib.sha256(json.dumps([req.device_id, req.client_id, req.profile_epoch,
                         req.conversation_id, req.turn_id], separators=(',', ':')).encode()).hexdigest()
        with self.lock:
            if not is_current():
                return fail('relay_turn_cancelled')
            with self.memory.connect() as db:
                db.execute('CREATE TABLE IF NOT EXISTS relay_operations '
                           '(id TEXT PRIMARY KEY, desired TEXT NOT NULL, result TEXT NOT NULL, created REAL NOT NULL)')
                claimed = db.execute('INSERT OR IGNORE INTO relay_operations VALUES(?,?,?,?)',
                                     (operation, desired, json.dumps(fail('relay_outcome_unconfirmed')), time.time())).rowcount
                if not claimed:
                    row = db.execute('SELECT desired,result FROM relay_operations WHERE id=?', (operation,)).fetchone()
                    if row[0] != desired:
                        return fail('relay_operation_conflict')
                    return {**json.loads(row[1]), 'replayed': True}
            sent = False
            try:
                client = self.client_factory(config)
                client.connect()
                previous = client.state()
                if not is_current():
                    raise RelayError('relay_turn_cancelled')
                expected = desired == 'on'
                if previous != expected:
                    sent = True
                    client.set_state(expected)
                    if client.state() != expected:
                        raise RelayError('relay_state_unconfirmed')
                result = {'method': 'tuya_relay', 'capability': CAPABILITY, 'executed': True,
                          'verified': True, 'state': desired, 'changed': previous != expected,
                          'confirmation_scope': 'provider_reported_relay_state',
                          'physical_hvac_verified': False}
            except RelayError as error:
                result = fail(str(error))
                result['command_may_have_been_sent'] = sent
            except Exception:
                result = fail('relay_outcome_unconfirmed')
                result['command_may_have_been_sent'] = sent
            with self.memory.connect() as db:
                db.execute('UPDATE relay_operations SET result=? WHERE id=?', (json.dumps(result), operation))
            return result


def relay_reply(evidence):
    if evidence.get('verified'):
        return 'Питание кондиционера '+('включено.' if evidence['state'] == 'on' else 'выключено.')
    if evidence.get('command_may_have_been_sent'):
        return 'Команда реле отправлялась, но новое состояние не подтверждено. Автоматически повторять её не буду.'
    return {'relay_owner_permission_required': 'Управление этим реле не разрешено для текущего пользователя или устройства. Команда не отправлена.',
            'relay_offline': 'Реле кондиционера сейчас не в сети. Команда не отправлена.',
            'relay_outcome_unconfirmed': 'Результат предыдущего обращения к реле неизвестен. Команда повторно не отправлена.'
            }.get(evidence.get('reason'), 'Управление реле не подтвердило выполнение. Команда автоматически не повторяется.')

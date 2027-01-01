"""Owner-only provisioning for the one selected relay; no voice/model calls."""
import asyncio
import inspect
from pathlib import Path
import threading

from fastapi import HTTPException, Request
from fastapi.responses import FileResponse, JSONResponse

from .realtime_api import bounded_json
from .smart_home_relay import RelayConfig, RelayConfigStore, RelayError, TuyaRelayClient
from .sophia_admin_access import ADMIN_HEADERS


def attach_relay_admin(app, root, *, authenticate, admin_service, store=None,
                       client_factory=TuyaRelayClient):
    root = Path(root)
    store = store or RelayConfigStore(root/'data/secrets/sophia-relay.dpapi')
    lock = threading.Lock()

    async def owner(request, write=False):
        actor = authenticate(request, write=write)
        if inspect.isawaitable(actor):
            actor = await actor
        admin_service._actor(actor)

    @app.get('/sophia/settings/relay/')
    async def page(request: Request):
        await owner(request)
        return FileResponse(root/'services/phone/dist/admin/relay.html', headers=ADMIN_HEADERS)

    @app.get('/sophia/settings/relay/relay.js')
    async def script(request: Request):
        await owner(request)
        return FileResponse(root/'services/phone/dist/admin/relay.js', headers=ADMIN_HEADERS)

    @app.get('/api/sophia/admin/relay')
    async def status(request: Request):
        await owner(request)
        try:
            config = await asyncio.to_thread(store.load)
        except RelayError:
            raise HTTPException(503, 'relay_configuration_unavailable') from None
        return JSONResponse({'configured': config is not None, 'alias': 'Кондиционер',
                             'region': config.region if config else None,
                             'control': 'switch_1', 'physical_hvac_verified': False}, headers=ADMIN_HEADERS)

    @app.post('/api/sophia/admin/relay')
    async def configure(request: Request):
        await owner(request, write=True)
        body = await bounded_json(request, 4096)
        if (not isinstance(body, dict) or set(body) != {
                'client_id', 'client_secret', 'device_id', 'region', 'confirm'}
                or body.get('confirm') is not True
                or not all(isinstance(body[x], str) for x in (
                    'client_id', 'client_secret', 'device_id', 'region'))):
            raise HTTPException(422, 'relay_setup_fields_invalid')

        def save():
            # Resolve exact existing enrollment; never accept a target/principal
            # from the browser, and fence a profile swap during source lookup.
            with lock:
                if store.load() is not None:
                    raise HTTPException(409, 'relay_already_configured')
                record = admin_service.read()
                config = RelayConfig(**{x: body[x] for x in (
                    'client_id', 'client_secret', 'device_id', 'region')},
                    allowed_device=record['target'], allowed_client=record['target'])
                client = client_factory(config)
                client.connect()
                state = client.state()
                current = admin_service.read()
                if (current['target'], current['owner'], current['revision']) != (
                        record['target'], record['owner'], record['revision']):
                    raise HTTPException(409, 'relay_profile_changed')
                store.save(config)
                return {'configured': True, 'alias': 'Кондиционер', 'state': 'on' if state else 'off',
                        'verified': True, 'power_commands_sent': 0,
                        'application': 'next_owner_native_tool_request'}
        try:
            result = await asyncio.to_thread(save)
        except RelayError as error:
            # RelayError contains reviewed codes only, never provider bodies.
            raise HTTPException(422, str(error)) from None
        return JSONResponse(result, headers=ADMIN_HEADERS)

"""A used expired transport cannot brick a permanently enrolled device."""
import asyncio
import pytest
from test_realtime_ws import setup,offer,cleanup

async def expired(manager):
    old=await manager.accept(offer())
    await old.wake('fixture-used-operation')
    await old.detach('client_disconnected')
    old.detached_at-=3601
    await manager.close(old.id,'board','board',None,'detached_expired')
    assert old.closed and not old._closing and not old._empty_detached_expired
    return old

def test_expired_used_device_gets_new_empty_session_and_keeps_old_tombstone_and_ledger(tmp_path,settings):
    async def run():
        original,board,manager,provider=setup(tmp_path,settings)
        try:
            old=await expired(manager);before=board.budget.status();operation=old.operation_id
            new=await manager.accept(offer())
            assert new is not old and new.id!=old.id and new.offer.conversation_id==old.offer.conversation_id
            assert manager.sessions[old.id] is old and old.closed and old.operation_id==operation
            assert new.ready and not new.input_open and new.current is None and not new.experts.jobs
            assert board.budget.status()==before
            assert any(e['type']=='logical_session_recovered' for e in new.events)
            assert not any(e['type'] in {'response.create','input_audio_buffer.append'} for e in provider.sockets[-1].sent)
            await new.detach('client_disconnected')
            assert await manager.accept(offer()) is new # Stable old gateway ID resolves safely.
        finally:await cleanup(original,board,manager)
    asyncio.run(run())

def test_expired_successor_cannot_bypass_identity_or_unknown_provider_cost(tmp_path,settings):
    async def run():
        original,board,manager,provider=setup(tmp_path,settings)
        pending=board.budget.pending_calls
        try:
            old=await expired(manager)
            with pytest.raises(PermissionError,match='identity_mismatch'):
                await manager.accept(offer().model_copy(update={'conversation_id':'foreign'}))
            board.budget.pending_calls=lambda:['fixture-unconfirmed-provider-cost']
            with pytest.raises(PermissionError,match='previous_provider_finalization_unconfirmed'):
                await manager.accept(offer())
            assert len(provider.sockets)==1 and manager.sessions[old.id] is old and old.closed
        finally:
            board.budget.pending_calls=pending
            await cleanup(original,board,manager)
    asyncio.run(run())

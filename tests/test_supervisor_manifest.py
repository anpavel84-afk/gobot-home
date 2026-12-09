"""No workers/providers. Reproduce the actual Windows deny-delete file lock."""
import ctypes,importlib.util,json,os
from pathlib import Path
import pytest

spec=importlib.util.spec_from_file_location('manage_manifest',Path(__file__).parents[1]/'scripts/manage.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)

def test_unchanged_identities_are_not_rewritten_and_new_pid_is_published(tmp_path,monkeypatch):
    p=tmp_path/'processes.json';pub=m.ManifestPublisher(p);data={'supervisor':{'pid':1}}
    assert pub.save(data);first=p.stat().st_mtime_ns
    monkeypatch.setattr(Path,'replace',lambda *args:pytest.fail('unchanged identities rewritten'))
    assert pub.save(data) and p.stat().st_mtime_ns==first
    monkeypatch.undo()
    assert pub.save({'supervisor':{'pid':2}})
    assert json.loads(p.read_text())['supervisor']['pid']==2

@pytest.mark.skipif(os.name!='nt',reason='actual Windows sharing semantics')
def test_real_windows_reader_cannot_kill_publisher_or_destroy_last_manifest(tmp_path):
    from ctypes import wintypes
    p=tmp_path/'processes.json';pub=m.ManifestPublisher(p,sleep=lambda _:None)
    assert pub.save({'pid':1})
    kernel=ctypes.WinDLL('kernel32',use_last_error=True)
    kernel.CreateFileW.argtypes=[wintypes.LPCWSTR,wintypes.DWORD,wintypes.DWORD,ctypes.c_void_p,wintypes.DWORD,wintypes.DWORD,wintypes.HANDLE]
    kernel.CreateFileW.restype=wintypes.HANDLE
    kernel.CloseHandle.argtypes=[wintypes.HANDLE];kernel.CloseHandle.restype=wintypes.BOOL
    handle=kernel.CreateFileW(str(p),0x80000000,3,None,3,0x80,None) # Existing reader, no FILE_SHARE_DELETE.
    assert handle!=ctypes.c_void_p(-1).value
    try:
        assert not pub.save({'pid':2})
        assert json.loads(p.read_text())=={'pid':1}
        assert pub.last==json.dumps({'pid':1},indent=2)
    finally:kernel.CloseHandle(handle)
    assert pub.save({'pid':2}) and json.loads(p.read_text())=={'pid':2}

def test_unrelated_permission_error_is_not_mislabelled_as_windows_contention(tmp_path,monkeypatch):
    monkeypatch.setattr(Path,'replace',lambda *args:(_ for _ in ()).throw(PermissionError('ordinary ACL refusal')))
    with pytest.raises(PermissionError):m.ManifestPublisher(tmp_path/'p.json').save({'pid':1})

def test_missing_manifest_is_recreated_without_restarting_workers(tmp_path):
    p=tmp_path/'processes.json';pub=m.ManifestPublisher(p)
    assert pub.save({'pid':1});p.unlink()
    assert pub.save({'pid':1}) and json.loads(p.read_text())=={'pid':1}

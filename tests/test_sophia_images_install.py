"""Exact new image pins and rejection before hardware; core stays unchanged."""
from pathlib import Path
from types import SimpleNamespace
import hashlib,importlib.util,json
import pytest

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('images_installer',ROOT/'tools/sophia_images_app_install.py')
install=importlib.util.module_from_spec(spec);spec.loader.exec_module(install)

def test_production_manifest_matches_exact_source_build_and_core():
    assert json.loads(install.INSTALL_MANIFEST.read_text())==install.install_contract()
    for path,digest in [(install.CORE_PATH,install.CORE_SHA),(install.SOURCE_MANIFEST,install.SOURCE_MANIFEST_SHA),
        (install.PREDECESSOR_MANIFEST,install.PREDECESSOR_MANIFEST_SHA),(install.INSTALL_MANIFEST,install.INSTALL_MANIFEST_SHA)]:
        assert hashlib.sha256(path.read_bytes()).hexdigest()==digest
    source=json.loads(install.SOURCE_MANIFEST.read_text())
    assert source['audio_wake_touch_sources_unchanged'] and source['sophia_model_embedded_once']
    assert source['candidate_app_size']<source['app_slot_capacity'] and source['model']=='wn10_sophia'
    assert install.CANDIDATE_VERSION=='0.4.23-dev-sophia-images-v1'
    for name in ('host_image_ui.h','host_image_native.h'):
        assert hashlib.sha256((ROOT/'firmware/spotpear/host'/name).read_bytes()).hexdigest()==source['candidate_sources']['main/'+name]

@pytest.mark.parametrize('bad',['same_pair','wrong_pair','changed_manifest'])
def test_unknown_pair_or_metadata_fails_before_rom(tmp_path,monkeypatch,bad):
    args=SimpleNamespace(manifest=install.INSTALL_MANIFEST,current_sha=install.PREDECESSOR_SHA,target_sha=install.CANDIDATE_SHA)
    if bad=='same_pair':args.target_sha=args.current_sha
    elif bad=='wrong_pair':args.target_sha='a'*64
    else:
        p=tmp_path/'forged.json';p.write_text('{}');args.manifest=p
    monkeypatch.setattr(install.core,'app_info',lambda *a:pytest.fail('ROM/image stage entered for invalid trust chain'))
    with pytest.raises(ValueError):install.validate_images(args)

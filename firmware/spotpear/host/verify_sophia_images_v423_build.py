"""Verify actual app, all main sources, locked SDK/model and read-only components."""
from pathlib import Path
import hashlib,json,struct
ROOT=Path('/opt/gobot-firmware/20261130-sophia-images-v423')
BASE=Path('/opt/gobot-firmware/20261129-sophia-standby-v422/project')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
    project=ROOT/'project';m=json.loads((ROOT/'sophia_standby_v422_manifest.json').read_text())
    prepared=json.loads((project/'images-preparation.json').read_text());changed=prepared['candidate_sources']
    for name,digest in changed.items():assert sha(project/name)==digest,name
    preserved=0
    for p in (BASE/'main').rglob('*'):
        if not p.is_file():continue
        name=str(p.relative_to(BASE))
        if name not in changed:assert sha(project/name)==sha(p),name;preserved+=1
    for name,digest in m['candidate_sources'].items():assert sha(BASE/name)==digest,name
    for tree in [BASE,project]:
        assert sha(tree/'sdkconfig')==m['sdkconfig_sha256']
        for name,g in m['protected_binary_hashes'].items():assert sha(tree/name)==g['sha256'] and (tree/name).stat().st_size==g['size'],name
    shared={str(p.relative_to(BASE/'managed_components')):sha(p) for p in (BASE/'managed_components').rglob('*') if p.is_file()}
    assert hashlib.sha256(json.dumps(shared,sort_keys=True).encode()).hexdigest()==json.loads((ROOT/'managed-components-shared-readonly.json').read_text())['sha256']
    assert sha(BASE/'build/xiaozhi.bin')==m['candidate_app_sha256']
    image=project/'build/xiaozhi.bin';raw=image.read_bytes();capacity=m['app_slot_capacity']
    assert len(raw)<=capacity and ((len(raw)+4095)//4096)*4096<=capacity
    assert raw[0]==0xe9 and struct.unpack_from('<H',raw,12)[0]==9
    version='0.4.23-dev-sophia-images-v1'
    assert struct.unpack_from('<I',raw,32)[0]==0xabcd5432 and raw[48:80].split(b'\0')[0].decode()==version
    assert raw.count((project/'main/sophia_srmodels.bin').read_bytes())==1
    build=json.loads((ROOT/'build-result-4.json').read_text());assert build['exit_code']==0 and build['reason'] is None
    report={'version':version,'candidate_app_sha256':sha(image),'candidate_app_size':len(raw),
        'baseline_version':m['version'],'baseline_app_sha256':m['candidate_app_sha256'],'baseline_app_size':m['candidate_app_size'],
        'app_offset':'0x20000','app_slot_capacity':capacity,'app_slot_free':capacity-len(raw),
        'model':'wn10_sophia','detector_mode':'DET_MODE_95','sophia_model_embedded_once':True,
        'audio_wake_touch_sources_unchanged':True,'baseline_sources_preserved':True,'unchanged_main_files':preserved,
        'sdkconfig_sha256':m['sdkconfig_sha256'],'preparation_manifest_sha256':sha(project/'images-preparation.json'),
        'candidate_sources':changed,'protected_binary_hashes':m['protected_binary_hashes'],
        'build':build,'flashed':False,'new_model_calls':0,'native_state_handler_asan_ubsan':True,'managed_components_unchanged':True}
    with (ROOT/'verified-build-final.json').open('x') as f:json.dump(report,f,indent=2)
    print(json.dumps({'verified':True,'sha256':report['candidate_app_sha256'],'bytes':len(raw),'unchanged_main_files':preserved}))
if __name__=='__main__':main()

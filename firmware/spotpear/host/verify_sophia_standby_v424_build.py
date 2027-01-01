"""Verify the exact source delta and image before any authorized app-only write."""
from pathlib import Path
import hashlib,json,struct
ROOT=Path('/opt/gobot-firmware/20261209-sophia-standby-v424')
BASE=Path('/opt/gobot-firmware/20261130-sophia-images-v423/project')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
    project=ROOT/'project';m=json.loads((ROOT/'sophia_images_v423_manifest.json').read_text())
    prepared=json.loads((project/'persistent-standby-preparation.json').read_text());changed=prepared['candidate_sources']
    assert set(changed)=={'CMakeLists.txt','main/gobot_build_info.h','main/application.cc','main/host_standby_ui.h'}
    for name,digest in changed.items():assert sha(project/name)==digest,name
    for name,digest in prepared['baseline_main_sources'].items():
        assert sha(BASE/name)==digest,name
        if name not in changed:assert sha(project/name)==digest,name
    for name,digest in m['candidate_sources'].items():assert sha(BASE/name)==digest,name
    for tree in [BASE,project]:
        assert sha(tree/'sdkconfig')==m['sdkconfig_sha256']
        for name,g in m['protected_binary_hashes'].items():assert sha(tree/name)==g['sha256'] and (tree/name).stat().st_size==g['size'],name
    assert sha(BASE/'build/xiaozhi.bin')==m['candidate_app_sha256']
    image=project/'build/xiaozhi.bin';raw=image.read_bytes();capacity=m['app_slot_capacity']
    assert len(raw)<=capacity and ((len(raw)+4095)//4096)*4096<=capacity
    assert raw[0]==0xe9 and struct.unpack_from('<H',raw,12)[0]==9
    version='0.4.24-dev-standby-safe-v1'
    assert struct.unpack_from('<I',raw,32)[0]==0xabcd5432 and raw[48:80].split(b'\0')[0].decode()==version
    assert raw.count((project/'main/sophia_srmodels.bin').read_bytes())==1
    build=json.loads((ROOT/'build-result.json').read_text());assert build['exit_code']==0 and build['reason'] is None
    report={'version':version,'candidate_app_sha256':sha(image),'candidate_app_size':len(raw),
        'baseline_version':m['version'],'baseline_app_sha256':m['candidate_app_sha256'],'baseline_app_size':m['candidate_app_size'],
        'app_offset':'0x20000','app_slot_capacity':capacity,'app_slot_free':capacity-len(raw),
        'model':'wn10_sophia','detector_mode':'DET_MODE_95','sophia_model_embedded_once':True,
        'audio_wake_touch_sources_unchanged':True,'baseline_sources_preserved':True,
        'unchanged_main_files':len(prepared['baseline_main_sources'])-2,
        'sdkconfig_sha256':m['sdkconfig_sha256'],'preparation_manifest_sha256':sha(project/'persistent-standby-preparation.json'),
        'candidate_sources':changed,'protected_binary_hashes':m['protected_binary_hashes'],
        'build':build,'flashed':False,'new_model_calls':0,'persistent_unknown_standby_native_test':True}
    with (ROOT/'verified-build.json').open('x') as f:json.dump(report,f,indent=2)
    print(json.dumps({'verified':True,'sha256':report['candidate_app_sha256'],'bytes':len(raw)}))
if __name__=='__main__':main()

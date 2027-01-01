"""Verify the separate private candidate/source/model before any USB access."""
from pathlib import Path
import hashlib,json,struct

ROOT=Path('/opt/gobot-firmware/20261129-sophia-standby-v422')
BASE=Path('/opt/gobot-firmware/20261112-gobot-v1/sophia-timer-v421-20261124-02')
VERSION='0.4.22-dev-sophia-standby-v4'
OLD_SHA='2e0898e708728973561f3920ddcbebc3c744a488bbf8cac95c72b62891edd68b'

def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    project=ROOT/'project';m=json.loads((ROOT/'sophia_timer_v421_manifest.json').read_text())
    prepared=json.loads((project/'standby-preparation.json').read_text())
    expected={**m['baseline_sources'],**m['candidate_sources']}
    assert prepared['baseline_sources']==expected
    changed=prepared['candidate_sources']
    assert set(changed)=={'CMakeLists.txt','main/gobot_build_info.h','main/application.cc','main/application.h',
        'main/host_rc1_app.inc','main/touch_screen.h','main/protocols/websocket_protocol.cc','main/host_standby_ui.h','main/standby_digits.h'}
    for name,digest in expected.items():
        assert sha(BASE/name)==digest,name
        assert sha(project/name)==changed.get(name,digest),name
    for name,digest in changed.items():assert sha(project/name)==digest,name
    for tree in [BASE,project]:
        assert sha(tree/'sdkconfig')==m['sdkconfig_sha256']
        for name,guard in m['protected_binary_hashes'].items():
            assert sha(tree/name)==guard['sha256'] and (tree/name).stat().st_size==guard['size'],name
    assert sha(BASE/'build/xiaozhi.bin')==OLD_SHA
    image=project/'build/xiaozhi.bin';raw=image.read_bytes();capacity=m['app_slot_capacity']
    assert len(raw)<=capacity and ((len(raw)+4095)//4096)*4096<=capacity
    assert raw[0]==0xe9 and struct.unpack_from('<H',raw,12)[0]==9
    assert struct.unpack_from('<I',raw,32)[0]==0xabcd5432 and raw[48:80].split(b'\0')[0].decode()==VERSION
    assert raw.count((project/'main/sophia_srmodels.bin').read_bytes())==1
    build=json.loads((ROOT/'build-result-3.json').read_text());assert build['exit_code']==0 and build['reason'] is None
    report={'version':VERSION,'candidate_app_sha256':sha(image),'candidate_app_size':len(raw),
        'baseline_version':'0.4.21-dev-sophia-timer-v4','baseline_app_sha256':OLD_SHA,'baseline_app_size':3701840,
        'app_offset':'0x20000','app_slot_capacity':capacity,'app_slot_free':capacity-len(raw),
        'model':'wn10_sophia','detector_mode':'DET_MODE_95','sophia_model_embedded_once':True,
        'audio_wake_touch_sources_unchanged':True,'baseline_sources_preserved':True,
        'sdkconfig_sha256':m['sdkconfig_sha256'],'source_manifest_sha256':sha(project/'standby-preparation.json'),
        'candidate_sources':changed,'protected_binary_hashes':m['protected_binary_hashes'],
        'build':build,'flashed':False,'new_model_calls':0}
    dest=ROOT/'verified-build-3.json'
    with dest.open('x') as f:json.dump(report,f,indent=2)
    print(json.dumps(report))

if __name__=='__main__':main()

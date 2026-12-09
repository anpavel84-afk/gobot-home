"""Exact v423 successor: local idle landscape also with missing/stale host data."""
from pathlib import Path
import argparse,hashlib,json,shutil
VERSION='0.4.24-dev-standby-safe-v1'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def prepare(source,destination):
    source,destination=source.resolve(),destination.resolve();here=Path(__file__).resolve().parent
    m=json.loads((here/'sophia_images_v423_manifest.json').read_text())
    if destination.exists() or source in destination.parents or destination in source.parents:raise ValueError('independent_absent_destination_required')
    for name,digest in {**m['candidate_sources'],'sdkconfig':m['sdkconfig_sha256'],'build/xiaozhi.bin':m['candidate_app_sha256']}.items():
        if sha(source/name)!=digest:raise ValueError('baseline_changed:'+name)
    if sha(source/'main/host_standby_ui.h')!=sha(here/'host_standby_ui.h'):raise ValueError('baseline_standby_changed')
    size=sum(p.stat().st_size for p in source.rglob('*') if p.is_file() and not p.is_symlink())
    if shutil.disk_usage(destination.parent).free<size+1024**3:raise ValueError('disk_reserve')
    shutil.copytree(source,destination,symlinks=True);changed=[]
    def patch(name,old,new):
        p=destination/name;s=p.read_text()
        if p.is_symlink() or s.count(old)!=1:raise ValueError('ambiguous_anchor:'+name)
        p.write_text(s.replace(old,new));changed.append(name)
    for name in ['CMakeLists.txt','main/gobot_build_info.h']:patch(name,m['version'],VERSION)
    patch('main/application.cc',
        'host_mode_ && host_unified_ && (page.view==View::Ready || page.view==View::Clock)',
        'host_mode_ && (page.view==View::Ready || page.view==View::Clock || (!host_ready_ && !host_probe_wake_pending_ && page.view==View::Connecting))')
    shutil.copyfile(here/'host_standby_persistent_ui.h',destination/'main/host_standby_ui.h');changed.append('main/host_standby_ui.h')
    preserved={str(p.relative_to(source)):sha(p) for p in (source/'main').rglob('*') if p.is_file()}
    for name,digest in preserved.items():
        if name not in changed and sha(destination/name)!=digest:raise ValueError('protected_source_changed:'+name)
    for name,g in m['protected_binary_hashes'].items():
        if sha(destination/name)!=g['sha256']:raise ValueError('protected_asset_changed:'+name)
    result={'version':VERSION,'baseline_version':m['version'],'baseline_app_sha256':m['candidate_app_sha256'],
        'baseline_app_size':m['candidate_app_size'],'baseline_main_sources':preserved,
        'candidate_sources':{name:sha(destination/name) for name in changed},'sdkconfig_sha256':m['sdkconfig_sha256'],
        'protected_binary_hashes':m['protected_binary_hashes'],'app_slot_capacity':m['app_slot_capacity'],'flashed':False}
    (destination/'persistent-standby-preparation.json').write_text(json.dumps(result,indent=2));return result
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--destination',type=Path,required=True);a=p.parse_args()
    prepare(a.source,a.destination);print(json.dumps({'prepared':True,'flashed':False}))

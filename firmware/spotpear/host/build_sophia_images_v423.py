"""One bounded offline build on the existing private Linux builder; no flash."""
from pathlib import Path
import argparse,hashlib,json,shutil,subprocess,time

ROOT=Path('/opt/gobot-firmware/20261130-sophia-images-v423')
IMAGE='espressif/idf@sha256:efc19fae2f52fc6873630c668da26aa834139a063b5fb73a46ebc0dbd217b587'

def main(attempt=1):
    suffix='' if attempt==1 else '-'+str(attempt)
    project=ROOT/'project';report=ROOT/('build-result'+suffix+'.json');log=ROOT/('build'+suffix+'.log');cidfile=ROOT/('build'+suffix+'.cid')
    if attempt==2 and not (ROOT/'reviewed-correction.json').is_file():raise RuntimeError('reviewed_correction_required')
    if attempt==3 and not (ROOT/'reviewed-jpeg-boundary.json').is_file():raise RuntimeError('reviewed_jpeg_boundary_required')
    if attempt==4 and not (ROOT/'reviewed-reconnect-reset.json').is_file():raise RuntimeError('reviewed_reconnect_reset_required')
    if not (project/'images-preparation.json').is_file() or any(p.exists() for p in [report,log,cidfile]):
        raise RuntimeError('prepared_project_and_absent_build_receipts_required')
    if shutil.disk_usage(ROOT).free<1024**3:raise RuntimeError('builder_disk_reserve_too_low')
    started=time.monotonic();reason=None
    args=['docker','run','--rm','--name','gobot-images-v423-build'+suffix,'--cidfile',str(cidfile),
        '--label','gobot.images.build=20261130','--network','none','--cpus','2','--memory','4g',
        '--pids-limit','512','--env','CCACHE_MAXSIZE=256M','-v',str(project)+':/work','-w','/work',
        '-v','/opt/gobot-firmware/20261129-sophia-standby-v422/project/managed_components:/work/managed_components:ro',
        IMAGE,'bash','-lc','idf.py reconfigure && ninja -C build -j2']
    with log.open('xb') as output:
        process=subprocess.Popen(args,stdout=output,stderr=subprocess.STDOUT)
        while process.poll() is None:
            free=shutil.disk_usage(ROOT).free
            if free<512*1024**2 or time.monotonic()-started>1800:
                reason='builder_disk_reserve' if free<512*1024**2 else 'build_timeout'
                cid=cidfile.read_text().strip() if cidfile.exists() else ''
                if len(cid)==64 and all(c in '0123456789abcdef' for c in cid):
                    subprocess.run(['docker','stop','--time','10',cid],check=False,timeout=20,capture_output=True)
                process.wait(timeout=20);break
            print(json.dumps({'running':True,'elapsed_seconds':round(time.monotonic()-started),'disk_free_bytes':free}),flush=True)
            time.sleep(10)
    data={'exit_code':process.returncode,'reason':reason,'elapsed_seconds':round(time.monotonic()-started,2),
        'network':'none','cpus':2,'memory':'4g','jobs':2,'flashed':False,
        'log_sha256':hashlib.sha256(log.read_bytes()).hexdigest()}
    report.write_text(json.dumps(data,indent=2));print(json.dumps(data),flush=True)
    if process.returncode or reason:raise SystemExit(1)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--attempt',type=int,choices=[1,2,3,4],default=1);main(p.parse_args().attempt)

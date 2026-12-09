"""Host-only launcher. All files and processes are scoped to this repository."""
import argparse,asyncio,json,os,secrets,socket,subprocess,sys,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];os.chdir(ROOT);sys.path.insert(0,str(ROOT/'services/brain'))
RUN=ROOT/'run';PY=ROOT/'.venv/Scripts/python.exe' if os.name=='nt' else ROOT/'.venv/bin/python'
PORTS={'brain':18781,'bridge':18782,'voice':18783,'images':18784}
def init():
    RUN.mkdir(exist_ok=True);(ROOT/'data').mkdir(exist_ok=True)
    path=RUN/'keys.json'
    if not path.exists():
        fd=os.open(path,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
        with os.fdopen(fd,'w') as f:json.dump({k:secrets.token_urlsafe(48) for k in ['api_token','bridge_secret','device_token','device_secret']},f)
    return json.loads(path.read_text())
def environment():
    env=os.environ.copy();env['PYTHONPATH']=str(ROOT/'services/brain');env['PYTHONUNBUFFERED']='1';env['PYTHONUTF8']='1';return env
def identity(pid,created):
    import psutil
    try:
        p=psutil.Process(pid)
        return p if abs(p.create_time()-created)<0.1 and str(ROOT).lower() in p.cwd().lower() else None
    except (psutil.NoSuchProcess,psutil.AccessDenied):return None
def spawn(command,label):
    options={'creationflags':0x08000000} if os.name=='nt' else {'start_new_session':True}
    with open(RUN/(label+'.log'),'ab') as log:
        return subprocess.Popen(command,cwd=ROOT,env=environment(),stdin=subprocess.DEVNULL,stdout=log,stderr=log,**options)
def worker(name):
    import uvicorn
    if name=='voice':
        from gobot.config import load
        from gobot.voice_mock import VoiceMock
        asyncio.run(VoiceMock(load(),init()['device_token']).serve(PORTS[name]));return
    factory={'brain':'gobot.brain:create_app','bridge':'gobot.bridge:create_app','images':'gobot.voice_mock:image_app'}[name]
    # Brain's audio writer and automatic Pong must not share legacy drain
    # waiters. The supported SansIO protocol retains bounded writes on 0.49.
    websocket_protocol='auto'
    if name=='brain':
        from gobot.websocket_transport import BrainWebSocketProtocol
        websocket_protocol=BrainWebSocketProtocol
    uvicorn.run(factory,factory=True,host='127.0.0.1',port=PORTS[name],access_log=False,log_level='warning',server_header=False,
                ws=websocket_protocol)
class AdoptedWorker:
    """Existing verified Windows worker; adoption never restarts its media service."""
    def __init__(self,process):self.process=process;self.pid=process.pid
    def poll(self):return None if self.process.is_running() else 0
    def terminate(self):self.process.terminate()
    def kill(self):self.process.kill()
    def wait(self,timeout=None):
        import psutil
        try:return self.process.wait(timeout=timeout)
        except psutil.TimeoutExpired:raise subprocess.TimeoutExpired('adopted_worker',timeout)

def adopt_existing(manifest):
    # Only explicit local maintenance after the old supervisor has exited.
    previous=manifest['supervisor']
    if identity(previous['pid'],previous['created']):raise RuntimeError('previous_supervisor_still_running')
    result={}
    if set(manifest['workers'])!=set(PORTS):raise RuntimeError('complete_owned_worker_set_required')
    for name,entry in manifest['workers'].items():
        p=identity(entry['pid'],entry['created'])
        if not p or Path(p.cwd()).resolve()!=ROOT or p.cmdline()[-2:]!=['worker',name] or Path(p.cmdline()[-3]).resolve()!=ROOT/'scripts/manage.py' or entry['port']!=PORTS[name]:
            raise RuntimeError('worker_adoption_identity_mismatch')
        result[name]=AdoptedWorker(p)
    return result

class ManifestPublisher:
    """A Windows sharing lock must not tear down four healthy services.

    The manifest contains process identities, not a heartbeat. Publish only a
    changed process set, preserve the last atomic file on sharing errors and
    retry on the next supervisor tick. Never truncate the live control file.
    """
    def __init__(self,path,*,sleep=time.sleep):
        self.path=path;self.sleep=sleep;self.last=None
    def save(self,data):
        payload=json.dumps(data,indent=2)
        if payload==self.last and self.path.is_file():return True
        temp=self.path.with_suffix('.tmp')
        for attempt in range(6):
            try:
                temp.write_text(payload,encoding='utf-8')
                temp.replace(self.path)
                self.last=payload
                return True
            except PermissionError as error:
                if getattr(error,'winerror',None) not in {5,32,33}:raise
                if attempt<5:self.sleep(.05*(attempt+1))
        return False

def supervise(adopt=False):
    import psutil
    init();children=adopt_existing(json.loads((RUN/'processes.json').read_text())) if adopt else {};attempts={name:0 for name in PORTS};stopping=RUN/'stop.request';stopping.unlink(missing_ok=True)
    publisher=ManifestPublisher(RUN/'processes.json');publish_deferred=False
    def save():
        nonlocal publish_deferred
        data={'supervisor':{'pid':os.getpid(),'created':psutil.Process().create_time()},'workers':{n:{'pid':p.pid,'created':psutil.Process(p.pid).create_time(),'port':PORTS[n]} for n,p in children.items() if p.poll() is None}}
        published=publisher.save(data)
        if not published and not publish_deferred:
            print(json.dumps({'event':'supervisor_manifest_deferred','reason':'windows_sharing_lock','workers_kept_running':True}),flush=True)
        elif published and publish_deferred:
            print(json.dumps({'event':'supervisor_manifest_recovered'}),flush=True)
        publish_deferred=not published
    try:
        while not stopping.exists():
            for name in PORTS:
                if name not in children or children[name].poll() is not None:
                    if attempts[name]>=4:raise RuntimeError('Worker restart budget exhausted: '+name)
                    with socket.socket() as s:s.bind(('127.0.0.1',PORTS[name]))
                    children[name]=spawn([str(PY),str(ROOT/'scripts/manage.py'),'worker',name],name);attempts[name]+=1
            save();time.sleep(1)
    finally:
        for p in children.values():
            if p.poll() is None:
                try:
                    owned=psutil.Process(p.pid).children(recursive=True)
                    for child in reversed(owned):
                        try:child.terminate()
                        except psutil.NoSuchProcess:pass
                    p.terminate()
                except (psutil.NoSuchProcess,ProcessLookupError):pass
        for p in children.values():
            try:p.wait(timeout=5)
            except subprocess.TimeoutExpired:p.kill();p.wait()
        (RUN/'processes.json').unlink(missing_ok=True);stopping.unlink(missing_ok=True)
def start():
    init()
    if (RUN/'processes.json').exists():
        manifest=json.loads((RUN/'processes.json').read_text());s=manifest['supervisor']
        if identity(s['pid'],s['created']):print('GoBot supervisor already running');return
    for port in PORTS.values():
        with socket.socket() as s:s.bind(('127.0.0.1',port))
    p=spawn([str(PY),str(ROOT/'scripts/manage.py'),'supervise'],'supervisor')
    import urllib.request
    for _ in range(100):
        try:
            for port in [18781,18782,18783,18784]:urllib.request.urlopen(f'http://127.0.0.1:{port}/healthz',timeout=.5).close()
            print('GoBot mock stack ready on loopback 18781-18784; supervisor PID',p.pid);return
        except (OSError,ValueError):time.sleep(.2)
    raise RuntimeError('Startup failed; see run/*.log')
def stop():
    manifest=RUN/'processes.json'
    if not manifest.exists():print('GoBot is stopped');return
    data=json.loads(manifest.read_text());supervisor=data['supervisor']
    if not identity(supervisor['pid'],supervisor['created']):raise RuntimeError('Process identity mismatch; no process touched')
    (RUN/'stop.request').write_text('owner requested stop')
    for _ in range(80):
        if not manifest.exists():print('GoBot stopped');return
        time.sleep(.1)
    raise RuntimeError('Graceful stop pending; inspect supervisor log')
def main():
    parser=argparse.ArgumentParser();parser.add_argument('command',choices=['init','start','stop','status','supervise','worker']);parser.add_argument('name',nargs='?');args=parser.parse_args()
    if args.command=='worker':worker(args.name)
    elif args.command=='supervise':supervise(adopt=args.name=='adopt')
    elif args.command=='status':print((RUN/'processes.json').read_text() if (RUN/'processes.json').exists() else 'stopped')
    elif args.command=='init':init();print('Local keys initialized; values not printed')
    elif args.command=='start':start()
    elif args.command=='stop':stop()
if __name__=='__main__':main()

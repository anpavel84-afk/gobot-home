"""One bounded cached JPEG transfer, display-only; never fetch a provider URL."""
import asyncio, base64, hashlib, io, re, time, zlib
import httpx
from PIL import Image, ImageOps

MAX_BYTES=65536

def normalized_jpeg(raw, fit='cover'):
    if not isinstance(raw,bytes) or not 0<len(raw)<=MAX_BYTES:raise ValueError('image_size')
    with Image.open(io.BytesIO(raw)) as image:
        if image.format!='JPEG' or not 0<image.width<=240 or not 0<image.height<=240:raise ValueError('image_dimensions')
        image=image.convert('RGB')
        if fit=='cover':image=ImageOps.fit(image,(240,240))
        else:
            content=ImageOps.contain(image,(164,164))
            image=Image.new('RGB',(240,240),'#08121a')
            image.paste(content,((240-content.width)//2,(240-content.height)//2))
        out=io.BytesIO();image.save(out,format='JPEG',quality=82,progressive=False)
    data=out.getvalue()
    if len(data)>MAX_BYTES:raise ValueError('image_size')
    return data

class SophiaVisual:
    def __init__(self,connection,*,loader=None):
        self.c=connection;self.loader=loader or self.load;self.supported=False
        self.context=0;self.accepting=False;self.revision=0;self.turn=None;self.frame=None;self.task=None;self.pending=None;self.offers=0
        self.stats={'supported':False,'status':'idle','rendered':False,'error':None}
        connection.stats['visual_delivery']=self.stats
    def configure(self,hello):
        value=hello.get('host_stream',{}).get('image_display')
        self.supported=type(value) is int and value==1;self.stats['supported']=self.supported
    def invalidate(self,turn=None):
        self.turn=turn;self.frame=None;self.pending=None;self.revision+=1;self.offers=0
        if self.task and not self.task.done():self.task.cancel()
        self.stats.update(status='idle',rendered=False)
    def context_received(self,obj):
        value=obj.get('context')
        accepting=obj.get('accepting')
        if type(accepting) is not bool or type(value) is not int or not 0<value<=2**32-1 or value<self.context:return
        if value==self.context and accepting==self.accepting:return
        if not accepting:
            # Native Ready also occurs between two responses to the SAME
            # question. Pause this transfer, retain its authorized turn/frame.
            # Actual followup/new turn/Stop still calls invalidate separately.
            if self.task and not self.task.done():self.task.cancel()
            self.revision+=1
            if self.frame:
                self.stats['status']='paused'
                self.c.spawn(self.observe(self.frame,self.turn,'paused','visual_context_paused'))
        self.context=value;self.accepting=accepting;self.pending=None;self.stats['rendered']=False
        if self.frame and accepting:self.schedule()
    def offer(self,event):
        frame=event.get('data',{}).get('presentation',{})
        if not isinstance(frame,dict) or event.get('turn_id')!=self.turn or not self.turn:return
        images=frame.get('images');metadata=frame.get('metadata',{})
        if not isinstance(images,list) or not images or metadata.get('state')!='ready':return # Keep face / valid Stage 1.
        asset=images[0].get('asset_id') if isinstance(images[0],dict) else None
        if not isinstance(asset,str) or not re.fullmatch('[a-f0-9]{64}',asset):return
        if self.frame and self.frame.get('id')==frame.get('id') and self.frame['images'][0]['asset_id']==asset:return
        if self.offers>=2:return
        self.offers+=1
        self.frame=frame
        if not self.supported:self.stats.update(status='unsupported',error='device_visual_protocol_missing');return
        self.schedule()
    def schedule(self):
        if not self.context or not self.accepting or not self.frame:return
        if self.task and not self.task.done():self.task.cancel()
        self.revision+=1
        self.task=self.c.spawn(self.deliver(self.frame,self.turn,self.context,self.revision))
    def current(self,frame,turn,context,revision):
        return (self.supported and self.accepting and self.frame is frame and self.turn==turn and self.context==context
            and self.revision==revision and not self.c.muted and not self.c.transport_ending)
    async def load(self,asset):
        # Exact existing authenticated Brain endpoint. No DNS/redirect, model,
        # generation, external URL or credentials in device frames.
        async with httpx.AsyncClient(trust_env=False,follow_redirects=False,timeout=5) as client:
            async with client.stream('GET','http://127.0.0.1:18781/api/v1/visual/assets/'+asset+'/device.jpg',
                    headers={'Authorization':'Bearer '+self.c.token}) as response:
                if response.status_code!=200 or response.headers.get('content-type','').split(';')[0]!='image/jpeg':raise ValueError('cached_asset_unavailable')
                data=bytearray()
                async for chunk in response.aiter_bytes():
                    data.extend(chunk)
                    if len(data)>MAX_BYTES:raise ValueError('cached_asset_size')
                return bytes(data)
    async def deliver(self,frame,turn,context,revision):
        try:
            self.stats.update(status='loading',rendered=False,error=None)
            await self.observe(frame,turn,'loading')
            raw=await self.loader(frame['images'][0]['asset_id'])
            data=await asyncio.to_thread(normalized_jpeg,raw,frame.get('metadata',{}).get('image_fit','cover'))
            async def send(kind,**extra):
                if not self.current(frame,turn,context,revision):raise asyncio.CancelledError()
                await self.c.send({'type':kind,'context':context,'revision':revision,**extra})
            self.pending={'frame_id':frame['id'],'turn_id':turn,'context':context,'revision':revision}
            await send('gobot_host_image_begin',bytes=len(data),crc32=zlib.crc32(data))
            for offset in range(0,len(data),1536):
                await send('gobot_host_image_chunk',offset=offset,data=base64.b64encode(data[offset:offset+1536]).decode('ascii'))
                await asyncio.sleep(.02) # Release the audio/control lock after each small frame.
            self.stats.update(status='awaiting_render',bytes=len(data))
            await self.observe(frame,turn,'sent')
            await send('gobot_host_image_end')
            await asyncio.sleep(5)
            if self.current(frame,turn,context,revision) and not self.stats['rendered']:
                self.stats.update(status='unconfirmed',error='native_image_receipt_missing')
                await self.observe(frame,turn,'unconfirmed','native_image_receipt_missing')
        except asyncio.CancelledError:raise
        except Exception:
            if self.current(frame,turn,context,revision):
                self.stats.update(status='failed',error='image_delivery_failed')
                await self.observe(frame,turn,'failed','image_delivery_failed')
    async def observe(self,frame,turn,status,reason=None):
        await self.c.timers.notify({'type':'telemetry','event':'visual_delivery','frame_id':frame['id'],
            'turn_id':turn,'status':status,'reason':reason,'not_acoustic_proof':True})
    async def receipt(self,obj):
        p=self.pending
        if (not p or type(obj.get('revision')) is not int or type(obj.get('context')) is not int or
            obj['revision']!=p['revision'] or obj['context']!=p['context'] or p['turn_id']!=self.turn):return
        if obj.get('state') not in {'decoded','rendered','failed'}:return
        if self.stats['rendered'] and obj['state']=='decoded':return
        if obj['state']=='rendered' and obj.get('evidence') not in {'native_framebuffer_invalidated','native_framebuffer_unchanged'}:return
        if type(obj.get('decode_us')) is int and 0<=obj['decode_us']<=5000000:
            self.stats['native_decode_us']=obj['decode_us']
        self.stats.update(status=obj['state'],rendered=obj['state']=='rendered',error='native_image_failed' if obj['state']=='failed' else None)
        await self.c.timers.notify({'type':'telemetry','event':'visual_delivery','frame_id':p['frame_id'],
            'turn_id':p['turn_id'],'status':obj['state'],'reason':self.stats['error'],
            'decode_us':self.stats.get('native_decode_us',0),'not_acoustic_proof':True})
        if obj['state']=='rendered':
            await self.c.to_brain({'type':'image_display_ack','turn_id':p['turn_id'],'frame_id':p['frame_id'],
                'evidence':obj['evidence']})

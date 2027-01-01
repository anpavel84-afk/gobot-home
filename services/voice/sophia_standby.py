"""Negotiated display-only bridge; old firmware never receives new controls."""
from gobot.standby_contract import valid_snapshot

class SophiaStandby:
    def __init__(self,connection):
        self.connection=connection;self.supported=False;self.revision=0
        self.stats={'supported':False,'sent':0,'rendered':False,'stale_receipts':0}
        connection.stats['standby']=self.stats
    def configure(self,hello):
        value=hello.get('host_stream',{}).get('standby_display')
        self.supported=type(value) is int and value==1
        self.stats['supported']=self.supported
    async def announce(self):
        await self.connection.to_brain({'type':'standby_capabilities','display_supported':self.supported})
    async def snapshot(self,data):
        if not self.supported or not valid_snapshot(data) or data['revision']<=self.revision:return
        self.revision=data['revision'];self.stats.update(sent=self.stats['sent']+1,rendered=False)
        await self.connection.send({'type':'gobot_host_standby',**data})
    async def receipt(self,obj):
        if (not self.supported or type(obj.get('revision')) is not int or obj['revision']!=self.revision or
            type(obj.get('rendered')) is not bool or obj.get('evidence') not in
            {'native_framebuffer_invalidated','native_framebuffer_unchanged'}):
            self.stats['stale_receipts']+=1;return
        self.stats['rendered']=obj['rendered']
        await self.connection.timers.notify({'type':'standby_display_ack',
            **{k:obj[k] for k in ['revision','rendered','evidence']}})

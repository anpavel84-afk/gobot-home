"""Opt-in physical standby: shared home source/cache, never a voice/model call."""
import asyncio,time
from datetime import datetime,timezone
from zoneinfo import ZoneInfo
from .weather import condition
from .standby_contract import valid_snapshot

class DirectStandby:
    def __init__(self,session,*,clock=time.time,monotonic=time.monotonic):
        self.session=session;self.clock=clock;self.monotonic=monotonic
        self.supported=False;self.next_check=0.;self.next_weather=0.;self.revision=0
        self.task=None;self.cached=None;self.home=None;self.generation=0
        self.stats={'supported':False,'rendered':False,'source_status':'not_requested','error':None}

    def connected(self):
        s=self.session
        return self.supported and s.source=='device' and s.attached and not s.closed and s.timer_scope_authorized()

    def configure(self,obj):
        if set(obj)!={'type','display_supported'} or type(obj.get('display_supported')) is not bool:
            raise ValueError('invalid_standby_capabilities')
        self.detach();self.supported=obj['display_supported'];self.stats['supported']=self.supported
        self.tick()

    def detach(self):
        self.supported=False;self.generation+=1;self.next_check=0.;self.next_weather=0.
        self.cached=None;self.home=None;self.stats.update(supported=False,rendered=False)
        if self.task and not self.task.done():self.task.cancel()

    def tick(self):
        if not self.connected() or self.monotonic()<self.next_check or self.task and not self.task.done():return
        self.next_check=self.monotonic()+60
        self.task=self.session.spawn(self.refresh(self.generation))

    def place(self):
        s=self.session;store=s.manager.brain.configuration.devices
        try:
            owner=store.scoped_owner(s.offer.device_id,s.offer.client_id)
            p=store.profile(owner).weather
        except ValueError:
            from .device_contract import WeatherPreferences
            p=WeatherPreferences() # No guessed profile or implicit database write.
        allowed=s.capabilities.enabled_now('weather') and p.enabled
        return p,(allowed,p.location_name,p.latitude,p.longitude)

    async def refresh(self,generation):
        try:
            place,key=await asyncio.to_thread(self.place)
            if key!=self.home:self.home=key;self.cached=None;self.next_weather=0.
            if key[0] and self.monotonic()>=self.next_weather:
                self.next_weather=self.monotonic()+900
                try:
                    result=await asyncio.wait_for(self.session.manager.brain.configuration.weather.current(place),6)
                    current_key=(await asyncio.to_thread(self.place))[1]
                    if current_key==key:self.cached=result;self.stats['source_status']='received'
                except asyncio.CancelledError:raise
                except Exception:self.stats['source_status']='source_unavailable'
            if not self.connected() or generation!=self.generation:return
            # Fresh settings/profile are checked after IO, including revocation.
            _,current_key=await asyncio.to_thread(self.place)
            if current_key!=key:self.cached=None;self.home=None;self.next_check=0.;return
            now=int(self.clock());weather=self.cached if key[0] else None
            policy=getattr(self.session.memory_flow,'archive_configuration',{}).get('policy',{})
            zone=(weather or {}).get('timezone') or policy.get('timezone') or 'UTC'
            try:offset=int(datetime.fromtimestamp(now,ZoneInfo(zone)).utcoffset().total_seconds()/60)
            except Exception:offset=0
            fresh=bool(weather and now-1800<=weather.get('observed_at',0)<=now+300)
            icons={'sun':0,'partly_cloudy':1,'cloud':2,'rain':3,'snow':4,'storm':5,'fog':6,'unknown':7}
            self.revision+=1
            data={'revision':self.revision,'utc':now,'utc_offset_minutes':offset,'weather_available':fresh,
                'temperature_tenths':round(weather['temperature']*10) if fresh else 0,
                'weather_icon':icons[condition(weather['weather_code'])[0]] if fresh else 7,
                'observed_at':int(weather['observed_at']) if fresh else 0}
            if not valid_snapshot(data):raise ValueError('invalid_standby_snapshot')
            self.stats.update(revision=self.revision,weather_available=fresh,error=None)
            self.session.emit('standby_snapshot',**data)
        except asyncio.CancelledError:raise
        except Exception:self.stats['error']='standby_source_unavailable'

    def receipt(self,obj):
        if (not self.connected() or set(obj)!={'type','revision','rendered','evidence'} or
            type(obj.get('revision')) is not int or obj['revision']!=self.revision or
            type(obj.get('rendered')) is not bool or obj.get('evidence') not in
            {'native_framebuffer_invalidated','native_framebuffer_unchanged'}):return False
        self.stats['rendered']=obj['rendered']
        self.session.manager.journal.session_event(self.session,'B','standby_receipt',obj)
        return True

#pragma once
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <ctime>
#include <string>

// Presentation only. No network, microphone, wake, playback or grant authority.
namespace gobot_host {
struct StandbyPage {
    bool valid=false,night=false;
    int icon=-1;
    std::string time,date,temperature;
};
class StandbyUi {
    uint32_t revision_=0,utc_=0,observed_=0,reported_revision_=0;
    int offset_=0,temperature_=0,icon_=7;
    uint64_t accepted_ms_=0;
    bool weather_=false,known_=false,reported_visible_=false;
public:
    void ResetTransport(){revision_=0;reported_revision_=0;weather_=false;}
    uint32_t Revision()const{return revision_;}
    bool ObserveRender(bool visible){
        if(!revision_||(reported_revision_==revision_&&reported_visible_==visible))return false;
        reported_revision_=revision_;reported_visible_=visible;return true;
    }
    bool Update(double revision,double utc,double offset,bool weather,
                double temperature,double icon,double observed,uint64_t now){
        auto integer=[](double x,double low,double high){return std::isfinite(x)&&x>=low&&x<=high&&x==std::floor(x);};
        if(!integer(revision,1,0xffffffffULL)||revision<=revision_||
           !integer(utc,1700000000,4102444800ULL)||!integer(offset,-840,840)||
           !integer(temperature,-1000,700)||!integer(icon,0,7)||
           !integer(observed,0,4102444800ULL)||
           (weather&&(observed<utc-1800||observed>utc+300))||
           (!weather&&(temperature!=0||icon!=7||observed!=0)))return false;
        revision_=static_cast<uint32_t>(revision);utc_=static_cast<uint32_t>(utc);
        offset_=static_cast<int>(offset);weather_=weather;temperature_=static_cast<int>(temperature);
        icon_=static_cast<int>(icon);observed_=static_cast<uint32_t>(observed);accepted_ms_=now;known_=true;
        return true;
    }
    StandbyPage Page(uint64_t now)const{
        StandbyPage out;out.valid=true;out.night=true;out.time="--:--";out.date="Нет связи";
        if(!known_||now<accepted_ms_)return out;
        const auto elapsed=(now-accepted_ms_)/1000;
        if(elapsed>=172800)return out; // Keep the landscape, but never an indefinitely unconfirmed clock.
        const int64_t current=static_cast<int64_t>(utc_)+static_cast<int64_t>(elapsed);
        const time_t local=static_cast<time_t>(current+offset_*60);
        struct tm parts{};
#ifdef _WIN32
        if(gmtime_s(&parts,&local)!=0)return out;
#else
        if(!gmtime_r(&local,&parts))return out;
#endif
        char time[8],date[40];
        const char* months[]={"января","февраля","марта","апреля","мая","июня",
            "июля","августа","сентября","октября","ноября","декабря"};
        std::snprintf(time,sizeof(time),"%02d:%02d",parts.tm_hour,parts.tm_min);
        std::snprintf(date,sizeof(date),"%d %s",parts.tm_mday,months[parts.tm_mon]);
        out.valid=true;out.night=parts.tm_hour<6||parts.tm_hour>=19;out.time=time;out.date=date;
        if(weather_&&current-observed_<=1800&&current>=static_cast<int64_t>(observed_)-300){
            const int rounded=temperature_>=0?(temperature_+5)/10:-((-temperature_+5)/10);
            out.temperature=std::to_string(rounded)+"°";out.icon=icon_;
        }
        return out;
    }
};
static_assert(sizeof(StandbyUi)<=48,"Standby state must stay bounded");
}

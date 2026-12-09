#include "touch_screen.h"
#include <host_standby_ui.h>
#include <fstream>
#include <cassert>
void save(const char* name,const touchui::Page& page){
    std::vector<uint16_t> pixels(240*240);touchui::Screen(pixels.data()).draw(page);
    std::ofstream out(name,std::ios::binary);out<<"P6\n240 240\n255\n";
    for(unsigned i=0;i<pixels.size();++i){
        auto c=pixels[i];
        const int x=int(i%240)-120,y=int(i/240)-120;
        unsigned char rgb[]={static_cast<unsigned char>(((c>>11)&31)*255/31),
            static_cast<unsigned char>(((c>>5)&63)*255/63),static_cast<unsigned char>((c&31)*255/31)};
        if(x*x+y*y>=120*120){rgb[0]=12;rgb[1]=20;rgb[2]=26;}
        out.write(reinterpret_cast<char*>(rgb),3);
    }
}
int main(){
    gobot_host::StandbyUi ui;
    touchui::Page p;p.view=touchui::View::Standby;
    auto copy=[&](const gobot_host::StandbyPage& state){p.value=state.time;p.detail=state.date;p.weather=state.temperature;p.icon=state.icon;p.night=state.night;};
    copy(ui.Page(1000));assert(p.value=="--:--");save("standby-unknown.ppm",p);
    assert(ui.Update(1,1795956060,-180,true,242,1,1795956060,1000));copy(ui.Page(1000));save("standby-fresh.ppm",p);
    copy(ui.Page(172801001));assert(p.value=="--:--"&&p.weather.empty());save("standby-expired.ppm",p);
    p.view=touchui::View::Listening;save("standby-listening.ppm",p);
}

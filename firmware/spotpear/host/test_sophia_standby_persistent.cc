#include "host_standby_persistent_ui.h"
#include <cassert>
#include <limits>
#include <iostream>
int main(){
    gobot_host::StandbyUi ui;
    assert(ui.Page(1000).valid && ui.Page(1000).time=="--:--" && ui.Page(1000).temperature.empty());
    const double utc=1795956060; // 2026-11-29 12:41 UTC, 09:41 in the configured home.
    assert(ui.Update(1,utc,-180,true,242,1,utc,1000));
    auto page=ui.Page(1000);
    assert(page.valid&&page.time=="09:41"&&page.date=="29 ноября"&&page.temperature=="24°"&&!page.night);
    assert(ui.Page(61000).time=="09:42");
    assert(ui.Page(1802000).temperature.empty());
    assert(!ui.Update(1,utc,0,false,0,7,0,0));
    assert(!ui.Update(2,utc,-900,false,0,7,0,0));
    assert(!ui.Update(2,utc,0,true,250,2,utc-1801,0));
    assert(!ui.Update(2,utc,0,false,250,2,utc,0));
    assert(!ui.Update(std::numeric_limits<double>::quiet_NaN(),utc,0,false,0,7,0,0));
    assert(ui.Page(0).valid && ui.Page(0).time=="--:--");
    assert(ui.Page(172801001).valid && ui.Page(172801001).time=="--:--" && ui.Page(172801001).temperature.empty());
    ui.ResetTransport();
    assert(ui.Revision()==0&&ui.Page(1000).temperature.empty());
    assert(ui.Update(1,utc,-180,true,-16,6,utc,1000));
    assert(ui.Page(1000).temperature=="-2°");
    assert(ui.Update(2,utc,-180,false,0,7,0,1000));
    assert(ui.Page(1000).temperature.empty());
    std::cout<<"PASS standby clock/date/offset/freshness/validation/replay/reconnect; no audio authority\n";
}

"""Hash-guarded separate successor to installed v421. Never flashes or fetches."""
from pathlib import Path
import argparse,hashlib,json,shutil

VERSION='0.4.22-dev-sophia-standby-v4'
BASE='0.4.21-dev-sophia-timer-v4'
APP_SHA='2e0898e708728973561f3920ddcbebc3c744a488bbf8cac95c72b62891edd68b'

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()

def prepare(source,destination):
    source,destination=source.resolve(),destination.resolve();here=Path(__file__).resolve().parent
    m=json.loads((here/'sophia_timer_v421_manifest.json').read_text())
    expected={**m['baseline_sources'],**m['candidate_sources']}
    if destination.exists() or source==destination or source in destination.parents or destination in source.parents:
        raise ValueError('independent_absent_destination_required')
    size=sum(p.stat().st_size for p in source.rglob('*') if p.is_file() and not p.is_symlink())
    if shutil.disk_usage(destination.parent).free<size+1024**3:
        raise ValueError('insufficient_builder_space_with_one_gib_reserve')
    for name,digest in {**expected,'sdkconfig':m['sdkconfig_sha256'],'build/xiaozhi.bin':APP_SHA}.items():
        if sha(source/name)!=digest:raise ValueError('baseline_source_changed:'+name)
    for name,guard in m['protected_binary_hashes'].items():
        if sha(source/name)!=guard['sha256']:raise ValueError('baseline_asset_changed:'+name)
    shutil.copytree(source,destination,symlinks=True)
    changed=[]
    def replace(name,before,after):
        path=destination/name
        if path.is_symlink():raise ValueError('patch_symlink')
        text=path.read_text()
        if text.count(before)!=1:raise ValueError('ambiguous_anchor:'+name+':'+before[:60])
        path.write_text(text.replace(before,after));changed.append(name)
    for name in ['CMakeLists.txt','main/gobot_build_info.h']:replace(name,BASE,VERSION)
    replace('main/application.h','#include "host_timer_ui.h"','#include "host_timer_ui.h"\n#include "host_standby_ui.h"')
    replace('main/application.h','    gobot_host::TimerUi host_timer_ui_;','    gobot_host::TimerUi host_timer_ui_;\n    gobot_host::StandbyUi host_standby_ui_;')
    replace('main/application.h','    void HostTimerControl(const cJSON* root);','    void HostTimerControl(const cJSON* root);\n    void HostStandbyControl(const cJSON* root);\n    void HostStandbyRendered(bool visible,gobot_host::NativeRenderResult result);')
    replace('main/host_rc1_app.inc','        host_timer_ui_.ResetTransport();','        host_timer_ui_.ResetTransport();\n        host_standby_ui_.ResetTransport();')
    replace('main/host_rc1_app.inc','    if(kind=="gobot_host_timer") {HostTimerControl(root);return;}','    if(kind=="gobot_host_timer") {HostTimerControl(root);return;}\n    if(kind=="gobot_host_standby") {HostStandbyControl(root);return;}')
    replace('main/host_rc1_app.inc','void Application::HostTimerControl(const cJSON* root) {',(here/'standby_methods.inc').read_text()+'\nvoid Application::HostTimerControl(const cJSON* root) {')
    draw='''    if(host_mode_ && host_unified_ && (page.view==View::Ready || page.view==View::Clock)) {
        const auto standby=host_standby_ui_.Page(now);
        if(standby.valid){page.view=View::Standby;page.value=standby.time;page.detail=standby.date;
            page.weather=standby.temperature;page.icon=standby.icon;page.night=standby.night;}
    }
'''
    replace('main/application.cc','    const auto rendered=touchui::Render(page);',draw+'    const auto rendered=touchui::Render(page);\n    HostStandbyRendered(page.view==View::Standby,rendered);')
    replace('main/protocols/websocket_protocol.cc','        cJSON_AddNumberToObject(caps,"timer_display",1);','        cJSON_AddNumberToObject(caps,"timer_display",1);\n        cJSON_AddNumberToObject(caps,"standby_display",1);')
    replace('main/touch_screen.h','Timer, Weather };','Timer, Weather, Standby };')
    replace('main/touch_screen.h','#include "touch_atlas.h"','#include "touch_atlas.h"\n#include "standby_digits.h"')
    replace('main/touch_screen.h','    bool mouth=false;','    bool mouth=false,night=false;')
    replace('main/touch_screen.h','std::string value, detail, badge, engine;','std::string value, detail, badge, engine, weather;')
    replace('main/touch_screen.h','&& engine==b.engine;','&& engine==b.engine && weather==b.weather && night==b.night;')
    replace('main/touch_screen.h','int width=176) {','int width=176,int center=120) {')
    replace('main/touch_screen.h','width=std::min(width, 2*int(std::sqrt(112*112-dy*dy))-4);','width=std::min(width, 2*(int(std::sqrt(112*112-dy*dy))-std::abs(center-120))-4);\n        if(width<=0)return;')
    replace('main/touch_screen.h','int x=120-length/2;','int x=center-length/2;')
    replace('main/touch_screen.h','        case View::Clock:',(here/'standby_renderer.inc').read_text()+'        case View::Clock:')
    before='''            const int r=(((color>>11)*a+(atlas::bg>>11)*(15-a))/15);
            const int g=((((color>>5)&63)*a+((atlas::bg>>5)&63)*(15-a))/15);
            const int b=(((color&31)*a+(atlas::bg&31)*(15-a))/15);
            for(int dy=0;dy<scale;dy++) for(int dx=0;dx<scale;dx++)
                pixel(x+(s.x+i)*scale+dx,y+(s.y+j)*scale+dy,(r<<11)|(g<<5)|b);'''
    after='''            for(int dy=0;dy<scale;dy++) for(int dx=0;dx<scale;dx++) {
                const int px=x+(s.x+i)*scale+dx,py=y+(s.y+j)*scale+dy;
                if((unsigned)px>=240 || (unsigned)py>=240)continue;
                const auto bg=fb_[py*240+px];
                const int r=(((color>>11)*a+(bg>>11)*(15-a))/15);
                const int g=((((color>>5)&63)*a+((bg>>5)&63)*(15-a))/15);
                const int b=(((color&31)*a+(bg&31)*(15-a))/15);
                pixel(px,py,(r<<11)|(g<<5)|b);
            }'''
    replace('main/touch_screen.h',before,after)
    shutil.copyfile(here/'host_standby_ui.h',destination/'main/host_standby_ui.h');changed.append('main/host_standby_ui.h')
    shutil.copyfile(here/'standby_digits.h',destination/'main/standby_digits.h');changed.append('main/standby_digits.h')
    for name,digest in expected.items():
        if sha(source/name)!=digest:raise ValueError('original_changed:'+name)
        if name not in changed and sha(destination/name)!=digest:raise ValueError('protected_source_changed:'+name)
    for name,guard in m['protected_binary_hashes'].items():
        if sha(destination/name)!=guard['sha256']:raise ValueError('protected_asset_changed:'+name)
    report={'version':VERSION,'baseline_version':BASE,'baseline_app_sha256':APP_SHA,
        'baseline_sources':expected,'candidate_sources':{name:sha(destination/name) for name in sorted(set(changed))},
        'sdkconfig_sha256':m['sdkconfig_sha256'],'protected_binary_hashes':m['protected_binary_hashes'],
        'app_slot_capacity':m['app_slot_capacity'],'built':False,'flashed':False,'audio_wake_touch_sources_unchanged':True}
    (destination/'standby-preparation.json').write_text(json.dumps(report,indent=2))
    return report

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--destination',type=Path,required=True);a=p.parse_args()
    r=prepare(a.source,a.destination);print(json.dumps({'prepared':True,'version':r['version'],'changed_sources':len(r['candidate_sources']),'built':False,'flashed':False}))

"""Separate hash-guarded v422 successor. Does not flash or fetch dependencies."""
from pathlib import Path
import argparse,hashlib,json,shutil
VERSION='0.4.23-dev-sophia-images-v1'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def prepare(source,destination):
    source,destination=source.resolve(),destination.resolve();here=Path(__file__).resolve().parent
    report=json.loads((here/'sophia_standby_v422_manifest.json').read_text())
    if destination.exists() or source in destination.parents or destination in source.parents:raise ValueError('independent_absent_destination_required')
    guards={**report['candidate_sources'],'sdkconfig':report['sdkconfig_sha256'],'build/xiaozhi.bin':report['candidate_app_sha256']}
    for name,digest in guards.items():
        if sha(source/name)!=digest:raise ValueError('baseline_changed:'+name)
    size=sum(p.stat().st_size for p in source.rglob('*') if p.is_file() and not p.is_symlink())
    if shutil.disk_usage(destination.parent).free<size+1024**3:raise ValueError('disk_reserve')
    shutil.copytree(source,destination,symlinks=True);changed=[]
    def patch(name,old,new):
        p=destination/name;text=p.read_text()
        if p.is_symlink() or text.count(old)!=1:raise ValueError('ambiguous_anchor:'+name+':'+old[:60])
        p.write_text(text.replace(old,new));changed.append(name)
    for name in ['CMakeLists.txt','main/gobot_build_info.h']:patch(name,report['version'],VERSION)
    patch('main/application.h','#include "host_standby_ui.h"','#include "host_standby_ui.h"\n#include "host_image_native.h"')
    patch('main/application.h','    gobot_host::StandbyUi host_standby_ui_;','    gobot_host::StandbyUi host_standby_ui_;\n    gobot_host::ImageUi host_image_ui_{gobot_host::ImageAlloc,heap_caps_free,gobot_host::ImageDecode};')
    patch('main/application.h','    void HostStandbyControl(const cJSON* root);','    void HostStandbyControl(const cJSON* root);\n    void HostImageControl(const cJSON* root);\n    void HostImageRendered(bool visible,gobot_host::NativeRenderResult result);')
    patch('main/host_rc1_app.inc','void Application::HostStandbyControl(const cJSON* root) {',(here/'image_methods.inc').read_text()+'\nvoid Application::HostStandbyControl(const cJSON* root) {')
    patch('main/host_rc1_app.inc','        host_standby_ui_.ResetTransport();','        host_standby_ui_.ResetTransport();\n        host_image_ui_.ResetTransport();')
    patch('main/host_rc1_app.inc','    if(kind=="gobot_host_standby") {HostStandbyControl(root);return;}','    if(kind=="gobot_host_standby") {HostStandbyControl(root);return;}\n    if(kind=="gobot_host_image_begin"||kind=="gobot_host_image_chunk"||kind=="gobot_host_image_end") {HostImageControl(root);return;}')
    draw='''    if(host_mode_ && host_unified_) {
        const bool blocked=page.view!=View::Thinking && page.view!=View::Speaking;
        if(host_image_ui_.Activity(blocked) && host_ready_) {
            HostControl("gobot_host_image_context",std::string(",\\\"context\\\":")+std::to_string(host_image_ui_.Context())+
                ",\\\"accepting\\\":"+(blocked?"false":"true"));
        }
        if(!blocked && page.badge.empty() && host_image_ui_.Data()) {
            page.view=View::Image;page.image=host_image_ui_.Data();page.image_revision=host_image_ui_.Revision();
        }
    }
'''
    patch('main/application.cc','    const auto rendered=touchui::Render(page);',draw+'    const auto rendered=touchui::Render(page);\n    HostImageRendered(page.view==View::Image,rendered);')
    patch('main/protocols/websocket_protocol.cc','        cJSON_AddNumberToObject(caps,"standby_display",1);','        cJSON_AddNumberToObject(caps,"standby_display",1);\n        cJSON_AddNumberToObject(caps,"image_display",1);')
    patch('main/touch_screen.h','Weather, Standby };','Weather, Standby, Image };')
    patch('main/touch_screen.h','    bool mouth=false,night=false;','    bool mouth=false,night=false;\n    const uint16_t* image=nullptr;uint32_t image_revision=0;')
    patch('main/touch_screen.h','&& night==b.night;','&& night==b.night && image==b.image && image_revision==b.image_revision;')
    patch('main/touch_screen.h','        case View::Standby:{','        case View::Image:\n            if(p.image)std::copy_n(p.image,240*240,fb_);\n            return;\n        case View::Standby:{')
    for name in ['host_image_ui.h','host_image_native.h']:
        shutil.copyfile(here/name,destination/'main'/name);changed.append('main/'+name)
    for name,digest in guards.items():
        if sha(source/name)!=digest:raise ValueError('original_changed:'+name)
        if name not in changed and sha(destination/name)!=digest:raise ValueError('protected_source_changed:'+name)
    for name,guard in report['protected_binary_hashes'].items():
        if sha(destination/name)!=guard['sha256']:raise ValueError('protected_asset_changed:'+name)
    result={**report,'version':VERSION,'baseline_version':report['version'],'baseline_app_sha256':report['candidate_app_sha256'],
        'baseline_app_size':report['candidate_app_size'],'baseline_sources':report['candidate_sources'],
        'candidate_sources':{name:sha(destination/name) for name in sorted(set(changed))},'built':False,'flashed':False}
    for key in ['candidate_version','candidate_app_sha256','candidate_app_size','build','build_status','physical_status_at_build']:result.pop(key,None)
    (destination/'images-preparation.json').write_text(json.dumps(result,indent=2));return result
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--destination',type=Path,required=True);a=p.parse_args();print(json.dumps(prepare(a.source,a.destination)))

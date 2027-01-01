#include "host_standby_ui.h"
#include <cassert>
#include <map>
#include <memory>
#include <vector>
struct cJSON {int type=0;double valuedouble=0;std::string text;std::map<std::string,cJSON> fields;};
const cJSON* cJSON_GetObjectItem(const cJSON* p,const char* key){auto it=p->fields.find(key);return it==p->fields.end()?nullptr:&it->second;}
bool cJSON_IsNumber(const cJSON* p){return p&&p->type==1;}
bool cJSON_IsBool(const cJSON* p){return p&&p->type==2;}
bool cJSON_IsTrue(const cJSON* p){return cJSON_IsBool(p)&&p->valuedouble==1;}
namespace gobot {
uint64_t NowMs(){return 1000;}
const char* String(const cJSON* p,const char* key,size_t limit){auto* v=cJSON_GetObjectItem(p,key);return v&&v->type==3&&v->text.size()<=limit?v->text.c_str():nullptr;}
}
namespace gobot_host {enum class NativeRenderResult {Failed,Unchanged,Invalidated};}
class WebsocketProtocol {
public:bool v2=true;bool HostV2()const{return v2;}
bool HostScope(const char* session,const char* epoch)const{return std::string(session)=="current"&&std::string(epoch)=="current-epoch";}
};
class Application {
public:
    std::unique_ptr<WebsocketProtocol> protocol_=std::make_unique<WebsocketProtocol>();
    bool host_mode_=true,host_ready_=true;unsigned renders=0;
    gobot_host::StandbyUi host_standby_ui_;std::vector<std::string> receipts;
    void RenderGoBot(){++renders;}
    void HostControl(const std::string& type,const std::string& fields){receipts.push_back(type+fields);}
    void HostStandbyControl(const cJSON*);
    void HostStandbyRendered(bool,gobot_host::NativeRenderResult);
};
#include "standby_methods.inc"
int main(){
    Application app;cJSON root;
    root.fields["session_id"]={3,0,"current",{}};root.fields["epoch"]={3,0,"wrong",{}};
    const char* keys[]={"revision","utc","utc_offset_minutes","temperature_tenths","weather_icon","observed_at"};
    const double values[]={1,1795956060,-180,242,1,1795956060};
    for(unsigned i=0;i<6;i++)root.fields[keys[i]]={1,values[i],"",{}};
    root.fields["weather_available"]={2,1,"",{}};
    app.HostStandbyControl(&root);assert(app.renders==0);
    root.fields["epoch"].text="current-epoch";app.HostStandbyControl(&root);assert(app.renders==1);
    app.HostStandbyControl(&root);assert(app.renders==1);
    app.HostStandbyRendered(true,gobot_host::NativeRenderResult::Failed);assert(app.receipts.empty());
    app.HostStandbyRendered(true,gobot_host::NativeRenderResult::Invalidated);assert(app.receipts.size()==1);
    app.HostStandbyRendered(true,gobot_host::NativeRenderResult::Unchanged);assert(app.receipts.size()==1);
    app.HostStandbyRendered(false,gobot_host::NativeRenderResult::Invalidated);assert(app.receipts.size()==2);
    root.fields["revision"].valuedouble=2;root.fields["weather_available"].type=1;
    app.HostStandbyControl(&root);assert(app.renders==1);
    root.fields["weather_available"].type=2;app.protocol_->v2=false;
    app.HostStandbyControl(&root);assert(app.renders==1);
}

#include "host_image_ui.h"
#include <string>
#include <cmath>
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
    gobot_host::ImageUi host_image_ui_{std::malloc,std::free,decode};std::vector<std::string> receipts;
    void RenderGoBot(){++renders;}
    void HostControl(const std::string& type,const std::string& fields){receipts.push_back(type+fields);}
    static bool decode(uint8_t*,size_t,uint16_t*,size_t){return true;}
    void HostImageControl(const cJSON*);
    void HostImageRendered(bool,gobot_host::NativeRenderResult);
};
long esp_timer_get_time(){return 0;}
int mbedtls_base64_decode(uint8_t* out,size_t,size_t* n,const uint8_t* in,size_t count){
    if(count!=8||std::memcmp(in,"AQIDBA==",8))return -1;
    const uint8_t data[]={1,2,3,4};std::memcpy(out,data,4);*n=4;return 0;
}
#include "image_methods.inc"
int main(){
    Application app;cJSON root;
    root.fields["session_id"]={3,0,"current",{}};root.fields["epoch"]={3,0,"wrong",{}};
    root.fields["type"]={3,0,"gobot_host_image_begin",{}};
    root.fields["context"]={1,1,"",{}};root.fields["revision"]={1,1,"",{}};
    root.fields["bytes"]={1,4,"",{}};root.fields["crc32"]={1,3057449933,"",{}};
    app.HostImageControl(&root);assert(!app.host_image_ui_.Data());
    root.fields["epoch"].text="current-epoch";app.HostImageControl(&root);
    root.fields["type"].text="gobot_host_image_chunk";
    root.fields["offset"]={1,0,"",{}};root.fields["data"]={3,0,"AQIDBA==",{}};
    app.HostImageControl(&root);
    root.fields["type"].text="gobot_host_image_end";app.HostImageControl(&root);
    assert(app.host_image_ui_.Data()&&app.renders==1&&app.receipts.size()==1);
    app.HostImageRendered(true,gobot_host::NativeRenderResult::Failed);assert(app.receipts.size()==1);
    app.HostImageRendered(true,gobot_host::NativeRenderResult::Invalidated);assert(app.receipts.size()==2);
    app.HostImageRendered(true,gobot_host::NativeRenderResult::Unchanged);assert(app.receipts.size()==2);
    app.host_image_ui_.Activity(true);app.HostImageControl(&root);assert(app.renders==1);
}

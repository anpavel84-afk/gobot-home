#include "host_image_ui.h"
#include <cassert>
#include <algorithm>
#include <cstdio>
static size_t bytes=0,peak=0;
void* alloc(size_t n){auto* p=static_cast<size_t*>(std::malloc(n+sizeof(size_t)));*p=n;bytes+=n;peak=std::max(peak,bytes);return p+1;}
void release(void* p){if(p){auto* q=static_cast<size_t*>(p)-1;bytes-=*q;std::free(q);}}
bool decode(uint8_t* p,size_t n,uint16_t* out,size_t capacity){if(n!=4||p[0]!=1)return false;assert(capacity==115200);std::memset(out,0xff,capacity);return true;}
uint32_t crc(const uint8_t* p,size_t size){uint32_t c=~0u;for(size_t i=0;i<size;i++){c^=p[i];for(int k=0;k<8;k++)c=(c>>1)^(0xedb88320u&-(c&1));}return ~c;}
int main(){
    const uint8_t malformed[]={255,216,255,224,255,255,255,217};
    assert(!gobot_host::BaselineJpeg240(malformed,sizeof(malformed)));
    for(size_t size=0;size<sizeof(malformed);size++)assert(!gobot_host::BaselineJpeg240(malformed,size));
    const uint8_t sample[]={1,2,3,4};
    {
        gobot_host::ImageUi ui(alloc,release,decode);
        assert(!ui.Begin(1,1,65537,0,0));
        assert(ui.Begin(1,1,4,crc(sample,4),0));
        assert(!ui.Chunk(1,1,2,sample,2,0));
        assert(ui.Chunk(1,1,0,sample,2,0));assert(ui.Chunk(1,1,0,sample,2,0));
        assert(!ui.End(1,1,0));assert(ui.Chunk(1,1,2,sample+2,2,0));assert(ui.End(1,1,0));
        assert(ui.Data()[0]==65535&&ui.Rendered()&&!ui.Rendered());
        assert(!ui.Begin(1,1,4,crc(sample,4),0));
        assert(ui.Begin(1,2,4,0,0));assert(ui.Chunk(1,2,0,sample,4,0));assert(!ui.End(1,2,0));
        assert(ui.Data()&&ui.Revision()==1); // Failed Stage 2 retains valid Stage 1.
        assert(ui.Activity(true)&&!ui.Data()&&ui.Context()==2);
        assert(!ui.Begin(2,3,4,0,0));assert(!ui.Begin(1,3,4,0,0));
        assert(ui.Activity(false));assert(ui.Begin(2,3,4,crc(sample,4),0));
        assert(!ui.Chunk(2,3,0,sample,4,15001));
        ui.Clear();assert(!ui.Data()&&!ui.End(2,3,1));
        ui.ResetTransport();assert(ui.Context()==3&&ui.Activity(false));
        assert(ui.Begin(3,1,4,crc(sample,4),0)); // New gateway revision starts afresh.
        assert(!ui.Chunk(2,3,0,sample,4,0));
    }
    assert(bytes==0&&peak<=2*115200+65536);std::puts("image state PASS; bounded memory, replay, context, CRC, failure and clear");
}

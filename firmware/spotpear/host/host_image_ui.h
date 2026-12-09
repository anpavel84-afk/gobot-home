#pragma once
#include <cstdint>
#include <cstdlib>
#include <cstring>
#include <utility>

namespace gobot_host {
inline bool BaselineJpeg240(const uint8_t* data,size_t size){
    if(size<4||data[0]!=255||data[1]!=216||data[size-2]!=255||data[size-1]!=217)return false;
    size_t pos=2;
    while(pos+4<=size){
        if(data[pos]!=255)return false;
        const unsigned marker=data[pos+1],length=(unsigned(data[pos+2])<<8)|data[pos+3];
        if(length<2||length>size-pos-2)return false;
        if(marker==192)return length==17&&data[pos+4]==8&&data[pos+5]==0&&data[pos+6]==240&&
            data[pos+7]==0&&data[pos+8]==240&&data[pos+9]==3;
        if(marker==194||marker==218||marker==217||marker==216)return false;
        pos+=length+2;
    }
    return false;
}
// Fixed-size baseline JPEG -> RGB565. All methods run on Application's queue.
// No URL, network, microphone, permissions or tasks are controlled here.
class ImageUi {
public:
    using Alloc=void*(*)(size_t);
    using Free=void(*)(void*);
    using Decode=bool(*)(uint8_t*,size_t,uint16_t*,size_t);
    static constexpr size_t MaxJpeg=65536,Pixels=240*240;
private:
    Alloc alloc_;Free free_;Decode decode_;
    uint8_t* jpeg_=nullptr;uint16_t* pixels_=nullptr;
    uint32_t context_=1,revision_=0,shown_=0,crc_=0;
    size_t size_=0,used_=0;
    uint64_t started_=0;
    bool reported_=false,blocked_=false;
    void DropTransfer(){if(jpeg_)free_(jpeg_);jpeg_=nullptr;size_=used_=0;}
public:
    ImageUi(Alloc a,Free f,Decode d):alloc_(a),free_(f),decode_(d){}
    ~ImageUi(){Clear();}
    ImageUi(const ImageUi&)=delete;ImageUi& operator=(const ImageUi&)=delete;
    uint32_t Context()const{return context_;}
    uint32_t Revision()const{return shown_;}
    const uint16_t* Data()const{return pixels_;}
    void Clear(){DropTransfer();if(pixels_)free_(pixels_);pixels_=nullptr;shown_=0;reported_=false;}
    void ResetTransport(){Clear();revision_=0;++context_;blocked_=true;}
    bool Activity(bool blocked){
        if(blocked==blocked_)return false;
        blocked_=blocked;
        if(blocked){Clear();++context_;}
        return true;
    }
    bool Begin(uint32_t context,uint32_t revision,size_t bytes,uint32_t crc,uint64_t now){
        if(blocked_||context!=context_||!revision||revision<=revision_||bytes<4||bytes>MaxJpeg)return false;
        DropTransfer();revision_=revision;size_=bytes;crc_=crc;started_=now;
        jpeg_=static_cast<uint8_t*>(alloc_(size_));return jpeg_!=nullptr;
    }
    bool Chunk(uint32_t context,uint32_t revision,size_t offset,const uint8_t* data,size_t count,uint64_t now){
        if(!jpeg_||blocked_||context!=context_||revision!=revision_||!count||count>1536||now<started_||now-started_>15000)return false;
        if(offset<used_)return count<=used_-offset&&std::memcmp(jpeg_+offset,data,count)==0;
        if(offset!=used_||count>size_-used_)return false;
        std::memcpy(jpeg_+used_,data,count);used_+=count;return true;
    }
    bool End(uint32_t context,uint32_t revision,uint64_t now){
        if(!jpeg_||blocked_||context!=context_||revision!=revision_||used_!=size_||now<started_||now-started_>15000)return false;
        uint32_t crc=0xffffffff;
        for(size_t i=0;i<size_;++i){crc^=jpeg_[i];for(int n=0;n<8;n++)crc=(crc>>1)^(0xedb88320u&-(crc&1));}
        if((crc^0xffffffff)!=crc_){DropTransfer();return false;}
        auto* next=static_cast<uint16_t*>(alloc_(Pixels*2));
        if(!next){DropTransfer();return false;}
        const bool valid=decode_(jpeg_,size_,next,Pixels*2);DropTransfer();
        if(!valid){free_(next);return false;}
        if(pixels_)free_(pixels_);
        pixels_=next;shown_=revision_;reported_=false;return true;
    }
    bool Rendered(){if(!shown_||reported_)return false;reported_=true;return true;}
};
}

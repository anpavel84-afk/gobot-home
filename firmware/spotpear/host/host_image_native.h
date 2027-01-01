#pragma once
#include "host_image_ui.h"
#include <esp_heap_caps.h>
#include <jpeg_decoder.h>
#include <mbedtls/base64.h>
namespace gobot_host {
inline void* ImageAlloc(size_t size){return heap_caps_malloc(size,MALLOC_CAP_SPIRAM|MALLOC_CAP_8BIT);}
inline bool ImageDecode(uint8_t* data,size_t size,uint16_t* out,size_t capacity){
    if(!BaselineJpeg240(data,size))return false;
    esp_jpeg_image_cfg_t cfg{};
    cfg.indata=data;cfg.indata_size=size;cfg.out_format=JPEG_IMAGE_FORMAT_RGB565;
    esp_jpeg_image_output_t info{};
    if(esp_jpeg_get_image_info(&cfg,&info)!=ESP_OK||info.width!=240||info.height!=240||info.output_len!=115200)return false;
    cfg.outbuf=reinterpret_cast<uint8_t*>(out);cfg.outbuf_size=capacity;
    return esp_jpeg_decode(&cfg,&info)==ESP_OK&&info.width==240&&info.height==240&&info.output_len==capacity;
}
}

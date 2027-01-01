void Application::HostImageControl(const cJSON* root) {
    auto* ws=static_cast<WebsocketProtocol*>(protocol_.get());
    const auto session=gobot::String(root,"session_id",80),epoch=gobot::String(root,"epoch",80);
    if(!host_mode_||!host_ready_||!ws||!ws->HostV2()||!session||!epoch||!ws->HostScope(session,epoch))return;
    auto number=[root](const char* key,uint32_t& out){
        const auto n=cJSON_GetObjectItem(root,key);
        if(!cJSON_IsNumber(n)||!std::isfinite(n->valuedouble)||n->valuedouble<0||
           n->valuedouble>0xffffffffULL||std::floor(n->valuedouble)!=n->valuedouble)return false;
        out=static_cast<uint32_t>(n->valuedouble);return true;
    };
    uint32_t context,revision;
    if(!number("context",context)||!number("revision",revision))return;
    const auto kind=gobot::String(root,"type",80);if(!kind)return;
    if(std::strcmp(kind,"gobot_host_image_begin")==0){
        uint32_t bytes,crc;if(!number("bytes",bytes)||!number("crc32",crc))return;
        host_image_ui_.Begin(context,revision,bytes,crc,gobot::NowMs());
    } else if(std::strcmp(kind,"gobot_host_image_chunk")==0){
        uint32_t offset;const auto text=gobot::String(root,"data",2048);
        if(!number("offset",offset)||!text||!std::strlen(text))return;
        uint8_t chunk[1536];size_t count=0;
        if(mbedtls_base64_decode(chunk,sizeof(chunk),&count,reinterpret_cast<const uint8_t*>(text),std::strlen(text))!=0)return;
        host_image_ui_.Chunk(context,revision,offset,chunk,count,gobot::NowMs());
    } else if(std::strcmp(kind,"gobot_host_image_end")==0){
        const auto start=esp_timer_get_time();
        const bool valid=host_image_ui_.End(context,revision,gobot::NowMs());
        HostControl("gobot_host_image_ack",std::string(",\"context\":")+std::to_string(context)+
            ",\"revision\":"+std::to_string(revision)+",\"state\":\""+(valid?"decoded":"failed")+
            "\",\"decode_us\":"+std::to_string(esp_timer_get_time()-start));
        if(valid)RenderGoBot();
    }
}

void Application::HostImageRendered(bool visible,gobot_host::NativeRenderResult result){
    if(!visible||result==gobot_host::NativeRenderResult::Failed||!host_image_ui_.Rendered())return;
    HostControl("gobot_host_image_ack",std::string(",\"context\":")+std::to_string(host_image_ui_.Context())+
        ",\"revision\":"+std::to_string(host_image_ui_.Revision())+",\"state\":\"rendered\",\"evidence\":\""+
        (result==gobot_host::NativeRenderResult::Invalidated?"native_framebuffer_invalidated":"native_framebuffer_unchanged")+"\"");
}

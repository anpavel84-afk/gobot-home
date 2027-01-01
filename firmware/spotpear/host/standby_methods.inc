void Application::HostStandbyControl(const cJSON* root) {
    auto* ws=static_cast<WebsocketProtocol*>(protocol_.get());
    const auto session=gobot::String(root,"session_id",80),epoch=gobot::String(root,"epoch",80);
    if(!host_mode_||!host_ready_||!ws||!ws->HostV2()||!session||!epoch||!ws->HostScope(session,epoch))return;
    const char* names[]={"revision","utc","utc_offset_minutes","temperature_tenths","weather_icon","observed_at"};
    double values[6];
    for(unsigned i=0;i<6;i++){
        const auto item=cJSON_GetObjectItem(root,names[i]);if(!cJSON_IsNumber(item))return;
        values[i]=item->valuedouble;
    }
    const auto weather=cJSON_GetObjectItem(root,"weather_available");if(!cJSON_IsBool(weather))return;
    if(!host_standby_ui_.Update(values[0],values[1],values[2],cJSON_IsTrue(weather),
                               values[3],values[4],values[5],gobot::NowMs()))return;
    RenderGoBot(); // Display only: no media/identity/permission change.
}

void Application::HostStandbyRendered(bool visible,gobot_host::NativeRenderResult result) {
    auto* ws=static_cast<WebsocketProtocol*>(protocol_.get());
    if(!host_mode_||!host_ready_||!ws||!ws->HostV2()||result==gobot_host::NativeRenderResult::Failed||
       !host_standby_ui_.ObserveRender(visible))return;
    HostControl("gobot_host_standby_ack",std::string(",\"revision\":")+
        std::to_string(host_standby_ui_.Revision())+",\"rendered\":"+(visible?"true":"false")+
        ",\"evidence\":\""+(result==gobot_host::NativeRenderResult::Invalidated?
            "native_framebuffer_invalidated":"native_framebuffer_unchanged")+"\"");
}

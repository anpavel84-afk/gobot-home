        case View::Standby:{
            auto rgb=[](unsigned r,unsigned g,unsigned b)->uint16_t{return ((r>>3)<<11)|((g>>2)<<5)|(b>>3);};
            const uint16_t sky=p.night?rgb(16,28,48):rgb(23,59,69);
            std::fill_n(fb_,240*240,sky);
            for(int x=0;x<240;x++){
              const int first=172-int(15*std::sin(x/65.0));
              const int second=207-int(12*std::sin(x/55.0+1));
              for(int y=0;y<240;y++){
                const int d=(x-185)*(x-185)+(y-55)*(y-55);
                if(d<31*31)pixel(x,y,p.night?rgb(40,59,88):rgb(49,91,92));
                if(d<13*13)pixel(x,y,p.night?rgb(201,215,232):atlas::amber);
                if(y>=first)pixel(x,y,p.night?rgb(23,45,58):rgb(36,80,79));
                if(y>=second)pixel(x,y,p.night?rgb(29,61,69):rgb(48,99,91));
              }
            }
            text(p.detail,54,atlas::ink,1,144);
            standby_digits::Draw(fb_,p.value,120,134,false,atlas::ink);
            if(!p.weather.empty()){
                if(p.icon>=0&&p.icon<=5)sprite(21+p.icon,65,148,atlas::blue);
                else if(p.icon==6)for(int y:{155,163,171})for(int x=67;x<102;x++)pixel(x,y,atlas::blue);
                standby_digits::Draw(fb_,p.weather,145,181,true,atlas::mint);
                text("Дом",189,atlas::ink,1,130);
            } else text("Нет свежей погоды",155,atlas::muted,1,156);
            if(!p.badge.empty())text(p.badge,30,atlas::amber,1,120);
            return;
        }

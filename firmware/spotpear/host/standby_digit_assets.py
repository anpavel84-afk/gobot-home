"""Small smooth numeric atlas from the existing OFL Noto Sans, no AI/assets API."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import argparse,hashlib

ROOT=Path(__file__).resolve().parents[3]
FONT=ROOT/'services/phone/dist/noto-sans.ttf'

def generate(path):
    codes=[*range(48,58),58,45,176];pixels=[];glyphs=[]
    for size in [52,30]:
        font=ImageFont.truetype(str(FONT),size)
        for code in codes:
            box=font.getbbox(chr(code),anchor='ls');x,y,r,b=box;w,h=max(1,r-x),max(1,b-y)
            image=Image.new('L',(w,h));ImageDraw.Draw(image).text((-x,-y),chr(code),font=font,fill=255,anchor='ls')
            alpha=list(image.getdata());pos=len(pixels)
            if len(alpha)%2:alpha.append(0)
            pixels.extend((a&240)|(b>>4) for a,b in zip(alpha[::2],alpha[1::2]))
            glyphs.append((pos,x,y,w,h,round(font.getlength(chr(code)))))
    body='''#pragma once
// Generated from project Noto Sans (SIL OFL); numeric subset only.
#include <cstdint>
#include <string>
namespace standby_digits {
struct Glyph {uint32_t pos;int8_t x,y;uint8_t w,h,advance;};
'''
    body+='// Font SHA256: '+hashlib.sha256(FONT.read_bytes()).hexdigest()+'\n'
    body+='constexpr unsigned codes[]={'+','.join(map(str,codes))+'};\nconstexpr unsigned char pixels[]={\n'
    body+='\n'.join(','.join(map(str,pixels[i:i+64]))+',' for i in range(0,len(pixels),64))+'\n};\n'
    body+='constexpr Glyph glyphs[]={\n'+''.join('{'+','.join(map(str,g))+'},\n' for g in glyphs)+'};\n'
    body+='''inline void Draw(uint16_t* fb,const std::string& text,int center,int baseline,bool small,uint16_t color){
    if(text.size()>12)return;
    auto next=[&](size_t& i){unsigned c=static_cast<unsigned char>(text[i++]);
        if(c==0xc2 && i<text.size()){c=((c&31)<<6)|(static_cast<unsigned char>(text[i++])&63);}
        return c;};
    auto glyph=[&](unsigned code)->const Glyph*{
        for(unsigned j=0;j<13;j++){if(codes[j]==code)return &glyphs[j+(small?13:0)];}
        return nullptr;};
    int width=0;for(size_t i=0;i<text.size();){const auto* g=glyph(next(i));if(g)width+=g->advance;}
    int left=center-width/2;
    for(size_t i=0;i<text.size();){
        const auto* g=glyph(next(i));if(!g)continue;
        for(unsigned y=0;y<g->h;y++)for(unsigned x=0;x<g->w;x++){
            const int px=left+g->x+int(x),py=baseline+g->y+int(y);
            if((unsigned)px>=240 || (unsigned)py>=240)continue;
            const unsigned n=y*g->w+x,a=(pixels[g->pos+n/2]>>(n%2?0:4))&15;if(!a)continue;
            const auto bg=fb[py*240+px];
            const int r=(((color>>11)*a+(bg>>11)*(15-a))/15);
            const int green=((((color>>5)&63)*a+((bg>>5)&63)*(15-a))/15);
            const int b=(((color&31)*a+(bg&31)*(15-a))/15);
            fb[py*240+px]=(r<<11)|(green<<5)|b;
        }
        left+=g->advance;
    }
}
}
'''
    path.write_text(body,encoding='ascii',newline='\n')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('output',type=Path);generate(p.parse_args().output)

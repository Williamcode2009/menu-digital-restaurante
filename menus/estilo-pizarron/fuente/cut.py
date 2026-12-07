from PIL import Image, ImageDraw, ImageFilter
import numpy as np
E={'a_queka':(166,80,145,82),'a_sope':(170,98,166,80),'a_tacos':(178,112,182,108),'a_torta':(162,88,160,90),'a_nachos':(215,98,205,70),
'b_nachos':(130,104,102,86),'b_consome':(90,62,88,60),'b_huarache':(108,86,89,64),'b_tacos':(98,82,92,74),'b_torta':(102,70,98,66)}
for k,(cx,cy,rx,ry) in E.items():
    im=Image.open(f'food/{k}.png').convert('RGB')
    S=3; W,H=im.size
    pad=40; big=Image.new('L',((W+2*pad)*S,(H+2*pad)*S),0); d=ImageDraw.Draw(big)
    d.ellipse([(pad+cx-rx)*S,(pad+cy-ry)*S,(pad+cx+rx)*S,(pad+cy+ry)*S],fill=255)
    m=big.resize((W+2*pad,H+2*pad),Image.LANCZOS).filter(ImageFilter.GaussianBlur(2.2)).crop((pad,pad,pad+W,pad+H))
    a=np.array(m).astype(float)
    # dark background -> transparent too
    lum=np.array(im).max(2).astype(float)
    core=Image.new('L',(W*S,H*S),0); ImageDraw.Draw(core).ellipse([(cx-rx*0.82)*S,(cy-ry*0.78)*S,(cx+rx*0.82)*S,(cy+ry*0.78)*S],fill=255)
    core=np.array(core.resize((W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(5))).astype(float)/255
    la=np.clip((lum-18)/45,0,1)**0.6
    a=a*np.maximum(core,la)
    fy=np.clip(np.minimum(np.arange(H),H-1-np.arange(H))/(H*0.09),0,1); fx=np.clip(np.minimum(np.arange(W),W-1-np.arange(W))/(W*0.07),0,1)
    a=a*(fy[:,None]**1.5)*(fx[None,:]**1.5)
    up=im.resize((W*3,H*3),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,60,2))
    out=up.convert('RGBA'); out.putalpha(Image.fromarray(a.astype(np.uint8)).resize(up.size,Image.LANCZOS))
    out.save(f'food/cut_{k}.png')
# preview on dark board
ims=[Image.open(f'food/cut_{k}.png') for k in E]
sheet=Image.new('RGB',(2400,1300),(30,28,26)); x=y=0; rowh=0
for i in ims:
    i=i.resize((i.width//2,i.height//2))
    if x+i.width>2400: x=0; y+=rowh; rowh=0
    sheet.paste(i,(x,y),i); x+=i.width; rowh=max(rowh,i.height)
sheet.resize((1200,650)).save('sheet2.png')

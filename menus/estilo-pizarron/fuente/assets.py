import numpy as np
from PIL import Image, ImageDraw, ImageFilter
rng=np.random.default_rng(3)
W,H=1200,1500; S=2
# ---- chalkboard ----
def blurnoise(w,h,sigma):
    n=Image.fromarray((rng.random((h,w))*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(sigma))
    a=np.array(n).astype(float); return (a-a.mean())/(a.std()+1e-6)
w,h=W*S,H*S
low=blurnoise(w//8,h//8,6); low=np.array(Image.fromarray(((low*40)+128).clip(0,255).astype(np.uint8)).resize((w,h),Image.BICUBIC)).astype(float)-128
mid=blurnoise(w//2,h//2,2); mid=np.array(Image.fromarray(((mid*40)+128).clip(0,255).astype(np.uint8)).resize((w,h),Image.BICUBIC)).astype(float)-128
fine=rng.normal(0,1,(h,w))
yy,xx=np.mgrid[0:h,0:w]; r=np.sqrt(((xx-w/2)/(w*0.62))**2+((yy-h*0.45)/(h*0.62))**2)
vig=np.clip(1-0.55*r**2,0.35,1)
base=np.array([34,31,28],float)
lum=(base[None,None,:]+ (low*0.22+mid*0.12+fine*5)[...,None])*vig[...,None]
# chalk smears
sm=Image.new('L',(w,h),0); d=ImageDraw.Draw(sm)
for _ in range(40):
    x,y=rng.integers(0,w),rng.integers(0,h); L=rng.integers(150,600); a=rng.uniform(-0.3,0.3)
    d.line([(x,y),(x+L*np.cos(a),y+L*np.sin(a))],fill=int(rng.integers(6,16)),width=int(rng.integers(30,90)))
sm=np.array(sm.filter(ImageFilter.GaussianBlur(30))).astype(float)
lum=lum+sm[...,None]*0.9
Image.fromarray(lum.clip(0,255).astype(np.uint8)).save('build/board.jpg',quality=92)
# ---- textile (cross-stitch) ----
pal=[(214,36,110),(240,138,36),(245,197,24),(38,150,78),(31,163,163),(123,63,160),(200,16,46),(255,105,150)]
def textile(cols,rows,cell=8,seed=0):
    r=np.random.default_rng(seed)
    img=Image.new('RGB',(cols*cell*S,rows*cell*S),(26,18,16)); d=ImageDraw.Draw(img)
    P=14
    for j in range(rows):
        band=(j//P)
        for i in range(cols):
            ii=(i+band*7)%P; jj=j%P
            dd=abs(ii-P//2)+abs(jj-P//2)
            if dd>P//2: k=(band*3+ (0 if (i//P+j//P)%2 else 4))%len(pal); 
            else: k=(dd//2+band*2+i//P)%len(pal)
            if dd==P//2 or (jj==0): k=None
            if k is None:
                c=(40,26,22) if dd!=P//2 else (240,225,190)
            else: c=pal[k]
            c=tuple(int(np.clip(v*r.uniform(.82,1.08),0,255)) for v in c)
            x0,y0=i*cell*S,j*cell*S; e=cell*S
            m=1.2*S
            d.line([(x0+m,y0+m),(x0+e-m,y0+e-m)],fill=c,width=int(2.6*S))
            d.line([(x0+e-m,y0+m),(x0+m,y0+e-m)],fill=tuple(min(255,int(v*1.12)) for v in c),width=int(2.6*S))
    return img
textile(60,40,seed=1).save('build/textile_corner.png')
textile(160,12,seed=2).save('build/textile_band.png')
# ---- distress mask ----
n=blurnoise(1600,400,1.2); n2=rng.random((400,1600))
a=np.where((n>2.0)|(n2>0.985),0,255).astype(np.uint8)
Image.fromarray(np.dstack([np.full_like(a,255)]*3+[a])).filter(ImageFilter.GaussianBlur(0.6)).save('build/distress.png')

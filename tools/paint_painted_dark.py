"""Earth-pigment versions of five old pictures, for the Painted Dark (26 Dec 2026)."""
import numpy as np
from PIL import Image
C="assets/creatures/"
rng=np.random.default_rng(7)
def paint(src,dst,stops,flip=True):
    im=Image.open(C+src+".png").convert("RGBA");a=np.asarray(im).astype(np.float32)
    l=(a[...,:3]@np.array([.3,.59,.11]))/255; m=a[...,3]>40
    lo,hi=np.percentile(l[m],[3,97]); l=np.clip((l-lo)/(hi-lo),0,1)
    q=np.round(l*4)/4*.6+l*.4
    xs=np.linspace(0,1,len(stops)); st=np.array(stops,np.float32)
    o=np.stack([np.interp(q,xs,st[:,i]) for i in range(3)],-1)
    h,w=l.shape; g=rng.random((h//6+2,w//6+2)); g=np.asarray(Image.fromarray((g*255).astype(np.uint8)).resize((w,h),Image.BICUBIC))/255.
    chalk=(g>.8)&(q>.35); o[chalk]=o[chalk]*.65+np.array([232,220,196])*.35
    o*= (.94+.12*g)[...,None]
    r=np.dstack([np.clip(o,0,255),a[...,3]]).astype(np.uint8); r=Image.fromarray(r)
    if flip: r=r.transpose(Image.FLIP_LEFT_RIGHT)
    r.save(C+dst+".png")
paint("kw_lamp_miner","pd_red_miner",[(40,16,14),(130,38,24),(186,66,36),(222,150,96)])
paint("kw_white_ram","pd_ochre_ram",[(46,26,14),(150,84,24),(214,150,50),(240,206,130)])
paint("cs_lantern_moth","pd_blue_moth",[(16,22,44),(28,62,120),(56,116,176),(206,222,220)])
paint("kw_far_hound","pd_first_drawing",[(30,12,12),(112,28,20),(178,48,28),(226,120,70)])
paint("kw_last_lamp","pd_second_light",[(120,40,10),(240,130,30),(255,214,110),(255,252,230)])

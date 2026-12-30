# <work>/check-env/bin/python cut.py <work> <photo folder> <team folder> key[:x0,y0,x1,y1] ...   background removal -> cut_<key>.png
# The optional box (pixels in the photo) keeps one person or crops out a crest or sponsor logo. It is applied after the mask is made, from a
# slightly larger area, so the model still sees the whole shoulder. Look at every result with edges.py: a missing shoulder or a coloured rim shows at once there.
# Model: BiRefNet portrait (MIT) at 1024 px. Then pymatting works out the true colour of half-transparent pixels, so no rim of the old background stays in the hair.
import sys,glob,numpy as np,onnxruntime as ort
from PIL import Image,ImageFilter
from pymatting import estimate_foreground_ml
work,src,out=sys.argv[1:4];o=ort.SessionOptions();o.enable_cpu_mem_arena=False
s=ort.InferenceSession(work+'/cut/birefnet.onnx',o,providers=['CPUExecutionProvider']);inp=s.get_inputs()[0]
for a in sys.argv[4:]:
    n,box=(a.split(':')+[''])[:2];im=Image.open([f for f in glob.glob(f'{src}/{n}.*')][0]).convert('RGB');b=(0,0,*im.size)
    if box:
        b=tuple(map(int,box.split(',')));w,h=b[2]-b[0],b[3]-b[1];e=(max(0,b[0]-w//4),max(0,b[1]-h//4),min(im.width,b[2]+w//4),min(im.height,b[3]+h//2));im=im.crop(e);b=(b[0]-e[0],b[1]-e[1],b[2]-e[0],b[3]-e[1])
    x=(np.asarray(im.resize((1024,1024),Image.LANCZOS),'float32')/255-[.485,.456,.406])/[.229,.224,.225]
    m=s.run(None,{inp.name:x.transpose(2,0,1)[None].astype('float32')})[-1][0,0];m=1/(1+np.exp(-np.clip(m,-30,30)))
    im=im.crop(b);f=(m*255).astype('uint8');big=Image.fromarray(f).resize((e[2]-e[0],e[3]-e[1]) if box else im.size,Image.BICUBIC).crop(b)
    k=max(1,900/im.height) if im.height<900 else min(1,1600/im.height);im=im.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS)
    A=np.asarray(big.resize(im.size,Image.BICUBIC),'float32')/255;A=np.clip((A-.06)/.88,0,1)          # drop the faint haze, keep soft hair
    from scipy.ndimage import label
    L,c=label(A>.3)                                                                                       # keep the person only, not loose scraps
    if c>1:
        z=np.bincount(L.ravel());z[0]=0;keep=Image.fromarray(((L==z.argmax())*255).astype('uint8')).filter(ImageFilter.MaxFilter(9));A=A*(np.asarray(keep)>0)
    F=estimate_foreground_ml(np.asarray(im,'float64')/255,A.astype('float64'))
    # where the photo itself ends at an arm, fade it, so a big picture has no straight vertical edge
    H,W=A.shape;d=max(8,W//14)
    for side in(0,1):
        col=A[:,:3].max(1) if side==0 else A[:,-3:].max(1)
        if (col>.5).sum()>H*.02:
            g=np.ones(W,'float32');r=np.linspace(0,1,d)**1.5
            if side==0:g[:d]=r
            else:g[-d:]=r[::-1]
            A=A*g[None]
    Image.fromarray((np.dstack([np.clip(F,0,1),A])*255+.5).astype('uint8'),'RGBA').save(f'{out}/cut_{n}.png');print(n,im.size,flush=True)

# <work>/check-env/bin/python cut.py <work> <photo folder> <team folder> key[:x0,y0,x1,y1] ...   background removal -> cut_<key>.png
# The optional box (pixels in the photo) keeps one person or crops out a crest or sponsor logo.
import sys,glob,numpy as np,onnxruntime as ort
from PIL import Image,ImageFilter
work,src,out=sys.argv[1:4];s=ort.InferenceSession(work+'/cut/person.onnx',providers=['CPUExecutionProvider']);inp=s.get_inputs()[0]
for a in sys.argv[4:]:
    n,box=(a.split(':')+[''])[:2];im=Image.open([f for f in glob.glob(f'{src}/{n}.*')][0]).convert('RGB')
    if box: im=im.crop(tuple(map(int,box.split(','))))
    S=320
    x=np.asarray(im.resize((S,S),Image.LANCZOS),dtype='float32');x/=x.max();x=(x-[.485,.456,.406])/[.229,.224,.225]
    m=s.run(None,{inp.name:x.transpose(2,0,1)[None].astype('float32')})[0][0,0];m=(m-m.min())/(m.max()-m.min())
    k=max(1,900/im.height);im=im.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS)
    M=Image.fromarray((m*255).astype('uint8')).resize(im.size,Image.BICUBIC).filter(ImageFilter.GaussianBlur(2));M=M.point(lambda v:0 if v<95 else 255 if v>175 else int((v-95)*255/80))
    # where the photo itself ends at an arm, fade it, so a big picture has no straight vertical edge
    r=np.clip(np.arange(im.width)/(.14*im.width),0,1);r=np.minimum(r,r[::-1]);r=r*r*(3-2*r);M=Image.fromarray((np.asarray(M)*r[None]).astype('uint8'))
    im.putalpha(M);im.save(f'{out}/cut_{n}.png');print(n,im.size)

# check-env/bin/python edges.py <team folder> <out.png> [key ...]   every cut-out close up, on the team colour and on near-black. Look for missing shoulders, coloured rims and scraps
import sys,glob,json,os
from PIL import Image,ImageDraw
D,O=sys.argv[1:3];T=json.load(open(D+'/team.json'));P={v.get('img',k):v for k,v in T['p'].items()};o=[]
for f in sorted(glob.glob(D+'/cut_*.png')):
    k=os.path.basename(f)[4:-4];p=P.get(k)
    if (sys.argv[3:] and k not in sys.argv[3:]) or not p or 'cx' not in p: continue
    im=Image.open(f).convert('RGBA');h=(p.get('chin',p['top']+.4)-p['top'])*im.height;x,y=p['cx']*im.width,p['top']*im.height
    c=im.crop((int(x-h*.95),int(y-h*.18),int(x+h*.95),int(y+h*1.6)));s=Image.new('RGB',(1100,515))
    for i,b in enumerate((T['main'],'#070B14')):
        g=Image.new('RGBA',c.size,b);g.alpha_composite(c);s.paste(g.convert('RGB').resize((548,515),Image.LANCZOS),(i*552,0))
    ImageDraw.Draw(s).text((8,6),k,fill='white');o.append(s)
W=min(3,len(o));S=Image.new('RGB',(W*1106,(len(o)+W-1)//W*520))
for i,x in enumerate(o):S.paste(x,(i%W*1106,i//W*520))
S.save(O);print(len(o),'cut-outs',S.size)

# grid.py <team folder> <out.png> key ...     draws a 10 x 10 grid over each cut-out, so cx, top and chin can be read off by eye
# grid.py <team folder> set key=cx,top,chin ...  writes them to team.json. key=none goes back to the drawn figure
import sys,json
D=sys.argv[1]
if sys.argv[2]=='set':
    p=D+'/team.json';T=json.load(open(p))
    for a in sys.argv[3:]:
        k,v=a.split('=');e=T['p'][k]
        if v=='none':
            for q in('img','cx','top','chin'):e.pop(q,None)
        else: e['cx'],e['top'],e['chin']=map(float,v.split(','));e['img']=k
    j=lambda v:json.dumps(v,ensure_ascii=False,separators=(',',':'));P=',\n'.join(j(k)+':'+j(v) for k,v in T.pop('p').items());tail={k:T.pop(k) for k in('xi','os') if k in T}
    open(p,'w').write('{'+j(T)[1:-1]+',\n"p":{\n'+P+'\n}'+''.join(',\n'+j(k)+':'+j(v) for k,v in tail.items())+'}\n');json.load(open(p))
else:
    from PIL import Image,ImageDraw
    ks=sys.argv[3:];o=Image.new('RGB',(420*min(4,len(ks)),470*((len(ks)+3)//4)),'#4C86FF')
    for i,k in enumerate(ks):
        im=Image.open(f'{D}/cut_{k}.png');im.thumbnail((400,440));x,y=(i%4)*420,(i//4)*470;o.paste(im,(x,y),im);d=ImageDraw.Draw(o)
        for q in range(11):
            c='yellow' if q%5==0 else '#bbb';d.line((x,y+im.height*q/10,x+im.width,y+im.height*q/10),fill=c);d.line((x+im.width*q/10,y,x+im.width*q/10,y+im.height),fill=c)
        d.text((x+4,y+448),k,fill='white')
    o.save(sys.argv[2])

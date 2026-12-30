# python3 draft_timing.py <team folder>   script.json -> tl.json with made-up word times, so scenes can be drawn before the voice exists. pace.py overwrites it later
import sys,json
D=sys.argv[1];t=.13;o=[];n=0
for i,l in enumerate(json.load(open(D+'/script.json'))):
    ws=[];a=t;k=0
    for p,ph in enumerate(l['cap'].split('|')):
        for w in ph.split():
            c=int(w.split('~')[1]) if '~' in w else 1;d=c/3.3;ws.append(dict(p=p,w=w.split('~')[0],a=round(t,3),b=round(t+d-.02,3)));t+=d;k+=c
    if k!=len(l['dev'].split()): sys.exit(f"line {i}: {len(l['dev'].split())} spoken words but {k} caption words")
    n+=k;o.append(dict(a=round(a,3),b=round(t,3),words=ws));t+=.28+l.get('hold',0)
json.dump(dict(dur=round(o[-1]['a']+5.6,2),lines=o),open(D+'/tl.json','w'),ensure_ascii=False);print(n,'words, about',round(o[-1]['a']+5.6),'seconds')

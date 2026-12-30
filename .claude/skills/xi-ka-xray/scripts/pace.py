# <work>/voice-env/bin/python pace.py <work> <script.json> <team folder> <take_1.wav> [<take_2.wav> ...] [--pick 3=2,7=1] [--speed 1.2] [--min 2.9] [--aim 3.3]
# Even pace, made line by line: the viewer noticed one slow line far more than a slightly slow reel.
#  1. finds every line in every take, and scores how clearly it was said (CTC) and how fast
#  2. keeps ONE take for the whole reel, because mixing takes makes the tone jump. A line comes from another take only if it is too slow
#     to fix or much less clear (--pick line=take overrules it). Then it cuts silences inside a line to 0.22 s and between lines to 0.28 s
#  3. speeds up only the lines that need it, never past --speed, then runs align.py on the result, which adds the "hold" pauses and writes vo_raw.wav and tl.json
# A line still under --min is printed as SLOW: record that part again or shorten the line. Do not push --speed past 1.2, it stops being clear.
import sys,json,re,os,subprocess,tempfile,argparse,unicodedata,numpy as np,torch,soundfile as sf
from scipy.signal import resample_poly
from transformers import Wav2Vec2ForCTC
a=argparse.ArgumentParser();a.add_argument('work');a.add_argument('script');a.add_argument('team');a.add_argument('takes',nargs='+');a.add_argument('--pick',default='');a.add_argument('--speed',type=float,default=1.2);a.add_argument('--min',type=float,default=2.9);a.add_argument('--aim',type=float,default=3.3);a=a.parse_args()
J=json.load(open(a.script));HERE=os.path.dirname(os.path.abspath(__file__));T=tempfile.mkdtemp();sr=24000;json.dump([{k:v for k,v in l.items() if k!='hold'} for l in J],open(T+'/s.json','w'),ensure_ascii=False)
def align(wav,script,out):os.makedirs(out,exist_ok=True);return subprocess.run([sys.executable,HERE+'/align.py',a.work,wav,script,out],capture_output=True,text=True,check=True).stdout
V=json.load(open(a.work+'/ctc/vocab.json'));m=Wav2Vec2ForCTC.from_pretrained(a.work+'/ctc').eval()
def score(x,txt):
    t=unicodedata.normalize('NFC',re.sub(r'[।,.!?…]','',unicodedata.normalize('NFD',txt)).replace('ऋ','रि'));y=[V['|'] if c==' ' else V[c] for c in t if c==' ' or c in V];z=resample_poly(x,2,3).astype('float32');z=(z-z.mean())/(z.std()+1e-6)
    with torch.inference_mode():lp=m(torch.from_numpy(z)[None]).logits.log_softmax(-1).transpose(0,1)
    return -float(torch.nn.functional.ctc_loss(lp,torch.tensor([y]),torch.tensor([len(lp)]),torch.tensor([len(y)]),blank=0,reduction='sum'))/len(y)
F=240;rms=lambda x:np.array([np.sqrt((x[i:i+F]**2).mean()) for i in range(0,len(x)-F,F)])
def runs(q):
    o=[];s=None
    for i,v in enumerate(list(q)+[False]):
        if v and s is None:s=i
        if not v and s is not None:o.append((s,i));s=None
    return o
def tight(x,keep=.22):   # shorten each quiet stretch by taking out its middle, so word ends and starts stay natural
    q=runs(rms(x)<.012);o=[];p=0;n=int(keep*sr)
    for s,e in q:
        s*=F;e*=F
        if e-s>n:c=s+int(n*.6);d=e-(n-int(n*.6));o.append(x[p:c]);p=d
    o.append(x[p:]);r=o[0]
    for z in o[1:]:k=min(120,len(r),len(z));w=np.linspace(0,1,k);r=np.concatenate([r[:-k],r[-k:]*(1-w)+z[:k]*w,z[k:]])
    return r
def ends(x):
    v=np.where(rms(x)>=.012)[0];return x[max(0,v[0]-2)*F:min(len(x),(v[-1]+5)*F)]
N=[len(l['dev'].split()) for l in J];L=[]
for i,w in enumerate(a.takes):
    align(w,T+'/s.json',f'{T}/t{i}');tl=json.load(open(f'{T}/t{i}/tl.json'))['lines'];x,s0=sf.read(f'{T}/t{i}/vo_raw.wav');x=resample_poly(x,80,147);R=[]
    for n,l in enumerate(tl):
        # cut at the quietest point between two lines
        def edge(p,q):
            p=int(max(0,p-.05)*sr);q=int((q+.05)*sr);e=rms(x[p:q]);k=np.convolve(e,np.ones(5)/5,'same').argmin() if len(e)>5 else len(e)//2;return p+int(k)*F
        s=0 if n==0 else edge(tl[n-1]['b'],l['a']);e=int((l['b']+.35)*sr) if n==len(tl)-1 else edge(l['b'],tl[n+1]['a']);y=tight(ends(x[s:e]));R.append(dict(y=y,wps=N[n]/(len(y)/sr),cl=score(y,J[n]['dev'])))
    L.append(R)
pick={int(k):int(v)-1 for k,v in (p.split('=') for p in a.pick.split(',') if p)};out=[];rep=[]
need=a.min/a.speed;bad=lambda q,n:max(0,need-q['wps'])*3+max(0,-q['cl']-.5);base=min(range(len(L)),key=lambda i:sum(bad(q,n) for n,q in enumerate(L[i]))-.5*np.mean([q['cl'] for q in L[i]]));print('main take',base+1)
def choose(n,c):
    g=c[base]
    if g['wps']>=need and g['cl']>max(q['cl'] for q in c)-.2:return base
    return max(range(len(c)),key=lambda i:c[i]['cl']+min(0,c[i]['wps']-need)*3)
def f0(y):   # middle pitch of a line: a line more than about 15% away from its neighbours will sound like another recording
    o=[]
    for i in range(0,len(y)-1200,1200):
        z=y[i:i+1200]
        if np.sqrt((z**2).mean())<.04:continue
        z=z-z.mean();q=np.correlate(z,z,'full')[1199:];k=q[80:300].argmax()+80
        if q[k]>.5*q[0]:o.append(sr/k)
    return float(np.median(o)) if o else 0
for n in range(len(J)):
    c=[R[n] for R in L];b=pick.get(n,choose(n,c));y=c[b]['y'];y=y*.09/np.sqrt((y[abs(y)>.01]**2).mean());sp=min(a.speed,max(1,a.aim/c[b]['wps']))
    if sp>1.01:sf.write(T+'/a.wav',y,sr);subprocess.run(['ffmpeg','-y','-loglevel','error','-i',T+'/a.wav','-af',f'atempo={sp:.3f}','-ar',str(sr),T+'/b.wav'],check=True);y,_=sf.read(T+'/b.wav');y=tight(y)
    rep.append((n,b+1,sp,N[n]/(len(y)/sr),' '.join(f"{i+1}:{q['cl']:.2f}/{q['wps']:.2f}" for i,q in enumerate(c)),f0(y)));k=48;y[:k]*=np.linspace(0,1,k);y[-k*4:]*=np.linspace(1,0,k*4);out+=[y,np.zeros(int((.28-.07)*sr))]
sf.write(a.team+'/paced.wav',np.concatenate(out[:-1]),sr);txt=align(a.team+'/paced.wav',a.script,a.team);print(txt.splitlines()[0]);TL=json.load(open(a.team+'/tl.json'))
print('line take speed | words a second | pitch | clearness/pace of each take')
for (n,b,sp,_,c,hz),l in zip(rep,TL['lines']):w=N[n]/(l['b']-l['a']);print(f"{n:>3}  {b}   {sp:.2f} | {w:.2f}{'  SLOW' if w<a.min else ''} | {hz:.0f} Hz | {c}")
x,s0=sf.read(a.team+'/vo_raw.wav');f=int(s0*.01);e=np.array([np.sqrt((x[i:i+f]**2).mean()) for i in range(0,len(x)-f,f)]);end=TL['lines'][-1]['b'];q=[(s*.01,(t-s)*.01) for s,t in runs(e<.012) if s*.01<end-.1 and s>12]
print('dur',round(TL['dur'],2),'| longest silences',[(round(s,1),round(d,2)) for s,d in sorted(q,key=lambda z:-z[1])[:6]])

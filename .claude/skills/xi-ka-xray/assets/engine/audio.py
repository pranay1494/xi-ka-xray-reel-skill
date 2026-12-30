# <python with numpy scipy soundfile> audio.py <team folder>   vo_raw.wav + cues.json -> mix.wav (voice, original music, effects)
import numpy as np,soundfile as sf,json
from scipy.signal import butter,sosfilt,fftconvolve,resample
import os,sys; os.chdir(sys.argv[1]); sr=44100; vo,_s=sf.read('vo_raw.wav'); assert _s==sr; N=len(vo); r=np.random.default_rng(2)
fx=np.zeros((N,2)); mu=np.zeros((N,2)); T=lambda d:np.arange(int(d*sr))/sr
def bp(x,a,b,o=2): return sosfilt(butter(o,[a,b],'band',fs=sr,output='sos'),x)
def lp(x,a): return sosfilt(butter(2,a,'low',fs=sr,output='sos'),x)
def hp(x,a): return sosfilt(butter(2,a,'high',fs=sr,output='sos'),x)
def put(b,x,t,g=1,pan=0):
    i=int(t*sr)
    if i<0 or i>=N: return
    x=x[:N-i]; b[i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2)*1.41; b[i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)*1.41
nz=lambda d:r.standard_normal(int(d*sr))
def whoosh(d=.4,lo=300,hi=3500):
    n=nz(d);t=np.linspace(0,1,len(n));o=np.zeros_like(n);K=8
    for k in range(K):
        c=(k+.5)/K; f=lo*(hi/lo)**c; o+=bp(n,f*.7,min(f*1.4,18000))*np.exp(-((t-c)/.17)**2)
    return o/abs(o).max()*np.sin(np.pi*t)**.6
def thud(f=70,d=.45,n=.5):
    t=T(d);x=np.sin(2*np.pi*(f*t+f*1.6*(1-np.exp(-t*32))/32))*np.exp(-t*10); return x+n*lp(nz(d),2200)*np.exp(-t*55)*.8
def tick(f=1900): t=T(.03);return np.sin(2*np.pi*f*t)*np.exp(-t*190)
def crack(): t=T(.16);return bp(nz(.16),900,6000)*np.exp(-t*70)+.8*np.sin(2*np.pi*620*t)*np.exp(-t*50)
def riser(d): 
    t=np.linspace(0,1,int(d*sr)); return bp(nz(d),500,7000)*t**2.5*.5+np.sin(2*np.pi*np.cumsum(180+500*t**2)/sr)*t**2*.3
C=json.load(open('cues.json'));M=C['music']
def scan(d=.42):
    n=int(d*sr);t=np.linspace(0,1,n);f=260*(9**t);x=np.sin(2*np.pi*np.cumsum(f)/sr)*.35+np.sign(np.sin(2*np.pi*np.cumsum(f*1.007)/sr))*.08
    return (x*(.6+.4*np.sin(2*np.pi*34*t*d))+bp(nz(d),2500,9000)*.35)*np.sin(np.pi*t)**.7
def beep(f=1320,d=.07): t=T(d); return np.sin(2*np.pi*f*t)*np.exp(-t*28)
def bigcrack():
    n=int(.5*sr); o=np.zeros(n)
    for k,g in ((0,1),(.035,.7),(.06,.9),(.11,.5),(.17,.35)):
        c=crack(); i=int(k*sr); o[i:i+len(c)]+=c[:n-i]*g
    return o
def sub(d=1.0,f=46): t=T(d); return np.sin(2*np.pi*(f*t+42*(1-np.exp(-t*16))/16))*np.exp(-t*3.6)
k_=0
for kind,t,g in C['cues']:                      # effects come from scenes.js cue() calls, so they always match the picture
    if kind=='hit': put(fx,thud(44,1),t,.5*g); put(fx,sub(),t,.4*g)
    elif kind=='thud': put(fx,thud(62),t,.42*g)
    elif kind=='crack': put(fx,bigcrack(),t,.55*g)
    elif kind=='cut': put(fx,whoosh(.32),t-.06,.17,(k_%2-.5)*.4); put(fx,scan(.3),t,.06); k_+=1
    elif kind=='scan': put(fx,scan(.42),t+.12,.085*g,(r.random()-.5)*.6); put(fx,beep(),t+.54,.10*g); put(fx,beep(1760),t+.60,.08*g)
    elif kind=='sweep': put(fx,scan(1.5),t,.09*g)
    elif kind=='count': [put(fx,tick(1100+k*40),t+k*.042,.12*g) for k in range(20)]
    elif kind=='ticks': [put(fx,tick(800+k*70),t+k*.045,.13*g) for k in range(12)]
    elif kind=='ok': put(fx,beep(1568,.1),t,.13*g); put(fx,beep(2093,.12),t+.07,.12*g)
    elif kind=='no': put(fx,beep(300,.16),t,.2*g); put(fx,beep(240,.2),t+.13,.2*g)
    elif kind=='blip': put(fx,beep(1100),t,.10*g)
    elif kind=='riser': put(fx,riser(.6),t-.6,.15*g)
    else: raise SystemExit('unknown cue '+kind)
# ---- original music v2: 100 bpm dhol groove + 808 + brass stabs, sections follow the story
bt=.6; s8=bt/4; end=M['end']
def dhol_lo(): t=T(.42); return np.tanh(1.7*np.sin(2*np.pi*(62*t+75*(1-np.exp(-t*30))/30)))*np.exp(-t*8)+.25*bp(nz(.42),200,900)*np.exp(-t*60)
def dhol_hi(p=1): t=T(.16); return (np.sin(2*np.pi*330*p*t)+.6*np.sin(2*np.pi*505*p*t))*np.exp(-t*34)*.5+bp(nz(.16),1500,6500)*np.exp(-t*80)*.55
def clap(): t=T(.22); return bp(nz(.22),900,5500)*(np.exp(-t*22)+.7*np.exp(-((t-.012)/.004)**2)+.7*np.exp(-((t-.026)/.004)**2))
def shk(d=.05): return hp(nz(d),7000)*np.exp(-T(d)*62)
def b808(f,d): t=T(d); return np.tanh(2.0*np.sin(2*np.pi*(f*t+f*.6*(1-np.exp(-t*35))/35)))*np.exp(-t*2.0)*np.clip((d-t)*25,0,1)
def saw(f,t): return sum(np.sin(2*np.pi*f*k*t)/k for k in range(1,9))
def brass(fs,d=.34): t=T(d); x=sum(saw(f*q,t) for f in fs for q in (.997,1.004)); return lp(x,2600)*np.minimum(1,t*70)*np.exp(-t*6.5)*np.clip((d-t)*20,0,1)/len(fs)
def lead(f,d=.3): t=T(d); v=1+.006*np.sin(2*np.pi*6*t); return lp(np.sign(np.sin(2*np.pi*f*t*v))*.5+np.sin(2*np.pi*f*t*v),3200)*np.minimum(1,t*90)*np.exp(-t*7)
D0=73.42; n_=lambda s:D0*2**(s/12)
BAR=[(0,(12,15,19)),(0,(12,15,19)),(-4,(8,12,15)),(-2,(10,14,17))]
LO=[0,3,6,8,11,14]; HI=[2,4,5,7,10,12,13,15]; HOOK={0:12,3:15,4:17,6:19,8:17,10:15,11:12,14:10}
bk={k:f() for k,f in dict(lo=dhol_lo,clap=clap).items()}; hiA,hiB=dhol_hi(),dhol_hi(1.18)
inw=lambda t,k:any(a<=t<b for a,b in M.get(k,[])); q=0
while q*s8<end:
    t=q*s8; st=q%16; root,ch=BAR[(q//16)%4]
    sec='intro' if t<M['intro'] else 'dark' if inw(t,'dark') else 'half' if inw(t,'half') else 'full'
    if sec!='dark':
        if st in LO and (sec!='half' or st in(0,8)): put(mu,bk['lo'],t,.80)
        if st in HI and sec=='full': put(mu,hiA if st%4 else hiB,t,.30 if st in(4,12) else .17,.3 if st%2 else -.3)
        if st in (4,12) and sec!='half': put(mu,bk['clap'],t,.40)
        put(mu,shk(),t,.13 if st%2 else .22,.35 if st%4<2 else -.35)
        if sec=='full' and st in (0,6,11): put(mu,brass([n_(x) for x in ch]),t,.17 if st else .24)
        if sec=='full' and (q//16)%2 and st in HOOK: put(mu,lead(n_(HOOK[st]+12)),t,.085,.25)
    if st in (0,6,10): put(mu,b808(n_(root)*(.5 if root>0 else 1),bt*(1.4 if st==0 else .9)),t,.42 if sec!='dark' else .5)
    if sec=='dark' and st%4==0: put(mu,thud(50,.4,.2),t,.45)
    q+=1
# fills into each new section
for c in M['fills']:
    for k in range(6): put(mu,hiA if k%2 else hiB,c-.12-(6-k)*.075,.16+.05*k)
    put(mu,b808(D0,.9),c-.05,.5); put(fx,hp(nz(1.1),3500)*np.exp(-T(1.1)*4.5),c-.05,.10)
tt=np.arange(N)/sr; m=np.ones(N)
for x0,x1 in M['mute']+[(end,999)]: m*=1-np.clip((tt-x0)/.03,0,1)*np.clip((x1-tt)/.03,0,1)
mu*=m[:,None]
ir=r.standard_normal((int(.45*sr),2))*np.exp(-T(.45)*13)[:,None]; ir[:int(.006*sr)]=0
wet=lambda x,g:x+g*np.stack([fftconvolve(x[:,c],ir[:,c])[:N] for c in(0,1)],1)/18
# voice: warmth, presence, two-stage compression, a touch of room
v=hp(vo,80); v=v+.22*bp(v,120,260)+.30*bp(v,2400,5200)+.18*hp(v,7000)
e=np.sqrt(lp(v**2,14).clip(1e-9)); v=v*np.minimum(1,(.055/np.maximum(e,1e-4))**.55); v/=np.sqrt((v[abs(v)>.01]**2).mean())/.16
vs=wet(np.stack([v,v],1),.09)
env=np.convolve(np.abs(vo),np.ones(int(.09*sr))/int(.09*sr),'same'); env=np.clip(env/.05,0,1); k=int(.10*sr); env=np.convolve(env,np.ones(k)/k,'same')
R=lambda x:np.sqrt((x**2).mean()); mu=wet(mu,.15); mu/=R(mu)
# carve the 1.5-4 kHz speech band out of the music only while the voice speaks
cut=np.stack([bp(mu[:,c],1300,4200) for c in(0,1)],1); mu=mu-.55*cut*env[:,None]
mu*=.066*(1-.48*env)[:,None]; fx=wet(fx,.2)*.60*(1-.25*env)[:,None]
o=vs+mu+fx; o*=np.clip((N/sr-tt)/.35,0,1)[:,None]; o=np.tanh(o*1.1); o*=.93/abs(o).max(); on=env>.7
# finish at -14 LUFS with peaks held under -1.5 dB: measure, push into a limiter, measure again
import subprocess,re
sf.write('raw_mix.wav',o,sr); lufs=lambda f:float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-af','ebur128=framelog=quiet','-f','null','-'],capture_output=True,text=True).stderr)[-1]); g=-14-lufs('raw_mix.wav')
for _ in range(4):
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','raw_mix.wav','-af',f'volume={g:.2f}dB,alimiter=limit=0.80:attack=3:release=60:level=false','-ar','48000','mix.wav'],check=True); L=lufs('mix.wav')
    if abs(L+14)<.15: break
    g-=14+L
os.remove('raw_mix.wav'); print('loudness',L,'LUFS')
print('voice over music dB',round(20*np.log10(R(vs[on])/R(mu[on])),1),'music in gaps vs under voice dB',round(20*np.log10(R(mu[env<.1])/R(mu[on])),1),'voice/fx',round(20*np.log10(R(vs[on])/R(fx[on])),1))

# <work>/voice-env/bin/python align.py <work> <take.wav> <script.json> <team folder> [speed]
# speed: 1.0 to 1.2, same pitch. The approved CSK pace is about 2.9 words a second.
# Times every caption word against the whole recording (nothing is cut) and writes vo_raw.wav and tl.json for the renderer.
# script.json: [{"dev": spoken Devanagari, "cap": "caption|phrase breaks", "hold": extra seconds after the line}]. A caption word that is
# spoken as several words carries ~n, for example 152~3 for "एक सौ बावन".
import sys,json,re,subprocess,unicodedata,numpy as np,torch,soundfile as sf
from scipy.signal import resample_poly
from transformers import Wav2Vec2ForCTC
work,wav,script,team=sys.argv[1:5];J=json.load(open(script));C=work+'/ctc'
if len(sys.argv)>5: subprocess.run(['ffmpeg','-y','-loglevel','error','-i',wav,'-af','atempo='+sys.argv[5],'-ar','24000',team+'/fast.wav'],check=True);wav=team+'/fast.wav'
torch.set_num_threads(4); V=json.load(open(C+'/vocab.json')); m=Wav2Vec2ForCTC.from_pretrained(C).eval(); SEP=V['|']; sr=24000
def norm(w):
    w=unicodedata.normalize('NFD',w); w=re.sub(r'[।,.!?…]','',w).replace('ऋ','रि'); return [V[c] for c in unicodedata.normalize('NFC',w) if c in V]
a,s0=sf.read(wav); assert s0==sr; e=np.array([np.sqrt((a[k:k+240]**2).mean()) for k in range(0,len(a)-240,240)]); v=np.where(e>.008)[0]; a=a[max(0,v[0]-3)*240:min(len(a),(v[-1]+12)*240)].copy()
n=240; a[:n]*=np.linspace(0,1,n); a[-6*n:]*=np.linspace(1,0,6*n); a*=.09/np.sqrt((a[abs(a)>.01]**2).mean())
x=resample_poly(a,2,3).astype('float32'); x=(x-x.mean())/x.std()
with torch.inference_mode(): lp=m(torch.from_numpy(x)[None]).logits[0].log_softmax(-1).numpy()
tok=[];own=[];WL=[];k=0
for li,(hi,cap) in enumerate((l['dev'],l['cap']) for l in J):
    W=[w for w in hi.replace('-',' ').split() if re.search('[\u0900-\u097f]',w)]; cw=[(p,w.split('~')[0],int((w.split('~')+[1])[1])) for p,z in enumerate(cap.split('|')) for w in z.split()]; assert sum(q for *_,q in cw)==len(W),f'line {li}: {len(W)} spoken words, {sum(q for *_,q in cw)} caption words'; WL.append((k,cw))
    for w in W:
        if tok: tok.append(SEP);own.append(-1)
        for c in norm(w): tok.append(c);own.append(k)
        k+=1
S=[0];O=[-1]
for c,o in zip(tok,own): S+=[c,0];O+=[o,-1]
S=np.array(S);N=len(S);T=len(lp);skip=np.zeros(N,bool);skip[2:]=(S[2:]!=0)&(S[2:]!=S[:-2]);D=np.full(N,-1e9);D[0]=lp[0,S[0]];D[1]=lp[0,S[1]];B=np.zeros((T,N),np.int8)
for f in range(1,T):
    c=np.full((3,N),-1e9);c[0]=D;c[1,1:]=D[:-1];c[2,2:]=np.where(skip[2:],D[:-2],-1e9);B[f]=c.argmax(0);D=c.max(0)+lp[f,S]
j=N-1 if D[-1]>D[-2] else N-2;print('avg logp',round(D[j]/T,3),'| words a second',round(k/(len(a)/sr),2));st={}
for f in range(T-1,-1,-1):
    o=O[j]
    if o>=0: st.setdefault(o,[f,f]);st[o][0]=f
    j-=int(B[f,j])
fr=len(a)/sr/T;lead=.10;TL=[]
for k0,cw in WL:
    k=k0;ws=[]
    for p,w,q in cw: ws.append(dict(p=p,w=w,a=round(lead+max(0,st[k][0]*fr-.03),3),b=round(lead+(st[k+q-1][1]+1)*fr,3)));k+=q
    TL.append(dict(a=ws[0]['a'],b=ws[-1]['b'],words=ws))
for i,l in enumerate(TL): print(i,l['a'],l['b'],' '.join(f"{w['w']}@{w['a']}" for w in l['words']))
# start on the first word: a silent opening loses viewers
d=max(0,TL[0]['a']-.13);a=a[int(d*sr):];a[:n]*=np.linspace(0,1,n)
for l in TL:
    l['a']=round(l['a']-d,3);l['b']=round(l['b']-d,3)
    for w in l['words']:w['a']=round(w['a']-d,3);w['b']=round(w['b']-d,3)
# optional hold: a longer pause after a line so its last graphic can be read, filled with that pause's own room tone
for i,d in [(i,l['hold']) for i,l in enumerate(J) if l.get('hold') and i<len(J)-1]:
    p=(TL[i]['b']+TL[i+1]['a'])/2-lead;c=int(p*sr);r=a[c-int(.05*sr):c+int(.05*sr)];r=np.concatenate([r,r[::-1]]);a=np.concatenate([a[:c],np.resize(r,int(d*sr)),a[c:]])
    for l in TL[i+1:]:
        l['a']=round(l['a']+d,3);l['b']=round(l['b']+d,3)
        for w in l['words']:w['a']=round(w['a']+d,3);w['b']=round(w['b']+d,3)
y=np.concatenate([np.zeros(int(lead*sr)),a,np.zeros(int(1.9*sr))]);sf.write(team+'/vo_raw.wav',resample_poly(y,147,80),44100);json.dump(dict(dur=len(y)/sr,lines=TL),open(team+'/tl.json','w'),ensure_ascii=False);print('dur',len(y)/sr)

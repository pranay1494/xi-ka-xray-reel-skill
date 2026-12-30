import sys,json,re,numpy as np,soundfile as sf,sherpa_onnx as so
import os
m=os.environ['ASR_DIR']+'/turbo-'
r=so.OfflineRecognizer.from_whisper(encoder=m+'encoder.int8.onnx',decoder=m+'decoder.int8.onnx',tokens=m+'tokens.txt',language='hi',task='transcribe',num_threads=1)
def asr(x,sr):
    s=r.create_stream();s.set_option('max_tokens_per_second','40');s.accept_waveform(sr,x.astype('float32'));r.decode_stream(s);return s.result.text
def norm(t):
    t=re.sub(r'[।,.?!\s"\'\-]','',t)
    for a,b in [('ज़','ज'),('फ़','फ'),('ड़','ड'),('ँ','ं'),('\u093c','')]:t=t.replace(a,b)
    return t
def cer(a,b):
    a,b=norm(a),norm(b);p=list(range(len(b)+1))
    for i,c in enumerate(a,1):
        q=[i]
        for j,e in enumerate(b,1):q.append(min(p[j]+1,q[-1]+1,p[j-1]+(c!=e)))
        p=q
    return p[-1]/len(a)
def f0sd(x,sr):
    n=int(.04*sr);o=[]
    for i in range(0,len(x)-n,int(.02*sr)):
        w=x[i:i+n]-x[i:i+n].mean()
        if abs(w).max()<.05:continue
        c=np.correlate(w,w,'full')[n-1:];lo,hi=int(sr/350),int(sr/70);k=lo+c[lo:hi].argmax()
        if c[k]>.5*c[0]:o.append(12*np.log2(sr/k/100))
    return (100*2**(np.median(o)/12),np.std(o)) if o else (0,0)
if __name__=='__main__':
    T=json.load(open('stv/t.json'));lo,hi=int(sys.argv[1]),int(sys.argv[2])
    for sid in range(lo,hi):
        C=[];F=[];H=[]
        for i,t in enumerate(T):
            x,sr=sf.read(f'stv/{sid}_{i}.wav');x=x/abs(x).max();h=asr(x,sr);H.append(h);C.append(cer(t,h));F.append(f0sd(x,sr))
        print(f'voice {sid} CER {np.mean(C):.2f} pitch {np.mean([a for a,_ in F]):.0f}Hz var {np.mean([b for _,b in F]):.1f}st |',' | '.join(H),flush=True)

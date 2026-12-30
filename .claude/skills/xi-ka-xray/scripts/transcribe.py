# ASR_DIR=... check-env/bin/python transcribe.py <audio.wav, 16k+ mono> <script.json>   what a listener would hear vs the script
import os,sys,json;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from score import *
x,sr=sf.read(sys.argv[1]);h=int(.01*sr);e=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]);p=0;o=[]
while p<len(e):
    q=min(p+1400,len(e))
    if q<len(e):w=np.convolve(e,np.ones(20)/20,'same')[q-500:q];q=q-500+int(w.argmin())
    o.append(asr(x[p*h:q*h],sr));p=q
t=' '.join(l['dev'] for l in json.load(open(sys.argv[2])));print('script:',t,'\nheard: ',' '.join(o),f'\ncharacter error {100*cer(t," ".join(o)):.1f}%')

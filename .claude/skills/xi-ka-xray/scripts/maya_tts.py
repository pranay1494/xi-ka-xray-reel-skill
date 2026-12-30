# voice-env/bin/python maya_tts.py <work_dir> <script.json> <out.wav> [--voice Anirban] [--takes 1,2] [--split 7]
# Speaks the script with Maya 2 (Apache-2.0) on CPU. Writes <out>_1.wav, <out>_2.wav: one file per take.
# Past about 45 seconds the model starts to slur, always in the last lines. So a longer script is recorded in two halves:
# --split 7 starts the second half at line 7. Choose a line where the scene and subject change, so the join sits under the cut.
import sys,json,os,time,argparse,numpy as np,torch,soundfile as sf
a=argparse.ArgumentParser();a.add_argument('work');a.add_argument('script');a.add_argument('out');a.add_argument('--voice',default='Anirban');a.add_argument('--takes',default='1');a.add_argument('--split',type=int,default=0);a=a.parse_args()
S=os.path.abspath(a.work)+'/';sys.path[:0]=[S+'maya_src',S+'maya_src/scripts',os.path.dirname(os.path.abspath(__file__))]
torch.set_num_threads(os.cpu_count() or 4);torch.set_grad_enabled(False)
from scripts import s2_serve_controls as C
from tts.model.load_s3 import load_model_for_eval
from tts.data.packing_v2 import PackerV2
from maya3.prompt import NamedSpeakerBuilder,Voice
from transformers import MimiModel
import fastdepth
t0=time.time();dt=torch.bfloat16
m,_=load_model_for_eval(S+'maya',device='cpu',dtype=dt,cfg={'model':{'backbone':S+'maya/backbone','attn':'sdpa'},'data':{'max_tokens':8192}},config=S+'maya_src/configs/s3_fresh_v1.yaml',amortize_frac=1.0,require_anchor=True,verbose=False)
m.depth.float();pk=PackerV2(m.backbone.tokenizer,m.backbone.token_ids,max_tokens=8192);prior=C.load_prior(S+'maya_src/configs/text_frames_prior.json')
mimi=MimiModel.from_pretrained(S+'mimi').eval();print('loaded in',round(time.time()-t0),'s',flush=True)
J=[l['dev'] for l in json.load(open(a.script))];PARTS=[' '.join(x) for x in ([J[:a.split],J[a.split:]] if a.split else [J])]
mem=m.depth.spk_memory(torch.zeros(1,1,192),'ecapa',null_mask=torch.tensor([True]));rm=torch.ones(1,1,dtype=torch.bool)
class Sess(C.ServeSession):  # released engine settings: temp .9, top-k 64, presence penalty .8 over 12 frames
    def _cb0_probs(s,h):
        l=s.m.backbone.cb0_logits(h).float()[0]
        for c in set(s.hist[-12:]):l[c]-=.8
        l=l/.9;l[l<l.topk(64).values[-1]]=-float('inf');return l.softmax(-1)
    def _step(s,e):return super()._step(e)
v=Voice(a.voice,'named',builder=NamedSpeakerBuilder(),meta={'name':a.voice});v.spk_refs=np.zeros((1,192),np.float32)
def step(depth,h,cb0,*r,**k):s.hist.append(int(cb0));return fastdepth.gen(depth,h,cb0,*r,**k)
C.depth_generate=step;os.makedirs(os.path.dirname(os.path.abspath(a.out)),exist_ok=True)
def trim(w):  # drop silence at both ends and level the halves to each other
    e=np.array([np.sqrt((w[i:i+240]**2).mean()) for i in range(0,len(w)-240,240)]);g=np.where(e>.008)[0];w=w[max(0,g[0]-3)*240:(g[-1]+10)*240].copy();n=480;w[:n]*=np.linspace(0,1,n);w[-n:]*=np.linspace(1,0,n);return w*.09/np.sqrt((w[abs(w)>.01]**2).mean())
for take in map(int,a.takes.split(',')):
    out=[]
    for n,txt in enumerate(PARTS):
        torch.manual_seed(1000*take+n);t=time.time();emb,_=C.prompt_from_example(v.builder.example(pk,v,txt,'hi'),m,'cpu',dt,32)
        ef,er=C.expected_frames(prior,'hi',len(txt));s=Sess(m,mem,rm,q_serve=32,temp=.7,top_k=64,device='cpu');s.hist=[]
        codes,why,_=s.speak(emb,int(1.35*(ef+er+10)),stop='controlled',min_frames=max(4,int(.5*ef)))  # 1.35: the default cap cut off the ending
        w=trim(mimi.decode(codes[None].long())[0][0,0].float().numpy());out+=[w,np.zeros(int(.30*24000),np.float32)]
        print('take',take,'part',n+1,'| stop:',why,'|',round(len(w)/24000,1),'s of audio in',round(time.time()-t),'s',flush=True)
    sf.write(os.path.splitext(a.out)[0]+f'_{take}.wav',np.concatenate(out[:-1]),24000)

import torch,torch.nn.functional as F
from tts.model.depth_v2 import GROUP_OF_LEVEL,D,H,LAYERS
# same maths as DepthV2.generate, but levels sharing a trunk reuse their attention keys/values instead of recomputing the prefix
def gen(depth,h,cb0,mem,q,temp,top_k,cfg,rm,greedy_from=None,deep_temp=None,deep_from=9):
    assert cfg==0 and h.shape[0]==1
    if not hasattr(depth,'_ck') or depth._ck[0] is not mem:
        S=mem.shape[1];depth._ck=(mem,[tuple(t.view(1,S,H,D//H).transpose(1,2) for t in c.kv(mem).chunk(2,-1)) for c in depth.cross])
    E=depth.in_proj(h)[:,None]+depth.level_emb.weight[:1];outs=[cb0];g0=None
    for L in range(1,q):
        k=L-1;E=torch.cat([E,(depth.code_up(depth.code_lo(outs[-1]+k*depth.n_codes))+depth.level_emb.weight[k+1])[:,None]],1)
        g=GROUP_OF_LEVEL[L]
        if g!=g0:kv=[None]*LAYERS;x=E;g0=g
        else:x=E[:,-1:]
        T=x.shape[1]
        for i in range(LAYERS):
            b=depth.groups[g][i];a=[t.view(1,T,H,D//H).transpose(1,2) for t in b.qkv(b.n1(x)).chunk(3,-1)]
            K,V=(a[1],a[2]) if kv[i] is None else (torch.cat([kv[i][0],a[1]],2),torch.cat([kv[i][1],a[2]],2));kv[i]=(K,V)
            y=F.scaled_dot_product_attention(a[0],K,V,is_causal=T>1);x=x+b.o(y.transpose(1,2).reshape(1,T,D));x=x+b.f2(F.gelu(b.f1(b.n2(x))))
            c=depth.cross[i];ck,cv=depth._ck[1][i];qq=c.q(c.n(x)).view(1,T,H,D//H).transpose(1,2)
            x=x+c.o(F.scaled_dot_product_attention(qq,ck,cv).transpose(1,2).reshape(1,T,D))
        l=depth.heads[L-1](depth.norm(x[:,-1])).float()
        if greedy_from is not None and L>=greedy_from:outs.append(l.argmax(-1));continue
        l=l/temp
        if top_k:l=l.masked_fill(l<l.topk(top_k,-1).values[:,-1:],-float('inf'))
        outs.append(torch.multinomial(l.softmax(-1),1).squeeze(-1))
    return torch.stack(outs,-1)

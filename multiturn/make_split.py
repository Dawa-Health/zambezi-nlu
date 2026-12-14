import json, collections as C, numpy as np, warnings, random
warnings.filterwarnings('ignore')
from sklearn.model_selection import StratifiedGroupKFold

SRC='/mnt/user-data/uploads/dawamom_multiturn_threads.jsonl'
rows=[json.loads(l) for l in open(SRC)]
M=[r['meta'] for r in rows]

# groups: rows sharing any seed id stay together (avoids near-duplicate openers across splits)
par={}
def f(x):
    while par.setdefault(x,x)!=x:
        par[x]=par[par[x]]; x=par[x]
    return x
for i,m in enumerate(M):
    keys=[('row',i)]+[('seed',s) for s in m['seed_ids']]
    for a in keys[1:]: par[f(a)]=f(keys[0])
_ids={}
groups=np.array([_ids.setdefault(f(('row',i)),len(_ids)) for i in range(len(M))])

def origin(m):  # echo / seed / scenario condition
    return m['opener_source'] if m['opener_source']!='seed_paraphrase' or m['seed_ids'] else 'seed_paraphrase_noseed'
strata=np.array([f"{origin(m)}|{m['language']}|{m['triage']}" for m in M])

DIMS=['opener_source','language','triage','length_band','topic','stage','country','authoring','clinician_reviewed']
def dims(m): return {d:str(m[d]) for d in DIMS} | {'has_seed':str(bool(m['seed_ids'])),'has_echo':str(m['echo'] is not None),'has_red_flags':str(bool(m['red_flags'])),'has_remedies':str(bool(m['remedies'])),'protocol_checked':str(bool(m.get('protocol_check')))}
D=[dims(m) for m in M]

def assign(seed):
    sgk=StratifiedGroupKFold(n_splits=10,shuffle=True,random_state=seed)
    folds=[te for _,te in sgk.split(np.zeros(len(rows)),strata,groups)]
    s=np.array(['train']*len(rows),dtype=object); s[folds[0]]='test'; s[folds[1]]='val'
    return s

def score(s):
    tot=0
    for d in D[0]:
        for v in set(x[d] for x in D):
            idx=np.array([x[d]==v for x in D]); n=idx.sum()
            for name,t in (('val',.1),('test',.1)):
                tot+=abs((s[idx]==name).sum()-t*n)/max(n,1)**.5  # sqrt-scaled so rare cells count fairly
    return tot

best=min(((score(s),sd,s) for sd in range(200) for s in [assign(sd)]),key=lambda x:x[0])
sc,seed,split=best
print('initial seed',seed,'score',round(sc,1))

# --- local search: move/swap whole groups between splits to tighten balance on every dimension ---
gid=[int(g) for g in groups]
members=C.defaultdict(list)
for i,g in enumerate(gid): members[g].append(i)
glist=list(members)
cells=[(d,v) for d in D[0] for v in set(x[d] for x in D)]
cellidx=[np.array([x[d]==v for x in D]) for d,v in cells]
cellw=[1/max(ix.sum(),1)**.5 for ix in cellidx]
N=len(rows); T={'val':N*.1,'test':N*.1}
def full(s):
    tot=0
    for ix,w in zip(cellidx,cellw):
        n=ix.sum()
        tot+=w*(abs((s[ix]=='val').sum()-.1*n)+abs((s[ix]=='test').sum()-.1*n))
    tot+=3*(abs((s=='val').sum()-T['val'])+abs((s=='test').sum()-T['test']))
    return tot
split=split.copy(); cur=full(split); rnd=random.Random(0)
for it in range(6000):
    g1,g2=rnd.sample(glist,2)
    a,b=split[members[g1][0]],split[members[g2][0]]
    if a==b: continue
    new=split.copy(); new[members[g1]]=b; new[members[g2]]=a
    sc2=full(new)
    if sc2<cur: split,cur=new,sc2
print('refined score',round(cur,1))

out={k:[] for k in ('train','val','test')}
for r,s in zip(rows,split): out[s].append(r)
for k,v in out.items():
    with open(f'dawamom_{k}.jsonl','w') as fh:
        for r in v: fh.write(json.dumps(r,ensure_ascii=False)+'\n')
json.dump({r['id']:s for r,s in zip(rows,split)},open('split_manifest.json','w'),indent=0)

# leakage + balance report
for k in out: print(k,len(out[k]),f"{len(out[k])/len(rows):.1%}")
sg={k:set(s for r in v for s in r['meta']['seed_ids']) for k,v in out.items()}
print('seed overlap train/val, train/test, val/test:',len(sg['train']&sg['val']),len(sg['train']&sg['test']),len(sg['val']&sg['test']))
ids=[set(r['id'] for r in v) for v in out.values()]; assert not(ids[0]&ids[1] or ids[0]&ids[2] or ids[1]&ids[2])
assert sum(map(len,out.values()))==len(rows)
rep=[]
for d in D[0]:
    print(f'\n{d}')
    for v,n in C.Counter(x[d] for x in D).most_common(14):
        c=[sum(1 for x,s in zip(D,split) if x[d]==v and s==k) for k in ('train','val','test')]
        print(f'  {v[:28]:28} n={n:4}  train {c[0]/n:5.1%}  val {c[1]/n:5.1%}  test {c[2]/n:5.1%}')

"""apply patches to src txt: python3 -I apply.py SRC PATCH... ; sentence ids are positional"""
import sys,json,re
src=sys.argv[1]; P={}
for f in sys.argv[2:]:
    for p in json.load(open(f)): P[p['id']]=p
pid=next(iter(P)).rsplit('-',1)[0]
L=open(src).read().split('\n'); blocks=[];cur=[]
# split keeping separators
out=[]; n=0; i=0; used=set()
def flush(b):
    global n
    if not any(x.startswith('T: ') for x in b): return b
    n+=1; k=f'{pid}-{n:03d}'; p=P.get(k)
    if not p: return b
    used.add(k)
    tail=[]
    while b and not b[-1].strip(): tail.insert(0,b.pop())
    for nn in p.get('N',[]):
        line='N: '+'|'.join(nn[x] for x in('term','zhuyin','gloss','gloss_en'))
        ix=[j for j,x in enumerate(b) if x.startswith('N: '+nn['term']+'|')]
        if ix: b[ix[0]]=line
        else:
            ns=[j for j,x in enumerate(b) if x.startswith('N: ')] or [j for j,x in enumerate(b) if x.startswith('E: ')]
            b.insert(ns[-1]+1,line)
    for a in('D','DE','C','CE'):
        if a in p:
            ix=[j for j,x in enumerate(b) if x.startswith(a+': ')]
            if p[a]=='' :
                for j in ix[::-1]: del b[j]
            elif ix: b[ix[0]]=a+': '+p[a]
            else:
                order=['T','Z','B','E','N','D','DE','C','CE']; r=order.index(a)
                j=max(j for j,x in enumerate(b) if x.split(': ')[0] in order[:r]); b.insert(j+1,a+': '+p[a])
    return b+tail
buf=[]
for l in L:
    if l.strip()=='---' or l.startswith('@p'):
        out+=flush(buf); buf=[]; out.append(l)
    else: buf.append(l)
out+=flush(buf)
assert used==set(P),set(P)-used
open(src,'w').write('\n'.join(out)); print(src,n,len(used))

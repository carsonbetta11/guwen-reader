import json
V={'𧙔':'恢','䂂':'懼','𨁑':'稅','椊':'脆','𣒞':'枯','勶':'徹','訽':'詬'}
W=[l.rstrip('\n').split('\t') for l in open('/root/w/wl.txt') if 'NO ENTRY' not in l]
p='/root/w/tmpsite/src/dict/dict-en.json'; d=json.load(open(p))
E={l.split('\t')[0]:l.rstrip('\n').split('\t')[1].split('|') for l in open('/root/w/en.txt')}
o=[];cnt={}
for c,z,t,zh in W:
    if c in V: continue
    i=cnt.get(c,0); cnt[c]=i+1
    L=d.setdefault(c,{}).setdefault(z,[]); assert not any(x[0]==zh for x in L)
    L.append([zh,E[c][i]]); o.append((c,z,t,zh,E[c][i]))
assert all(cnt[c]==len(E[c]) for c in cnt) and set(cnt)==set(E),(cnt,)
for c,b in V.items(): d[c]=json.loads(json.dumps(d[b])); 
O=json.load(open('/home/user/zhuangzi-reader/src/dict/dict-en.json'))
for c in ['慈','儉','捨','配','威','狎','虆','宵','褱','尚']:
    for z,L in O[c].items():
        if c in('宵','褱','尚'): L=[x for x in L if '(=' in x[1]]
        for zh,e in L: o.append((c,z,'EARLIER',zh,e))
open('/root/w/newcards.txt','w').write('\n'.join(f'{i}\t'+'\t'.join(x) for i,x in enumerate(o,1))+'\n')
open(p,'w').write(json.dumps(d,ensure_ascii=False,indent=1)); print(len(o),sum(x[2]!='EARLIER' for x in o))

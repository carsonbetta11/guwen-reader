import json
P='/home/user/zz/src/dict/dict-en.json'; en=json.load(open(P)); n=0
for k in '12':
    g=json.load(open(f'cards{k}.json'))
    for l in open(f'cards{k}.txt').read().split('\n'):
        i,c,z,p,zh=l.split('\t'); r=en.setdefault(c,{}).setdefault(z,[])
        if zh not in [x[0] for x in r]: r.append([zh,g[i]]); n+=1
json.dump(en,open(P,'w'),ensure_ascii=False,separators=(',',':')); print('added',n)

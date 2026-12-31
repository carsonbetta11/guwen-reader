import json,re,glob,random,os
R='/home/user/guwen-reader/';B='/home/user/blind/'
S=[]
for f in sorted(glob.glob(R+'chapters/laozi-*.json')):
  for s in json.load(open(f))['sentences']: S.append(s['id'])
ids=[S[i] for i in sorted(random.Random(20261231).sample(range(len(S)),30))]
def ch(i): return int(re.match(r'laozi(\d+)',i)[1])
CN='零一二三四五六七八九'
def cn(n): return CN[n//10]+'十'+(CN[n%10] if n%10 else '')
def grp(n):
  for a,b,l in [(38,38,'38'),(39,44,'39-44'),(45,50,'45-50'),(51,56,'51-56'),(57,62,'57-62'),(63,66,'63-66_80_81'),(80,81,'63-66_80_81'),(67,72,'67-72'),(73,79,'73-79')]:
    if a<=n<=b: return l
order={'39-44':[39,40,41,42,43,44],'63-66_80_81':[63,64,65,66,80,81]}
def rd(n): return open(R+'sources/laozi/'+n,encoding='utf-8').read()
def secs(t): 
  p=re.split(r'(?m)^(==[^=\n]+==)$',t); return [(p[i],p[i+1]) for i in range(1,len(p),2)]
def mem(g):
  if g in order: return order[g]
  a,_,b=g.partition('-'); return list(range(int(a),int(b or a)+1))
YZ={39:'得一',41:'上士聞道',42:'道生一',45:'大成若缺',49:'聖人無常心',50:'出生入死',52:'天下有始',55:'含德之厚',61:'大國',62:'萬物之奧',63:'為無為',64:'其安易持',65:'善為道者',70:'言甚易知',74:'民不畏死',77:'天之道',80:'小國寡民',38:'上德不德'}
half={'A':ids[:15],'B':ids[15:]}
for h,L in half.items():
  o=B+h; os.makedirs(o,exist_ok=True)
  open(o+'/sentences.txt','w').write('\n'.join(f"{i}" for i in L))
  for n in sorted({ch(i) for i in L}):
    g=grp(n); out=[]
    j=json.load(open(R+f'chapters/laozi-{n}.json'))
    out.append(f'##### 老子 {n}: settled text (silk copy B; 〔〕 = lost, supplied from another copy). Sentence ids on the left; >>> marks a sentence to work on')
    for s in j['sentences']: out.append(('>>> ' if s['id'] in L else '    ')+s['id']+'  '+s['text'])
    w=[v for k,v in secs(rd(f'王弼{g}.txt')) if k=='=='+cn(n)+'章==']; assert len(w)==1,(n,'wb')
    out+=['##### 王弼本 and 王弼注',w[0]]
    v=secs(rd(f'河上公{g}.txt')); assert len(v)==len(mem(g)),(n,g,len(v)); out+=['##### 河上公本 and 河上公章句',v[mem(g).index(n)][1]]
    y=[v for k,v in secs(rd(f'嚴遵指歸{g}.txt')) if n in YZ and k in ('=='+YZ[n]+'篇==',)]
    if n==59: y=[v for k,v in secs(rd(f'嚴遵指歸{g}.txt')) if '方而不割' in k]
    if n==79: y=[v for k,v in secs(rd(f'嚴遵指歸{g}.txt')) if '柔弱於水' in k]
    if len(y)!=1: print(n,'嚴遵 sections',len(y),[k for k,_ in secs(rd(f'嚴遵指歸{g}.txt'))])
    out+=['##### 嚴遵《老子指歸》',y[0] if y else '(no section found for this chapter)']
    open(o+f'/{n}.txt','w').write('\n'.join(out))
for f in os.listdir(R+'sources/laozi'):
  if f[:2] in('傅奕','帛書','旁證','韓非'): open(B+'src/'+f,'w').write(rd(f))
json.dump(half,open('/home/user/ours/ids.json','w'))
print(ids)

for g in ['51-56','57-62','63-66_80_81','67-72','73-79']:
  t=rd(f'王弼{g}.txt'); open(B+'src/釋文'+g+'.txt','w').write(t[t.index('== 陸德明'):])

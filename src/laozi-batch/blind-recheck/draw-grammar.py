import json,re,glob,os
# Made the files for the grammar recheck; paths are those of that session.
R='/home/user/guwen-reader/';B='/home/user/blind/';O='/home/user/ours/'
D=set()
for part in "38-003, 004; 39-005, 006; 41-010; 42-001, 003, 006; 45-005; 49-003; 50-002, 004, 005; 52-003, 006; 55-002; 59-002; 61-005; 62-002, 005; 63-001, 003; 64-009; 65-001; 70-001; 74-003; 77-001; 79-003, 004; 80-004".split('; '):
  c,r=part.split('-'); D|={f'laozi{c}-{x}' for x in r.split(', ')}
assert len(D)==30
ch={}
for n in range(38,82): ch[n]=json.load(open(R+f'chapters/laozi-{n}.json'))['sentences']
S=[(n,s['id']) for n in ch for s in ch[n] if s['id'] not in D]; assert len(S)==183,len(S)
# whole chapters, 5 groups
g={k:[] for k in 'ABCDE'};bounds={'A':(38,44),'B':(45,53),'C':(54,62),'D':(63,70),'E':(71,81)}
YZ={39:'得一',41:'上士聞道',42:'道生一',43:'至柔',44:'名身孰親',45:'大成若缺',46:'天下有道',47:'不出戶',48:'為學日益',49:'聖人無常心',50:'出生入死',51:'道生',52:'天下有始',53:'行於大道',54:'善建',55:'含德之厚',56:'知者不言',57:'以正治國',58:'方而不割',59:'方而不割',60:'治大國',61:'大國',62:'萬物之奧',63:'為無為',64:'其安易持',65:'善為道者',66:'江海',67:'天下謂我',68:'用兵',69:'用兵',70:'言甚易知',71:'知不知',72:'民不畏威',73:'勇敢',74:'民不畏死',75:'人之飢',76:'生也柔弱',77:'天之道',78:'柔弱於水',79:'柔弱於水',80:'小國寡民',81:'信言不美',38:'上德不德',40:'上士聞道'}
CN='零一二三四五六七八九'
def cn(n): return (CN[n//10]+'十'+(CN[n%10] if n%10 else ''))
def secs(t): p=re.split(r'(?m)^(==[^=\n]+==)$',t); return {p[i]:p[i+1] for i in range(1,len(p),2)}
def allsecs(pre):
  r={}
  for f in sorted(glob.glob(R+f'sources/laozi/{pre}*.txt')): r.update(secs(open(f).read()))
  return r
wb=allsecs('王弼');yz=allsecs('嚴遵指歸')
hs=[]
gl=[('38',[38]),('39-44',range(39,45)),('45-50',range(45,51)),('51-56',range(51,57)),('57-62',range(57,63)),('63-66_80_81',[63,64,65,66,80,81]),('67-72',range(67,73)),('73-79',range(73,80))]
hs={}
for l,m in gl:
  t=open(R+f'sources/laozi/河上公{l}.txt').read(); v=list(secs(t).items()); assert len(v)==len(m),(l,len(v),len(m))
  for n,(k,x) in zip(m,v): hs[n]=(k,x)
for G,(a,b) in bounds.items():
  os.makedirs(B+G,exist_ok=True); ids=[i for n,i in S if a<=n<=b]; print(G,len(ids))
  open(B+G+'/sentences.txt','w').write('\n'.join(ids))
  for n in range(a,b+1):
    out=[f'##### 老子 {n}: settled text (silk copy B; 〔〕 = lost, supplied from another copy). >>> marks the sentences to work on']
    out+=[('    ' if s['id'] in D else '>>> ')+s['id']+'  '+s['text'] for s in ch[n]]
    out+=['##### 王弼本 and 王弼注',wb['=='+cn(n)+'章=='],'##### 河上公本 and 河上公章句 '+hs[n][0],hs[n][1],'##### 嚴遵《老子指歸》 (may cover neighbouring chapters)',yz['=='+YZ[n]+'篇==']]
    open(B+G+f'/{n}.txt','w').write('\n'.join(out))
  T=[]
  for n in range(a,b+1):
    t=open(R+f'src/laozi-{n}.txt').read().split('---\n',1)[1]
    # one block per T: line
    k=0;cur=[f'##### 老子 {n}'];blk=[x for x in re.split(r'(?m)^(?=T:)',t) if x.startswith('T:')]
    assert len(blk)==len(ch[n]),(n,len(blk),len(ch[n]))
    for s,x in zip(ch[n],blk):
      x='\n'.join(l for l in x.split('\n') if not re.match(r'(Z|K|KE):|---|@p',l)).strip()
      cur.append(f"## {s['id']}"+('  (already checked, context only)' if s['id'] in D else '')+'\n'+x)
    T+=cur
  open(O+G+'-ours.txt','w').write('\n\n'.join(T))
for f in os.listdir(R+'sources/laozi'):
  if f[:2] in('傅奕','帛書','旁證','韓非'): open(B+'src/'+f,'w').write(open(R+'sources/laozi/'+f).read())

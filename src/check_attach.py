"""Which words of the 老子 does each source attach a quotation to? (guide §11, "What a quotation is attached to")
python3 -I check_attach.py 38 39 ...   Run it from anywhere. For each sentence it prints the notes that hold quotations of four or
more characters, each followed by ⟦where it stands in sources/laozi⟧:
  王:… 河:…     the line of the text this comment follows (shown when it is only part of our sentence)
  王<…> 河<…>   the same, but that line does not look like our sentence: check it
  韓…＿→… 旁…＿→…   韓非子 and other books: the words before the quotation, then the 老子 line they lead up to (故曰 …)
  嚴…           嚴遵's essay: the words around the quotation
  ✗            not in the sources (our own phrasing, a dictionary, a paper)
It only lays the evidence side by side. Read it: a right source under the wrong words of a sentence is not flagged."""
import re,glob,sys,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'

V=dict(zip('无亓胃弗毋恆國冬朕爲歸衆静説豪𦔻𥸕邦','無其謂不無常邦終勝為归眾靜說毫聖累國'))
V.update({'虚':'虛','緜':'綿','吴':'吳','却':'卻','于':'於','隂':'陰','无':'無','敎':'教','旣':'既','卽':'即','眞':'真','歳':'歲','强':'強','彊':'強','殺':'殺','衞':'衛','內':'内','内':'内','兑':'兌','脩':'修','群':'羣','淸':'清','产':'產','産':'產','顔':'顏','爭':'爭','争':'爭','静':'靜','戸':'戶','郷':'鄉','温':'溫','絶':'絕','别':'別','决':'決','凈':'淨','竝':'並','并':'並','悪':'惡'});V['歸']='歸';V['邦']='國';V['國']='國'
def H(t): return ''.join(V.get(c,c) for c in re.findall(r'[\u3400-\u9fff\U00020000-\U0003ffff]',t))
def rd(f): return open(f,encoding='utf-8').read()
S=[] # (author, unit label, lemma, text)
for f in sorted(glob.glob(R+'sources/laozi/*.txt')):
  n=f.split('/')[-1][:-4]; t=rd(f)
  if n[:2]=='王弼' or n[:3]=='河上公':
    a='王' if n[0]=='王' else '河'; ch='';lem=''
    for l in t.split('\n'):
      l=l.strip()
      if l.startswith('=='): ch=l.strip('=');lem=''
      elif re.match(r'[:：]*〔注',l): S.append((a,ch,lem,H(l))); last=1
      elif l:
        if S and S[-1][0]==a and locals().get('last'): lem=''
        if l.startswith((':','〔')): S[-1]=(*S[-1][:3],S[-1][3]+H(l))
        else: lem+=l; last=0
  elif n.startswith('嚴遵'):
    ch=''
    for l in t.split('\n'):
      if l.startswith('=='): ch=l.strip('= ');first=1
      elif l.strip(): S.append(('嚴',ch,'經' if first else '',H(l))); first=0
  elif n.startswith('傅奕'):
    ch=''
    for l in t.split('\n'):
      if '言' in l and l.strip().startswith('第') or re.match(r'\s*第.*章',l): ch=l.strip()[:8]
      elif l.strip(): S.append(('傅',ch,'',H(l)))
  elif n.startswith('帛書'): 
    for l in t.split('\n'): S.append(('帛',n,'',H(l)))
  else:
    src='韓' if '韓非' in n and '旁證' not in n else '旁'
    for l in t.split('\n'):
      if not l.strip(): continue
      h=H(l)
      S.append((src,n,l,h))
seenlem=set()
def look(q,T,tch):
  h=H(q); hits=[s for s in S if h in s[3]]
  if h in H(T): return ''
  if not hits: return '✗'
  out=[]
  for a,ch,lem,txt in hits:
    if a in '王河':
      L=H(lem); 
      TT=set(H(T)); LL=set(L); ov=len(TT&LL)/max(1,min(len(TT),len(LL)))
      i=txt.find(h)
      if ov>=.55: r=a+':'+(lem[:16] if len(L)<len(H(T))*.8 else '')
      else: r=f'{a}<{lem[:40]}>'
    elif a=='嚴':
        if lem: r='傅'
        else:
          i=txt.find(h); r='嚴'+ch[:4]+':…'+txt[max(0,i-26):i]+'＿'+txt[i+len(h):i+len(h)+14]
    elif a in '傅帛': r=a
    else:
      # next Laozi quotation after position
      raw=lem; 
      pos=0;cnt=0;i=txt.find(h)
      for k,c in enumerate(raw):
        if cnt==i+len(h): pos=k;break
        if H(c): cnt+=1
      m=re.search(r'(故曰|老子曰|老聃曰|老聃之言曰|之謂|所謂)[：:，]?[「『]([^」』]{2,40})',raw[pos:])
      r=a+'…'+txt[max(0,i-14):i]+'＿'+ (ch[2:7]+':'+raw[:6] if a=='旁' else '')+('→'+m.group(2)[:30] if m else '')
    if r not in out: out.append(r)
  if any(o in '王河韓' for o in out): pass
  c=[o for o in out if o[0] in '王河嚴韓旁']
  if any(o[0] in '傅帛' for o in out): return ''
  out=c
  return '⟦'+'|'.join(out[:3])+'⟧'
def author(b,pos):
  return ''
def tag(b,T,ch):
  def f(m):
    q=m.group(1)
    ps=[p for p in re.split('……|…',q) if len(H(p))>=4]
    return '「'+q+'」'+''.join(look(p,T,ch) for p in ps)
  return re.sub(r'「([^「」]*)」',f,b)
for ch in sys.argv[1:]:
  print('######',ch); T='';sid=0
  for l in open(R+f'src/laozi-{ch}.txt',encoding='utf-8'):
    l=l.rstrip('\n')
    if l.startswith('T: '):
      sid+=1; T=re.sub(r'[/~=^]\d?','',l[3:]); print(f'[{sid}] {T}')
    elif l[:3] in('C: ','D: '): 
      ss=re.findall(r'(?:「[^」]*」|[^。「])*。?',l[3:]); ss=[tag(x,T,ch) for x in ss if x]
      ss=[x for x in ss if '⟦' in x or '✗' in x]
      if ss: print(l[0],''.join(ss))
    elif l.startswith('N: '):
      p=l.split('|'); g=p[2]
      # only sentences holding quotes >=4 chars
      ss=[s for s in re.findall(r'[^。]*(?:「[^」]*」[^。「]*)*。?',g) if any(len(H(q))>=4 and H(q) not in H(T) for q in re.findall('「([^「」]*)」',s))]
      ss=[tag(x,T,ch) for x in ss]; ss=[x for x in ss if '⟦' in x]
      if ss: print('N',p[0][3:]+'|',''.join(ss))

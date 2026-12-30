import re,glob,html
R='/root/w/raw/';P='/root/w/packet/';N='73-79'
rd=lambda f:html.unescape(open(R+f,encoding='utf-8').read())
def clean(t):
    t=re.sub(r'-\{(.*?)\}-',r'\1',t); t=re.sub(r"\{\{另\|(.*?)\|(.*?)\}\}",r'\1',t); t=re.sub(r'<ref.*?</ref>','',t,flags=re.S); t=re.sub(r'\{\{\*\|(.*?)\}\}',r'〔注〕\1',t,flags=re.S); t=re.sub(r'\[\[File:[^\]]*\]\]','',t); t=re.sub(r'\{\{YL\|(.*?)\}\}',r'\1',t)
    return re.sub(r"'''|</?onlyinclude>",'',t)
def cut(t,a,b):
    i=t.index(a); j=t.find(b,i); return t[i:j if j>0 else None]
w=rd('wb3.wiki'); o=clean(cut(w,'==七十三章==','==八十章=='))
t=clean('\n'.join(w.split('\n')[1564:])); a=t.find('七十三'); b=t.find('八十',a); a=t.find('之所惡\n'); b=t.find('不令\n',a); print('音義',a,b)
if a>=0: o+='\n== 陸德明《經典釋文．老子音義》（王弼本附） ==\n'+t[a:b]
open(P+f'王弼{N}.txt','w').write(o)
open(P+f'河上公{N}.txt','w').write(clean(cut(rd('hsg_de.wiki'),'==任為==','==獨立==')))
open(P+f'嚴遵指歸{N}.txt','w').write(clean(cut(rd('zg6.wiki'),'==勇敢篇==','{{footer')+cut(rd('zg7.wiki'),'==人之飢篇==','==小國寡民篇==')))
open(P+f'傅奕古本{N}.txt','w').write(cut(rd('fuyi.wiki'),'第七十三章','第八十章'))
pt=re.compile('受國之|代大匠|司殺|張弓|天道無親|兵[強彊]則|木[強彊]則|柔弱者生|柔弱者，生|柔弱於水|柔之勝|弱之勝|左[契券]|右[契券]|畏死|食稅|人之飢|人之饑|天網|不召|正言若反|以生為者|貴生|筋信|筋肕|筋韌|筋朋|骨強|骨彊|和大怨|報怨|損有餘|勇於')
o=['維基文庫，2026-12-30 取。本書註解引用的旁證（只摘相關段落）。']
for f in ['jielao','yulao','liezi2','shiji61','shiji76','quli','yinwen','hhs30','sy10','zz_quqie','gzneiye','gzxs2']+[x.split('/')[-1][:-5] for x in glob.glob(R+'hn_*.wiki') if 'daoying2' not in x]:
    T=clean(rd(f+'.wiki'))
    for l in T.split('\n'):
        if pt.search(l): o.append(f'[{f}] '+(l if len(l)<700 else ' …… '.join(l[max(0,m.start()-200):m.end()+220] for m in pt.finditer(l))))
T=clean(rd('zgc28.wiki'))
for m in re.finditer('右契',T): o.append('[zgc28] '+T[max(0,m.start()-150):m.end()+150].replace('\n',' '))
sw=[]
import collections
for f in sorted(glob.glob(R+'sw_80_*.wiki')):
    for l in clean(rd(f.split('/')[-1])).split('\n'):
        if re.match(r'^(㮓|栝|枯|槀|兢|詬|罔|网|徹|勶|坦|墠|繟|斲|奇|畸|悈|懼|瞿|脃|脆|稅|隊|隧|契|券|芥|損|抑|酉|余|餘|恢|㤥|亢|攻|竸|詢|訽|伸|信|骾|怨|謀|飢|饑|賢)（?',l): sw.append(f'[說文] {l}')
o+=sw; print(len(o),len(sw)); open(P+f'旁證_先秦漢{N}.txt','w').write('\n'.join(o)+'\n')
def rows(f): return re.findall(r'<section begin="([^"]+)"/>(.*?)<section end',rd(f),re.S)
o=['維基文庫釋文，第七十三至七十九章各行。□ = 殘缺。乙本上截N行接下截N行。與 findings.md 不合處以 findings.md 為準。']
for h in '上下':
    o.append(f'== 乙本 {h}截 ==')
    for i in range(1,10):
        for l,x in rows(f'yi_p{i}.wiki'):
            m=re.match(r'(\d+)(上|下)',l)
            if m and m[2]==h and 37<=int(m[1])<=43: o.append(f'{l}\t{x.strip()}')
o.append('== 甲本 77-92行 ==')
for i in range(1,9):
    for l,x in rows(f'jia_p{i}.wiki'):
        if 77<=int(re.match(r'\d+',l)[0])<=92:o.append(f'{l}\t{x.strip()}')
open(P+f'帛書釋文{N}.txt','w').write('\n'.join(o)+'\n')

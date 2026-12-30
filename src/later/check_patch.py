"""usage: LATER=<commentary folder> python3 -I src/later/check_patch.py SITE_DIR PATCH.json ...  verifies ids, fields, and that every quote is in its cited file"""
import json,sys,glob,os,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from find import key,P as LATER
H=sys.argv[1].rstrip('/')+'/'; S={}
for f in glob.glob(H+'chapters/0*.json'):
    for s in json.load(open(f))['sentences']: S[s['id']]=s
src={os.path.basename(f)[:-4]:key(open(f).read())[0] for f in glob.glob(LATER+'*.txt')}
allsrc=''.join(src.values()); bad=0
early=''.join(key(open(f).read())[0] for f in glob.glob(H+'src/0?-*.txt') if 'han' not in f)
def err(*x):
    global bad; bad+=1; print('ERR',*x)
for f in sys.argv[2:]:
    P=json.load(open(f)); seen=set()
    for p in P:
        i=p.get('id'); s=S.get(i)
        if not s: err('no id',i); continue
        if i in seen: err('duplicate id',i)
        seen.add(i)
        extra=set(p)-{'id','D','DE','N','C','CE','evidence','why'}
        if extra: err(i,'unknown keys',extra)
        for a,b in (('D','DE'),('C','CE')):
            if (a in p)!=(b in p): err(i,a,'and',b,'must come together')
            if p.get(a) and '\n' in p[a]+p[b]: err(i,'newline')
        for n in p.get('N',[]):
            if set(n)!={'term','zhuyin','gloss','gloss_en'}: err(i,'note keys',set(n))
            elif '|' in ''.join(n.values()): err(i,'pipe in note')
        if not p.get('evidence'): err(i,'no evidence')
        for e in p.get('evidence',[]):
            if not e.get('scholar') or not e.get('work') or not e.get('quote'): err(i,'evidence needs scholar, work, quote',e); continue
            if e.get('file'):
                if e['file'] not in src: err(i,'no file',e['file'])
                elif key(e['quote'])[0] not in src[e['file']]: err(i,'quote not in',e['file'],e['quote'])
            elif not str(e.get('url','')).startswith('http'): err(i,'evidence needs file or url')
        # every 「quotation」 of 6+ characters in the new prose must be in some source or the existing notes
        for fld in ('D','C')+tuple(range(len(p.get('N',[])))):
            t=p.get(fld,'') if isinstance(fld,str) else p['N'][fld].get('gloss','')
            for q in re.findall(r'「([^「」]{6,})」',t):
                for part in re.split('…+',q):
                    k=key(part)[0]
                    if len(k)>=5 and k not in allsrc and k not in early: print('QUOTE?',i,part)
        for t in [p.get('D',''),p.get('C','')]+[n.get('gloss','') for n in p.get('N',[])]:
            if '後世有學者' in t: print('UNNAMED',i)
    print(f,len(P),'patches; with D:',sum('D' in p for p in P),'newly disputed:',sum('D' in p and p['id'] in S and not S[p['id']]['disputed'] for p in P))
print('errors',bad)

"""Independent pinyin check. Compares every pinyin syllable in the chapter files and dict.json
with the pinyin that 教育部《重編國語辭典修訂本》 (g0v moedict-data) gives for the same character and zhuyin.
Usage: python3 -I check_pinyin.py <dict-revised.json> <site/chapters dir>
Prints mismatches and readings the dictionary does not list (check those by hand); exit 1 on any mismatch."""
import json, sys, glob, os, re, unicodedata, collections
moe = json.load(open(sys.argv[1])); CH = sys.argv[2]
ref = collections.defaultdict(set)   # (char, bopomofo) -> {pinyin}
for e in moe:
    t = e.get('title', '')
    if len(t) != 1: continue
    for h in e.get('heteronyms', []):
        b, p = h.get('bopomofo', ''), h.get('pinyin', '')
        if not b or not p: continue
        # entries like （讀音）ㄒㄩㄝˊ（語音）ㄒㄧㄠˊ pair up with （讀音）xué（語音）xiáo
        bs = re.split(r'（[^）]*）', b); ps = re.split(r'（[^）]*）', p)
        bs = [x.strip() for x in bs if x.strip()]; ps = [x.strip() for x in ps if x.strip()]
        if len(bs) == len(ps):
            for x, y in zip(bs, ps): ref[(t, x)].add(y)
N = lambda s: unicodedata.normalize('NFC', s.strip().lower())
bad, unlisted, ok = [], [], 0
def chk(where, c, z, p):
    global ok
    r = ref.get((c, z))
    if not r: unlisted.append(f'{where}\t{c}\t{z}\t{p}'); return
    if N(p) in {N(x) for x in r}: ok += 1
    else: bad.append(f'{where}\t{c}\t{z}\tours={p}\tmoe={"/".join(sorted(r))}')
for f in sorted(glob.glob(os.path.join(CH, '0*.json')) + glob.glob(os.path.join(CH, 'laozi-*.json'))):
    d = json.load(open(f))
    for s in d['sentences']:
        for c in s['chars']:
            if c['zhuyin']: chk(s['id'], c['c'], c['zhuyin'], c.get('pinyin', ''))
        for n in s.get('notes', []):
            hans = [ch for ch in n['term'] if unicodedata.category(ch) == 'Lo']
            zs = n['zhuyin'].replace('、', ' ').split(); ps = n.get('pinyin', '').split()
            if len(zs) != len(ps) or len(zs) != len(hans): bad.append(f"{s['id']} note {n['term']}: count {len(hans)}/{len(zs)}/{len(ps)}"); continue
            for c, z, p in zip(hans, zs, ps): chk(s['id'] + ' note', c, z, p)
dd = json.load(open(os.path.join(CH, 'dict.json')))['chars']
for c, v in dd.items():
    for r in v['r']: chk('dict', c, r['zy'], r.get('py', ''))
print('matched', ok, 'mismatch', len(bad), 'not in dictionary', len(unlisted))
for x in bad: print('MISMATCH', x)
for x in unlisted: print('UNLISTED', x)
sys.exit(1 if bad else 0)

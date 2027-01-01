"""Build site/chapters/dict.json: one general dictionary card per character used in any chapter.
Usage: python3 -I build_dict.py <dict-revised.json> [--worklist missing.txt]
<dict-revised.json> = 教育部《重編國語辭典修訂本》 as JSON from g0v/moedict-data
  (curl https://raw.githubusercontent.com/g0v/moedict-data/master/dict-revised.json.xz | xz -d).
English per sense lives in dict-en.json as {char: {zhuyin: [[zh_def, english], ...]}}, matched on the zh text.
Senses with no English are listed in the worklist; write them into dict-en.json and rerun."""
import json, re, sys, glob, os, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
from pinyin import zy2py  # pinyin from the 教育部 zhuyin of each reading
SITE = os.path.join(HERE, '..', '..', 'site', 'chapters')
moe = json.load(open(sys.argv[1]))
wl = sys.argv[sys.argv.index('--worklist') + 1] if '--worklist' in sys.argv else None
VAR = {'湌': '餐', '穅': '糠', '园': '圓', '牀': '床', '猨': '猿', '鰌': '鰍', '鬭': '鬥', '迹': '跡', '蜋': '螂', '柤': '楂', '暤': '皞', '咶': '舐', '无': '無', '𦔻': '聖', '𧠹': '窺', '㙂': '兌', '芜': '蕪', '𧒒': '蜂', '𤨷': '寶', '𥸕': '蔂', '虆': '蔂', '𤥯': '寶', '𠇺': '狎', '𧙔': '恢', '䂂': '懼', '椊': '脆', '𣒞': '枯', '勶': '徹', '訽': '詬', '𥘟': '魂', '𧝬': '敝', '𠧞': '兆', '𥺌': '餘', '𦄿': '纆'}  # variant forms whose entry only says 「X」的異體字
DROP = re.compile(r'^(姓|.*部首之一|人名用字|地名用字|.*之又音|.*的異體字|.*之讀音|.*之語音)')
KIND = {'又音': 'alternative reading of', '讀音': 'literary reading of', '語音': 'colloquial reading of'}
POS = {'名':'n.','動':'v.','形':'adj.','副':'adv.','介':'prep.','連':'conj.','助':'part.','代':'pron.','歎':'interj.','綴':'affix','量':'meas.','擬':'onom.'}
idx = collections.defaultdict(list)
for e in moe:
    t = e.get('title', '')
    if len(t) == 1: idx[t].append(e)
use, order = collections.Counter(), []
for f in sorted(glob.glob(os.path.join(SITE, '[0-9][0-9]-*.json')) + glob.glob(os.path.join(SITE, 'laozi-*.json'))):
    for s in json.load(open(f))['sentences']:
        for ch in s['chars']:
            if ch['zhuyin']:
                use[(ch['c'], ch['zhuyin'])] += 1
                if ch['c'] not in order: order.append(ch['c'])
            for l in ch.get('lo', []):  # the word a loan or slip stands for needs a card too (guide §9); a slip's word is third: 千 → 仁（仞）
                b = l[2] if len(l) > 2 else l[1]
                if b not in order: order.append(b)
en = json.load(open(os.path.join(HERE, 'dict-en.json')))
def sel(ds):
    ds = [dict(x, **{'def': x['def'] or ''.join(x.get('link', []))}) for x in ds]
    ds = [x for x in ds if x['def'].strip() and not re.fullmatch(r'\(一\)、?', x['def'].strip()) and not DROP.match(x['def'])]
    if len(ds) <= 12: return ds
    return [x for i, x in enumerate(ds) if i < 6 or x.get('quote')]
out, missing = {}, []
for c in order:
    src = idx.get(VAR.get(c, c), [])
    hs = [h for e in src for h in e['heteronyms'] if h.get('bopomofo')]
    if not hs: missing.append(f'{c}\tNO ENTRY'); continue
    R = []
    for h in hs:
        ds = h.get('definitions', [])
        s = sel(ds)
        if s:
            have = {zh: e for zh, e in en.get(c, {}).get(h['bopomofo'], [])}
            senses = []
            for x in s:
                e = have.get(x['def'])
                if not e: missing.append(f"{c}\t{h['bopomofo']}\t{x.get('type','')}\t{x['def']}")
                senses.append([x.get('type', ''), x['def'], e or ''])
            R.append({'zy': h['bopomofo'], 's': senses})
        elif ds and ''.join(x['def'] for x in ds).strip():
            n = ''.join(x['def'] for x in ds) if ds[0]['def'].startswith('(一)、') else ds[0]['def']
            R.append({'zy': h['bopomofo'], 'note': n})
    for r in R: r['py'] = zy2py(r['zy'])
    for r in R:
        if 'note' in r:
            m = re.search(r'之(又音|讀音|語音)', r['note'])
            if m:
                ref = max((x for x in R if 's' in x), key=lambda x: len(x['s']))['zy']
                r['note_en'] = f'{KIND[m.group(1)]} {ref}' + (' (sense 1)' if '1.之' in r['note'] else ''); r['ref'] = ref
            elif r['note'].startswith('人名用字'): r['note_en'] = 'used in personal names'
            elif r['note'].startswith('姓'): r['note_en'] = 'a surname'
            elif r['note'].startswith('地名用字'): r['note_en'] = 'used in place names'
            elif '部首之一' in r['note']: r['note_en'] = 'one of the 214 radicals'
            else: r['note_en'] = ''; print('note without English:', c, r['zy'], r['note'])
    R.sort(key=lambda r: -use[(c, r['zy'])])  # readings used in the book first (stable)
    d = {'r': R}
    if c in VAR: d['variant_of'] = VAR[c]
    out[c] = d
meta = {'source': '教育部《重編國語辭典修訂本》（臺灣學術網路第六版），經 g0v moedict-data 取得',
        'license': '中文釋義：CC BY-ND 3.0 TW，教育部著作，原文照錄未改作。English glosses written for this reader.',
        'pos_en': POS}
json.dump({'meta': meta, 'chars': out}, open(os.path.join(SITE, 'dict.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
print('chars', len(out), 'senses', sum(len(r.get('s', [])) for d in out.values() for r in d['r']), 'missing English', len(missing))
if wl: open(wl, 'w').write('\n'.join(missing) + '\n')
elif missing: print('\n'.join(missing[:20]))

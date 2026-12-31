"""Check the loan-character labels in 字詞 (guide §5a).  python3 -I src/check_loans.py <chapters-dir> [--table]
Every label must have the shape  通假：景 → 影。  (or 古今字 / 異體字 / 或通假), with its English form in gloss_en.
Lists sentences where a character has the same reading as a labelled loan elsewhere but carries no label: look at each by hand.
--table prints every labelled pair with its sentences."""
import json, re, sys, glob, os, collections
EN = {'通假': 'Loan character', '或通假': 'Possible loan', '古今字': 'Older form', '異體字': 'Variant form'}
P = re.compile(r'(或通假|通假|古今字|異體字)：(.) → (.)。')
docs = [json.load(open(f, encoding='utf-8')) for f in sorted(glob.glob(os.path.join(sys.argv[1], '0*.json')) + glob.glob(os.path.join(sys.argv[1], 'laozi-*.json')))]
pairs, count, bad = collections.defaultdict(list), collections.Counter(), []
seen = collections.defaultdict(set)   # (char, zhuyin) -> pairs, certain loans only
for d in docs:
    for s in d['sentences']:
        for n in s['notes']:
            L = P.findall(n['gloss'])
            head = re.match(r'(?:(?:或通假|通假|古今字|異體字)：. → .。)*', n['gloss']).group()
            if len(P.findall(head)) != len(L): bad.append((s['id'], n['term'], 'label not at the start'))
            if re.search(r'(通假|古今字|異體字)：', n['gloss']) and not L: bad.append((s['id'], n['term'], 'label shape'))
            for k, a, b in L:
                pairs[k, a, b].append(s['id']); count[k] += 1
                if f'{EN[k]}: {a} → {b}.' not in n['gloss_en']: bad.append((s['id'], n['term'], f'English label for {a} → {b}'))
                if a not in s['text']: bad.append((s['id'], n['term'], f'{a} is not in the sentence'))
                hans = [c for c in n['term'] if '\u3400' <= c]; z = n['zhuyin'].split()
                if k in ('通假', '古今字') and a in hans and len(z) == len(hans): seen[a, z[hans.index(a)]].add(a + '→' + b)
SLIP = re.compile(r'疑為誤字：(.{1,2}) → (.)(?:（(.)）)? ?([ㄅ-ㄩ]+[ˊˇˋ]?)。')  # possible scribal slips (guide §11)
for d in docs:
    for s in d['sentences']:
        for n in s['notes']:
            if '疑為誤字：' not in n['gloss']: continue
            m = SLIP.match(n['gloss'])
            if not m: bad.append((s['id'], n['term'], 'slip label shape, or not at the start')); continue
            a, b, w, z = m.groups()
            if not n['gloss_en'].startswith(f"Possible slip: {a} → {b}{f' ({w})' if w else ''} {z}."): bad.append((s['id'], n['term'], 'English slip label'))
            if P.search(n['gloss']): bad.append((s['id'], n['term'], 'loan label and slip label together'))
            pairs['疑為誤字', a, w or b].append(s['id']); count['疑為誤字'] += 1
print('labels', dict(count), 'total', sum(count.values()))
print('PROBLEMS', len(bad)); [print(' ', *x) for x in bad]
SKIP = set('而以無已')  # function words, nearly always themselves
print('SAME CHARACTER AND READING, NO LABEL (check by hand):')
for d in docs:
    for s in d['sentences']:
        lab = {a for n in s['notes'] for _, a, _ in P.findall(n['gloss'])}
        for key in dict.fromkeys((c['c'], c['zhuyin']) for c in s['chars']):
            if key in seen and key[0] not in SKIP and key[0] not in lab: print(' ', s['id'], *key, ' '.join(seen[key]), s['text'][:30])
if '--table' in sys.argv:
    for (k, a, b), ids in sorted(pairs.items()): print(k, a, '→', b, ' '.join(ids))

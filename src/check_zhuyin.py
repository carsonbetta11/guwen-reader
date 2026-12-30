"""Check every (character, zhuyin) pair of chapter JSON files against the 教育部 dictionary readings.
Usage: python3 -I check_zhuyin.py <dict-revised.json> <chapter.json> [...]
Prints pairs whose zhuyin is not a listed reading of that character (explain each deliberate exception in 字詞)."""
import json, sys, re, collections
moe = json.load(open(sys.argv[1]))
R = collections.defaultdict(set)
for e in moe:
    t = e.get('title', '')
    if len(t) != 1: continue
    for h in e.get('heteronyms', []):
        for x in re.split(r'（[^）]*）', h.get('bopomofo', '')):
            if x.strip(): R[t].add(x.strip())
bad = collections.Counter()
for f in sys.argv[2:]:
    for s in json.load(open(f))['sentences']:
        for c in s['chars']:
            if c['zhuyin'] and c['zhuyin'] not in R.get(c['c'], ()):
                bad[(c['c'], c['zhuyin'], '/'.join(sorted(R.get(c['c'], ()))) or 'NO ENTRY')] += 1
        for n in s['notes']:
            hs = [ch for ch in n['term'] if re.match(r'[㐀-鿿\U00020000-\U0002ffff]', ch)]
            for ch, z in zip(hs, n['zhuyin'].replace('、', ' ').split()):
                if z not in R.get(ch, ()): bad[(ch, z, '/'.join(sorted(R.get(ch, ()))) or 'NO ENTRY')] += 1
for (c, z, r), n in sorted(bad.items()): print(f'{c}\t{z}\tx{n}\tdictionary: {r}')
print('unlisted pairs', len(bad))

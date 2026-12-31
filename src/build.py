import json, re, sys, os, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pinyin import zy2py  # pinyin is derived from the verified zhuyin, never from the characters
SRC = sys.argv[1]; OUT = sys.argv[2]; META = json.load(open(sys.argv[3]))
BOPO = re.compile(r'^˙?[ㄅ-ㄩㆠ-ㆿ]{1,3}[ˊˇˋ]?$')
MARKS = r'=[2-9]?|[/~^]'  # layout marks in T:, kept out of the text
def is_han(ch):
    return unicodedata.category(ch) == 'Lo' and not ('㄀' <= ch <= 'ㄯ')
sents, para, cur, errs = [], 0, None, []
LOAN = re.compile(r'(或通假|通假|古今字|異體字)：(.) → (.)。')
SLIP = re.compile(r'疑為誤字：(.{1,2}) → (.)(?:（(.)）)? ?([ㄅ-ㄩ]+[ˊˇˋ]?)。')  # a possible scribal slip (guide §11)
def mark_loans(sid, chars, notes, only):
    """Put each 通假 label (guide §5a) on the characters it covers, so their 字卡 shows the word meant (guide §9).
    A label covers every occurrence in the sentence read as the note reads it; LN: narrows that."""
    for n in notes:
        hans = [c for c in n['term'] if is_han(c)]
        nz = n['zhuyin'].replace('、', ' ').split()
        labels = [(k, a, [k, b]) for k, a, b in LOAN.findall(n['gloss'])]
        labels += [('疑為誤字', a, ['疑為誤字', b, w or b, z]) for a, b, w, z in SLIP.findall(n['gloss'])]
        if '疑為誤字：' in n['gloss'] and not SLIP.match(n['gloss']): errs.append(f"{sid} slip label shape: {n['gloss'][:20]}")
        for kind, a, lab in labels:
            occ = [c for c in chars if c['c'] == a and c['zhuyin']]
            if len(a) > 1:  # one character miswritten as two (之心 → 志): each of the two gets the label, with the pair as its last element
                occ = [c for i in range(len(chars)) if ''.join(x['c'] for x in chars[i:i + len(a)]) == a for c in chars[i:i + len(a)]]
                lab = lab + [a]
            elif a in only:
                occ = [occ[i - 1] for i in only[a]]
            elif a in hans and len(nz) == len(hans):
                occ = [c for c in occ if c['zhuyin'] == nz[hans.index(a)]]
            if not occ: errs.append(f'{sid} label {a} → {lab[1]} covers no character')
            for c in occ:
                if lab not in c.setdefault('lo', []): c['lo'].append(lab)
def slip_marks(v):
    """{…} in B: / E: marks the words that follow a corrected slip -> (plain text, [[start, length], …] in UTF-16 units, as the page counts)."""
    out, spans = '', []
    for i, part in enumerate(re.split('[{}]', v)):
        if i % 2: spans.append([len(out.encode('utf-16-le')) // 2, len(part.encode('utf-16-le')) // 2])
        out += part
    return out, spans
def flush():
    global cur
    if cur and cur.get('T'):
        sents.append(cur)
    cur = None
for raw in open(SRC, encoding='utf-8'):
    line = raw.rstrip('\n')
    if line.startswith('#') or not line.strip():
        continue
    if line.startswith('@p'):
        flush(); para = int(line[2:]); continue
    if line.strip() == '---':
        flush(); continue
    if cur is None: cur = {'p': para, 'N': []}
    k, _, v = line.partition(': ')
    v = v.strip()
    if k == 'N':
        parts = v.split('|')
        if len(parts) != 4 or not parts[3].strip(): errs.append(f'bad note (need term|zhuyin|gloss|gloss_en): {v[:40]}')
        else: cur['N'].append({'term': parts[0], 'zhuyin': parts[1], 'pinyin': zy2py(parts[1]), 'gloss': parts[2], 'gloss_en': parts[3].strip()})
    elif k == 'LN':  # which occurrences a loan label covers, when not all with the same reading: LN: 以=1
        a, _, nums = v.partition('=')
        cur.setdefault('LN', {})[a] = [int(x) for x in nums.split(',')]
    elif k in ('D','DE'):  # 爭議: every D: line is a paragraph, every DE: line its English (guide §5)
        cur[k] = cur[k] + '\n' + v if k in cur else v
    elif k in ('T','Z','B','E','C','CE','K','KE'):
        cur[k] = v
    else:
        errs.append(f'bad line: {line[:40]}')
flush()
out = []
for i, s in enumerate(sents, 1):
    if re.search('[/~^=]', s['T']) and not META.get('verse'): errs.append(f'line break in a prose chapter: {s["T"][:20]}')
    sid = f"{META['id']}-{i:03d}"
    zs = s.get('Z','').split()
    for z in zs:
        if not BOPO.match(z): errs.append(f'{sid} bad zhuyin {z}')
    chars, zi, fill, align = [], 0, False, False
    for m in re.finditer(r'=([2-9]?)|.', s['T']):
        ch, col = m.group(0)[0], m.group(1)
        if ch in '/~=':  # verse (老子): end of a line, or the turn inside a line where a narrow screen folds it
            chars[-1]['br'] = 'line' if ch == '/' else 'half'
            if ch == '=': chars[-1]['col'] = int(col or 1)  # a true parallel: this turn shares a column (guide §11)
            continue
        if ch == '^': align = True; continue  # starts in the same column as the other ^ lines of the stanza
        if ch in '〔〕': fill = ch == '〔'
        if is_han(ch):
            z = zs[zi] if zi < len(zs) else '?'; zi += 1
            chars.append({'c': ch, 'zhuyin': z, 'pinyin': zy2py(z) if BOPO.match(z) else '', **({'fill': True} if fill else {})})
        else:
            chars.append({'c': ch, 'zhuyin': ''})
        if align: chars[-1]['al'] = True; align = False
    if align: errs.append(f'{sid} ^ with nothing after it')
    if zi != len(zs): errs.append(f'{sid} count mismatch: {zi} han vs {len(zs)} zhuyin :: {s["T"]}')
    # every filled gap 〔…〕 (老子) needs a 字詞 note that names its source
    for g in re.findall(r'〔(.*?)〕', re.sub(MARKS, '', s['T'])):
        if not any(n['term'] == g and re.match(r'補字：據(甲本|傅奕本|王弼本)。', n['gloss']) and n['gloss_en'].startswith('Supplied from: ') for n in s['N']):
            errs.append(f'{sid} filled gap 〔{g}〕 without its 補字 note')
    for k in ('B','E'):
        if not s.get(k): errs.append(f'{sid} missing {k}')
    for n in s['N']:
        nz = n['zhuyin'].replace('、',' ').split()
        hans = [c for c in n['term'] if is_han(c)]
        if len(nz) != len(hans): errs.append(f'{sid} note zhuyin count {n["term"]}')
        else:
            # note zhuyin must agree with the sentence's zhuyin when the term occurs verbatim
            pass
    mark_loans(sid, chars, s['N'], s.get('LN', {}))
    slips = sum(n['gloss'].startswith('疑為誤字：') for n in s['N'])
    (bz, bm), (ez, em) = slip_marks(s.get('B', '')), slip_marks(s.get('E', ''))
    if not (len(bm) == len(em) == slips): errs.append(f'{sid} slip labels and {{…}} marks in B and E do not match')
    rec = {'id': sid, 'paragraph': s['p'], 'text': re.sub(MARKS, '', s['T']), 'chars': chars,
           'baihua': bz, 'english': ez, 'notes': s['N'], **({'slip': {'baihua': bm, 'english': em}} if slips else {}),
           'disputed': bool(s.get('D')), 'disputed_note': s.get('D', '')}
    if s.get('D'):
        if not s.get('DE'): errs.append(f'{sid} disputed note without DE (English)')
        elif s['D'].count('\n') != s['DE'].count('\n'): errs.append(f'{sid} D and DE do not have the same number of paragraphs')
        rec['disputed_note_en'] = s.get('DE', '')
    elif s.get('DE'): errs.append(f'{sid} DE without D')
    if s.get('C'):
        rec['commentary'] = s['C']
        if not s.get('CE'): errs.append(f'{sid} commentary without CE (English)')
        rec['commentary_en'] = s.get('CE', '')
    elif s.get('CE'): errs.append(f'{sid} CE without C')
    if bool(s.get('K')) != bool(s.get('KE')): errs.append(f'{sid} 校字 needs both K and KE')
    if s.get('K'):  # 校字 (老子, guide §11): a reading settled on the silk photograph
        rec['textual_note'] = s['K']; rec['textual_note_en'] = s.get('KE', '')
    out.append(rec)
# consistency: note zhuyin vs text zhuyin for terms that appear contiguously in the sentence
for rec in out:
    hz = [(c['c'], c['zhuyin']) for c in rec['chars'] if c['zhuyin']]
    hs = ''.join(c for c, _ in hz)
    for n in rec['notes']:
        term = ''.join(c for c in n['term'] if is_han(c))
        nz = n['zhuyin'].replace('、',' ').split()
        if not term or len(nz) != len(term): continue
        occ = [p for p in range(len(hs)) if hs.startswith(term, p)]
        if occ and not any([z for _, z in hz[p:p+len(term)]] == nz for p in occ):
            errs.append(f"{rec['id']} note/text zhuyin differ for {n['term']}: {nz}")
doc = dict(META); doc['sentences'] = out
doc['paragraph_count'] = max(r['paragraph'] for r in out)
json.dump(doc, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
han = ''.join(c['c'] for r in out for c in r['chars'] if c['zhuyin'])
print('sentences', len(out), 'han chars', len(han), 'disputed', sum(r['disputed'] for r in out))
print('\n'.join(errs) if errs else 'NO ERRORS')
open(SRC.replace('.txt','') + '.han.txt', 'w').write(han)

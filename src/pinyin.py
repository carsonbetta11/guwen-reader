"""Zhuyin (Taiwan 注音) -> Hanyu Pinyin with tone marks, derived mechanically from the verified zhuyin.

Never derive pinyin from the characters: the zhuyin already fixes which reading (破音字) is meant.
zy2py('ㄓㄠˋ') -> 'zhào'; zy2py('˙ㄗ') -> 'zi'; multi-syllable strings keep their separators.
"""
import re

INIT = {'ㄅ':'b','ㄆ':'p','ㄇ':'m','ㄈ':'f','ㄉ':'d','ㄊ':'t','ㄋ':'n','ㄌ':'l','ㄍ':'g','ㄎ':'k','ㄏ':'h',
        'ㄐ':'j','ㄑ':'q','ㄒ':'x','ㄓ':'zh','ㄔ':'ch','ㄕ':'sh','ㄖ':'r','ㄗ':'z','ㄘ':'c','ㄙ':'s'}
# finals after an initial
FIN = {'':'', 'ㄚ':'a','ㄛ':'o','ㄜ':'e','ㄝ':'ê','ㄞ':'ai','ㄟ':'ei','ㄠ':'ao','ㄡ':'ou','ㄢ':'an','ㄣ':'en','ㄤ':'ang','ㄥ':'eng','ㄦ':'er',
       'ㄧ':'i','ㄧㄚ':'ia','ㄧㄛ':'io','ㄧㄝ':'ie','ㄧㄞ':'iai','ㄧㄠ':'iao','ㄧㄡ':'iu','ㄧㄢ':'ian','ㄧㄣ':'in','ㄧㄤ':'iang','ㄧㄥ':'ing',
       'ㄨ':'u','ㄨㄚ':'ua','ㄨㄛ':'uo','ㄨㄞ':'uai','ㄨㄟ':'ui','ㄨㄢ':'uan','ㄨㄣ':'un','ㄨㄤ':'uang','ㄨㄥ':'ong',
       'ㄩ':'ü','ㄩㄝ':'üe','ㄩㄢ':'üan','ㄩㄣ':'ün','ㄩㄥ':'iong'}
# finals with no initial
ZERO = {'ㄧ':'yi','ㄧㄚ':'ya','ㄧㄛ':'yo','ㄧㄝ':'ye','ㄧㄞ':'yai','ㄧㄠ':'yao','ㄧㄡ':'you','ㄧㄢ':'yan','ㄧㄣ':'yin','ㄧㄤ':'yang','ㄧㄥ':'ying',
        'ㄨ':'wu','ㄨㄚ':'wa','ㄨㄛ':'wo','ㄨㄞ':'wai','ㄨㄟ':'wei','ㄨㄢ':'wan','ㄨㄣ':'wen','ㄨㄤ':'wang','ㄨㄥ':'weng',
        'ㄩ':'yu','ㄩㄝ':'yue','ㄩㄢ':'yuan','ㄩㄣ':'yun','ㄩㄥ':'yong'}
TONE = {'ˊ':2,'ˇ':3,'ˋ':4}
MARK = {'a':'āáǎà','o':'ōóǒò','e':'ēéěè','i':'īíǐì','u':'ūúǔù','ü':'ǖǘǚǜ'}
SYL = re.compile(r'^(˙)?([ㄅ-ㄙ]?)([ㄚ-ㄩ]*)([ˊˇˋ]?)$')

def _mark(s, t):
    if t in (0, 5): return s
    if 'ê' in s: return s.replace('ê', 'ê' + '̄́̌̀'[t-1])
    for v in ('a', 'e'):
        if v in s: i = s.index(v); break
    else:
        if 'ou' in s: i = s.index('o')
        else: i = max(j for j, ch in enumerate(s) if ch in 'aoeiuü')
    return s[:i] + MARK[s[i]][t-1] + s[i+1:]

def syl(z):
    m = SYL.match(z)
    if not m: raise ValueError(f'not a zhuyin syllable: {z!r}')
    light, ini, fin, tone = m.groups()
    t = 5 if light else TONE.get(tone, 1)
    if ini:
        i = INIT[ini]
        if fin == '':
            if ini not in 'ㄓㄔㄕㄖㄗㄘㄙ': raise ValueError(f'bare initial: {z!r}')
            base = i + 'i'
        else:
            if fin not in FIN: raise ValueError(f'unknown final: {z!r}')
            f = FIN[fin]
            if ini in 'ㄐㄑㄒ': f = f.replace('ü', 'u')
            if ini in 'ㄅㄆㄇㄈ' and fin == 'ㄨㄥ': f = 'eng'   # ㄅㄨㄥ etc. do not occur; ㄈㄥ is feng
            base = i + f
    else:
        if fin in ZERO: base = ZERO[fin]
        elif fin in FIN and fin: base = FIN[fin]
        else: raise ValueError(f'unknown syllable: {z!r}')
    return _mark(base, t)

def zy2py(z):
    """Convert one or more syllables; separators (space, 、) are kept, joined as single spaces."""
    if not z: return ''
    return ' '.join(syl(s) for s in z.replace('、', ' ').replace('　', ' ').split())

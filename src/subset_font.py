"""Rebuild fonts/tw-kai-subset.woff2 (TW-Kai 全字庫正楷體, subset to the characters the page uses).
Run after EVERY chapter/dictionary change, simplified characters included (the 简 sidebar uses them in 宋 and 楷):
  node src/sc_chars.js <site-dir>      # writes src/sc-chars.txt (OpenCC tw->cn of everything shown)
  python3 -I src/subset_font.py <TW-Kai-98_1.ttf> <site-dir>
Rare characters (U+20000 and up, e.g. 𦔻 in 老子 49) are in a second font of the same package, TW-Kai-Ext-B-98_1.ttf.
It is picked up from the same folder and written to fonts/tw-kai-extb-subset.woff2 (font-family "TW-Kai ExtB" in index.html).
<site-dir> holds index.html, chapters/*.json, fonts/. Needs: pip install fonttools brotli.
Source font: Ubuntu 20.04 (focal) multiverse package fonts-cns11643-kai (v103.1), file
usr/share/fonts/truetype/cns11643/TW-Kai-98_1.ttf; fetch the .deb from
http://ports.ubuntu.com/ubuntu-ports/pool/multiverse/f/fonts-cns11643/fonts-cns11643-kai_103.1+20181001-1ubuntu1_all.deb
(archive.ubuntu.com returns 403 from the cloud container; ports.ubuntu.com works) and unpack with dpkg-deb -x.
Licence: 政府資料開放授權條款 (OGDL-TW 1.0, compatible with CC-BY-4.0), (c) 國家發展委員會."""
import sys, glob, os, re, hashlib
from fontTools import subset
from fontTools.ttLib import TTFont
ttf, site = sys.argv[1], sys.argv[2]
chars = set()
for f in [os.path.join(site, 'index.html')] + glob.glob(os.path.join(site, 'chapters', '*.json')):
    chars |= set(open(f, encoding='utf-8').read())
if os.path.exists(os.path.join(site, 'src', 'sc-chars.txt')): chars |= set(open(os.path.join(site, 'src', 'sc-chars.txt'), encoding='utf-8').read())
chars = {c for c in chars if ord(c) > 0x2E7F}
def build(ttf, chars, name):
    cmap = TTFont(ttf, lazy=True).getBestCmap()
    missing = sorted(c for c in chars if ord(c) not in cmap)
    opts = subset.Options(); opts.flavor = 'woff2'; opts.layout_features = ['*']; opts.hinting = False; opts.desubroutinize = True
    font = subset.load_font(ttf, opts)
    s = subset.Subsetter(opts); s.populate(text=''.join(sorted(chars))); s.subset(font)
    out = os.path.join(site, 'fonts', name); os.makedirs(os.path.dirname(out), exist_ok=True)
    subset.save_font(font, out, opts)
    print(name, 'chars', len(chars), 'not in the font (fall back to a system font):', ''.join(missing) or 'none', 'size', os.path.getsize(out))
rare = {c for c in chars if ord(c) >= 0x20000}
build(ttf, chars - rare, 'tw-kai-subset.woff2')
extb = ttf.replace('TW-Kai-98_1', 'TW-Kai-Ext-B-98_1')
if rare and os.path.exists(extb): build(extb, rare, 'tw-kai-extb-subset.woff2')
elif rare: print('RARE CHARACTERS WITHOUT A FONT:', ''.join(sorted(rare)))
# Browsers keep a font file for a while (GitHub Pages: 10 minutes), so a new chapter could be shown with the
# old font and its new characters would be blank. Stamp each font's URL in index.html with a hash of its contents.
page = os.path.join(site, 'index.html')
html = open(page, encoding='utf-8').read()
for name in ('tw-kai-subset.woff2', 'tw-kai-extb-subset.woff2'):
    v = hashlib.sha256(open(os.path.join(site, 'fonts', name), 'rb').read()).hexdigest()[:10]
    html, n = re.subn(r'url\("fonts/%s(\?v=[0-9a-f]*)?"\)' % re.escape(name), 'url("fonts/%s?v=%s")' % (name, v), html)
    assert n == 1, 'font URL not found in index.html: ' + name
    print('index.html ->', name + '?v=' + v)
open(page, 'w', encoding='utf-8').write(html)

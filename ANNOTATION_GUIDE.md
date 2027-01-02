# 古文 Reader — Annotation Guide

Background, sources and how to take the project over: [HANDOFF.md](HANDOFF.md). Where it stands, what comes next and ideas for later: [ROADMAP.md](ROADMAP.md).

This file is the single source of truth for every chapter in the reader. Read it, and the existing chapter JSON, before adding anything. When Chris gives feedback that should apply from now on, update this guide in the same change.

Reader: Chris reads modern Traditional Chinese at about C1 (NTU, Taiwan conventions), is a Taoist, and is intermediate in classical Chinese. Accuracy has to come from the process below, not depend on Chris checking it.

**Everything Chris has asked for so far** (details in the sections named):
- Classical text with Taiwan zhuyin (教育部 readings) to the right of each character; pinyin above, derived from the verified zhuyin; 標音 switches 注 / 拼 / 關 (§4, §4a, §9).
- Sidebar per sentence: 原文 (bottom sheet only; hidden when the panel is at the side, §9), 白話, English, 字詞 (Chinese gloss + English definition and usage, example quotes not translated), 爭議 (Chinese + full English), 注疏 (Chinese + full English) (§5, §6).
- Every loan character (通假字) is labelled the same way, read as the word meant, and explained in detail in 字詞; the classical text itself is never changed (Chris, 2026-12-28) (§5a).
- Later well-known readings, premodern and modern, are included and credited by name; no unnamed 「後世有學者」 (Chris, 2026-12-28) (§3a, §6).
- One English translation, written fresh; never copy modern translations (§3, §5).
- General dictionary card (字卡) for every character on double-click (mouse) or a single tap (phone and tablet), in the main text and the sidebar 原文; on phone and tablet a sentence is chosen by pressing and holding it (§9 has the exact rules; the card never covers the character): all readings and senses from the 教育部 dictionary with English, not tied to the passage (§9, §10).
- Sidebar 複製 (copies the classical sentence with punctuation, no zhuyin) and 繁/简 (sidebar only; the main text always stays Traditional) (§9).
- Pinned sentence shows only a quiet outline, no 已固定 label. No filler or hint text anywhere in the UI (§9).
- Mobile: the panel is a bottom sheet whose border never gets cut off; content scrolls inside it; a bar with a three-line handle at the top drags to resize it and closes it on a tap (§9).
- Keep explanations to Chris short; never ask them to run code. One chapter per thread, sources processed by scripts, annotation and review by subagents (§8).

## 1. Files

```
index.html                 the reader (do not edit to add a chapter)
fonts/tw-kai-subset.woff2  TW-Kai (全字庫正楷體) subset to the characters in use; REGENERATE with every chapter (§8 step 7)
chapters/index.json        manifest: {"books": [...]}, 老子 first, then 莊子; 莊子 lists all seven Inner Chapters ("file": null = not added yet, shown greyed); 老子: §11
chapters/laozi-NN.json     老子・德道經, one file per chapter, NN = the familiar chapter number (§11)
chapters/0N-<id>.json      one data file per chapter
lib/opencc-t2cn.js         OpenCC converter (opencc-js 1.4.2, MIT; dictionaries Apache-2.0) for the sidebar 繁/简 switch; loaded only when 简 is chosen
chapters/dict.json         字卡: one general dictionary card per character used in any chapter (shared by all chapters)
ANNOTATION_GUIDE.md        this guide
ROADMAP.md                 state of the project, next steps, ideas; keep it up to date
src/                       authoring source and scripts (NOT loaded by the page; see "Self-contained rule" below)
  01-xiaoyaoyou.txt        authoring source of chapter 1, the format model (0N-<id>.txt for later chapters; 02-qiwulun.txt added 2026-12-02, 03-yangshengzhu.txt and 04-renjianshi.txt added 2026-12-24)
  01-xiaoyaoyou.han.txt    bare Han characters of chapter 1, for the source check
  meta-01.json             chapter metadata (title, sources line); meta-0N.json for later chapters
  build.py  pinyin.py  check_pinyin.py   .txt -> chapter JSON, zhuyin->pinyin, independent pinyin check
  check_zhuyin.py          lists every (character, zhuyin) pair that is not a 教育部 reading (§4)
  check_loans.py           checks the 通假 labels, lists possible misses; --table prints every pair (§5a)
  sc_chars.js              lists the simplified characters the 简 sidebar can show (feeds subset_font.py; run first)
  subset_font.py           rebuilds fonts/tw-kai-subset.woff2 (usage in its header)
  later/find.py  later/check_patch.py  later/apply.py  later/evidence.json   later readings: search the commentaries, verify and apply patches, and the source of every attribution (§3a)
  laozi-batch/             briefs, layout test and example scripts for a 老子 batch (§12)
  dict/build_dict.py  dict/dict-en.json  builds chapters/dict.json; the English for every card sense
```

**Self-contained rule (standing).** The repository must stay usable without the original project folder, by any AI tool. With every chapter, commit to the repository: the chapter's authoring `src/0N-<id>.txt`, its `.han.txt` and `meta-0N.json`, the updated `src/dict/dict-en.json`, and any script that is new or changed. Never leave the only copy of a script or source in a project folder. Do NOT commit `__pycache__` or the unpacked dictionary (`dict-revised.json`, over GitHub's size limit; its `.xz` is in `sources/dictionary/`). The page never loads `src/` or `sources/`.

**Raw sources (Chris, 2026-12-29).** With every chapter, commit every fetched file under `sources/` and add its terms to `CREDITS.md`. Remove modern editors' collation notes and prefaces from any digital edition before committing it (copyright). Never commit a modern translation or commentary. A source whose terms forbid republishing is not committed: tell Chris.

**Where the app lives (since 2026-12-29).** GitHub repository `carsonbetta11/guwen-reader`, branch `main`; GitHub Pages serves it at https://carsonbetta11.github.io/guwen-reader/. "Publish" means commit and push to `main` (the repository root is the site, plus this guide and `src/`), wait for the Pages build, then check the live page. The old claude.ai artifact is a frozen copy from before the move: do not add chapters to it. The repository is public and is meant as a gift to Taoists and Chinese learners. It holds everything, raw sources included (under `sources/`, left out of the website by `_config.yml`); never commit anything personal.

**Working from the repository alone.** Clone it. The scripts expect a `site/` folder beside `src/`, so in a scratch folder copy `index.html`, `chapters/`, `fonts/` and `lib/` into `site/` and `src/` into `src/`, run `python3 -I src/build.py` etc. as in §8, then copy the results back into the clone and push. `chapters/index.json` keeps its order lists on one line each: insert new entries as text instead of rewriting the file with a JSON tool.

To add a chapter: write `chapters/0N-<id>.json`, set its `"file"` in `chapters/index.json`, rebuild `chapters/dict.json` (§10) so every new character has a card, and publish all three files. Chapter ids: xiaoyaoyou, qiwulun, yangshengzhu, renjianshi, dechongfu, dazongshi, yingdiwang.

The authoring source and build scripts are in the repository under `src/` (`01-xiaoyaoyou.txt`, `build.py`, `meta-01.json`; the card builder is in `src/dict/`). The block format is described at the top of the .txt file (`N: term|zhuyin|gloss|gloss_en`, `CE:` for the commentary English). `build.py` turns it into the JSON, checks that every note has English and every `C:` has a `CE:`, checks that every Han character has exactly one zhuyin syllable, that each syllable is well formed, that 字詞 zhuyin agrees with the text, and writes `<name>.han.txt` (the bare Han characters) for the source check. 

## 2. Schema

Chapter file:

```json
{
 "id": "xiaoyaoyou", "order": 1, "section": "內篇",
 "title": "逍遙遊", "title_full": "逍遙遊第一", "title_en": "Roaming at Ease",
 "source": {"text": "…", "commentary": "…", "zhuyin": "…", "fetched": "YYYY-MM-DD"},
 "paragraph_count": 7,
 "sentences": [ … ]
}
```

Sentence:

| field | type | notes |
|---|---|---|
| `id` | string | `<chapter id>-NNN`, numbered from 001 in reading order |
| `paragraph` | int | 1-based paragraph of the received text |
| `text` | string | the sentence with modern punctuation |
| `chars` | array of `{c, zhuyin, pinyin}` | every character of `text` in order, punctuation included; punctuation has `"zhuyin": ""` and `"pinyin": ""`. `pinyin` is generated by build.py (§4a); never write it by hand |
| `baihua` | string | modern Traditional Chinese rendering |
| `english` | string | English translation |
| `notes` | array of `{term, zhuyin, pinyin, gloss, gloss_en}` | 字詞; `zhuyin` is space-separated syllables, one per Han character of `term`; `pinyin` is generated from it, one syllable per character, space-separated; `gloss_en` (required) is an English definition plus a short usage note (§5) |
| `disputed` | boolean | true only under the rule in §6 |
| `disputed_note` | string | "" when not disputed; paragraphs are separated by `\n` (§6) |
| `disputed_note_en` | string, required when disputed | English translation of the whole 爭議 note (§5), with the same number of paragraphs |
| `commentary` | string, optional | 注疏 note |
| `commentary_en` | string, required when `commentary` is present | English translation of the whole 注疏 note, quotations included (§5) |
| `slip` | object, optional | `{"baihua": [[start, length]], "english": …}`: the words that follow a corrected scribal slip (§11). `build.py` makes it from {…} in `B:` and `E:`; never write it by hand |
| `textual_note`, `textual_note_en` | strings, optional, both or neither | 校字, 老子 only (§11): a reading settled on the silk photograph; shown small at the very end of the panel |

Zhuyin syllable format: initials/medials/finals, then the tone mark; first tone has no mark; light tone puts `˙` first (`˙ㄗ`). Example: `ㄒㄩㄝˊ`, `ㄓ`, `ㄕㄨㄛˋ`.

## 3. Text and sources

- Fetch, never type from memory. ctext.org blocks automated access (it shows an anti-scraping notice; respect it and do not work around it). Use 維基文庫 raw wikitext through the browser: `https://zh.wikisource.org/w/index.php?title=<page>&action=raw`. The cloud container cannot reach 維基文庫 (proxy 403), and neither can the linked computer's shell; browser-pane downloads do not land in ~/Downloads. What works (齊物論, 2026-12-02): open any zh.wikisource.org page in the built-in browser, `fetch()` the raw pages in page JavaScript into one object, print their SHA-256 in a first call, then return `JSON.stringify(obj)` in a second call: the result is too large for the chat, so the tool saves it to a file, which a script decodes into the source files and checks against the hashes. Nothing passes through the conversation.
  - Update 2026-12-24 (養生主): zh.wikisource.org is now on the container's allowed hosts, so plain `curl` works and no browser is needed. Wikimedia rate-limits it (HTTP 429): use a descriptive generic User-Agent, one request at a time, and honour `retry-after`. The raw wikitext of the 釋文 page is only a page-transclusion stub, so fetch the rendered page once (`/wiki/經典釋文_(四庫全書本)/卷26`) and cut out the chapter by its title, instead of asking for the scan pages one by one.
  - Base text: `莊子/<篇名>` (e.g. `莊子/齊物論`). Where it has `{{另|A|B}}`, take A (the main reading) and mention B in 字詞 when it matters. Exception: when A is plainly a slip and both 註疏 and 釋文 have B, take B and say so in the chapter `source` note (人間世: 釆色→采色, 秋柏桑→楸柏桑).
  - Collation text and commentary: `南華真經註疏/卷N` (郭象注 + 成玄英疏, with the 經文 between them). 卷一 = 逍遙遊, 卷二–卷三 = 齊物論, 卷四 = 養生主, 卷五 = 人間世 (the whole chapter), 卷六 = 德充符 (begins there); check which 卷 holds each later chapter.
  - 釋文: `經典釋文 (四庫全書本)/卷26` (莊子音義上, covers the Inner Chapters). `{{SK notes|…}}` holds the glosses.
  - 《莊子集釋》 on 維基文庫 is incomplete (only the first page of 卷一上), so it cannot serve as the base.
- Character check: strip everything but Han characters from the fetched base text, apply the normalization below, and compare with the chapter's `.han.txt`. They must be identical. Then diff against the 註疏 經文 and list the differences (variants, typos) in the chapter `source` note or in 字詞.
- Normalization to Taiwan standard forms (orthographic only, never a different word): 爲→為, 无→無, 衆→眾, 旣→既, 翺→翱, 眞→真, 僞→偽, 啓→啟, 鼔→鼓 (the last four added with 齊物論), 遟→遲 (added with 養生主), 衞→衛, 愼→慎, 顚→顛, 胷→胸, 讁→謫 (added with 人間世). Add to this list only for pure variant forms, and record each addition here. Keep variant characters that the dictionary treats as separate entries (湌, 穅, 鍾; in 齊物論 also 鬭, 牀, 猨, 鰌, 园) and explain them in 字詞; variants whose entry only says 「X」的異體字 get the standard form's card through `VAR` in build_dict.py (人間世 added 迹→跡, 蜋→螂, 柤→楂, 暤→皞, 咶→舐).
- Punctuation follows the base text, except where we follow 郭象/成玄英's sentence division in a disputed passage; say so in the disputed note.
- Copyright: classical text and pre-modern commentary are public domain. Never copy or closely paraphrase modern translations or commentaries (Watson, Ziporyn, Mair, Graham, 陳鼓應, etc.). The reviewer also flags English that lands close to a well-known translation's wording, famous lines especially; reword it. Write 白話 and English fresh, and do not reuse a well-known translator's chapter title (逍遙遊 is "Roaming at Ease" here, not Watson's title).

## 3a. Later readings (Chris, 2026-12-28)

Chris wants no avoidable blind spot: well-known readings after 成玄英/陸德明, from Song to modern, are included and **credited by name**. This replaces the old rule that hid them behind 「後世有學者」.

- **Premodern sources to fetch for each chapter** (public domain, quote verbatim): 郭慶藩《莊子集釋》 (郭注, 成疏, 釋文, and after ◎ 盧文弨, 王念孫, 俞樾, 李楨, 郭嵩燾 = 「家世父」) and 王先謙《莊子集解》 (also 宣穎 = 「宣云」, 王夫之, 蘇輿, 姚鼐), complete as HTML in the GitHub repositories `Ancient-China-Books/zhuangzijishi` and `zhuangzijijie`; 羅勉道《南華真經循本》, 憨山德清《莊子內篇註》 and 吳澄 in `kanripo/KR5c0135`, `KR6s0075`, `KR5c0134`; on 維基文庫 林希逸 `南華真經口義/N`, 焦竑 `莊子翼/卷N`, 王念孫 `讀書雜志餘編/上`, 褚伯秀 `南華真經義海纂微 (四庫全書本)/卷NNN` (quotes 呂惠卿, 林疑獨, 陳祥道, 陳景元 = 碧虛, 趙以夫 = 虛齋, 劉槩, 吳儔 …) and 王雱 `南華真經新傳 (四庫全書本)/卷NN`. 德充符 begins at 義海 卷011, 口義 7, 莊子翼 卷二, 循本 006. The cleaned text for chapters 1 to 4 is in `sources/commentaries/`; 郭慶藩 and 王先謙 for every chapter are in `sources/collections/`. ctext.org's API needs a login; do not work around it.
- **Modern scholars** (王叔岷, 聞一多, 朱桂曜, 章太炎, 錢穆, 勞思光, 陳鼓應, Graham …; do not build the range around any one of them): name one only when a page actually opened says this scholar holds this reading (theses and journal PDFs from Taiwan work well through web search). Never from memory or a search snippet. Describe the reading in our own words, never quote or closely paraphrase their translation. Anonymous online editions are not named.
- **If the holder cannot be found**, keep the reading and write 「後世另有一說（本書未能查得出處）」. Do not guess. So far: 齊物論 075 (庸也者用也 as a stray gloss), 人間世 044 (毒 = 竇).
- **"Earliest" and "mainstream today"** need evidence of their own; otherwise 「在本書查過的書裡最早」 or nothing.
- In the compilations check who is speaking before crediting anyone. 羅勉道 is always 「宋末元初羅勉道」 (Luo Miandao, late Song to early Yuan).
- **Where it goes:** a later reading that changes what the sentence says goes into 爭議 (early commentators first, then later ones in time order, one short exact quotation for the main holder); one that changes only a word's nuance goes into that word's 字詞. 白話 and English still follow 郭象/成玄英, and the 爭議 note says so.
- **Process:** write patches (see `src/later/check_patch.py` for the format), run it (every quotation must be found in its file), have an independent Opus reviewer re-open the sources, then `src/later/apply.py` and `build.py`. `src/later/evidence.json` records the source of every attribution; add to it with each chapter.

## 4. Zhuyin conventions

- Standard: 教育部《重編國語辭典修訂本》. Check readings through the 萌典 API in the browser: `https://www.moedict.tw/uni/<字或詞>` returns JSON with `heteronyms[].bopomofo` and definitions; the dictionary often quotes the very line of 莊子, which settles the contextual reading.
- After annotating, run every (character, zhuyin) pair against the dictionary (`python3 -I src/check_zhuyin.py <dict-revised.json> chapters/0N-<id>.json`): each zhuyin must be one of that character's listed readings. Exceptions must be deliberate and explained in 字詞 (逍遙遊 has three: 淖ㄔㄨㄛˋ, 湌ㄘㄢ, 穅ㄎㄤ).
- Dictionary tones (本調). No tone sandhi: 不 is always ㄅㄨˋ, 一 is always ㄧ.
- 破音字: use the reading the context needs, and name it in 字詞 with "讀X，不讀Y" when a modern reader would get it wrong. Recurring cases:

| 字 | reading | when |
|---|---|---|
| 知 | ㄓˋ | = 智 (小知、大知、知效一官、夫知) |
| 為 | ㄨㄟˊ / ㄨㄟˋ | ㄨㄟˊ do, be, become, sentence-final 為; ㄨㄟˋ for, because, for the sake of |
| 夫 | ㄈㄨˊ / ㄈㄨ | ㄈㄨˊ initial or final particle; ㄈㄨ in 夫子, 丈夫 |
| 說 | ㄕㄨㄟˋ / ㄩㄝˋ | persuade / = 悅 |
| 數數 | ㄕㄨㄛˋ ㄕㄨㄛˋ | eager, urgent |
| 惡乎 | ㄨ ㄏㄨ | how, on what |
| 邪 | ㄧㄝˊ | final question particle (= 耶) |
| 與 | ㄩˋ / ㄩˇ / ㄩˊ | take part / give, and / final particle |
| 石 | ㄉㄢˋ | unit of capacity |
| 將 | ㄐㄧㄤˋ | to command troops |
| 難 | ㄋㄢˋ | calamity, war |
| 有 | ㄧㄡˋ | = 又 between tens and units (旬有五日) |
| 女 | ㄋㄩˇ / ㄖㄨˇ | woman / = 汝 |
| 喪 | ㄙㄤˋ | lose |
| 中 | ㄓㄨㄥˋ | hit, fit (不中繩墨) |
| 龜 | ㄐㄩㄣ | chapped (= 皸) |
| 盛 | ㄔㄥˊ | to hold, contain |
| 予 | ㄩˊ | I, me |
| 射 | ㄧㄝˋ | in 姑射 |

- When 釋文 gives a classical reading that modern Taiwan usage does not keep (上 時掌反, 觀 古亂反, 瓠 戶郭反), follow 教育部 and mention the 釋文 reading in 字詞. When a character is used for another (通假) and the dictionary only lists the borrowed character's reading, read it as the intended character if 釋文 supports that, and explain (淖約 = 綽約 ㄔㄨㄛˋ ㄩㄝ).
- If a disputed reading changes the pronunciation, the zhuyin follows the reading the 白話 follows, and the disputed note gives the other pronunciation.

## 4a. Pinyin

- Pinyin (Hanyu Pinyin with tone marks, e.g. zhào; light tone unmarked) is derived mechanically from the verified zhuyin by `src/pinyin.py` (`zy2py`), called from `build.py` and `build_dict.py`. Never derive it from the characters: the zhuyin already fixes the 破音字 reading, so the pinyin follows it automatically.
- After building, run the independent check `python3 -I src/check_pinyin.py <dict-revised.json> site/chapters`: it compares every syllable (text, 字詞, cards) with the pinyin the 教育部 dictionary lists for the same character and zhuyin. It must report 0 mismatches. Readings the dictionary does not list (variant characters, 釋文 readings) are printed as UNLISTED: check each by hand against a character with the same zhuyin. 逍遙遊: 2632 matched, 0 mismatches, 8 unlisted (湌 cān, 淖 chuò, 穅 kāng; all confirmed). After 齊物論 (both chapters and all cards): 7021 matched, 0 mismatches, 43 unlisted, all the known exceptions.

## 5. Writing style

Sentences: follow the 註疏's lemma divisions (the stretch of text 郭象 or 成玄英 comment on) where sensible. Split anything over about 45 characters at a natural pause; merge very short pieces. Paragraphs follow the base text.

**白話** — modern Taiwan Traditional Chinese (Taiwan vocabulary and punctuation 「」『』). Faithful first, then natural: keep every image and the order of ideas; add only the words a modern sentence needs, and put clarifying additions in （）only when unavoidable. Do not modernize the imagery away, and do not add images that are not in the text. Pitch it for a strong modern reader new to 文言.

**English** — one clear modern translation that keeps the imagery and the rhythm where possible. Do not flatten into paraphrase or add interpretation. Names in pinyin without tones (Kun, Peng, Liezi, Song Rongzi, Huizi). Use "li" untranslated. British or American spelling is fine but stay consistent within a chapter (逍遙遊 uses "colour", "honour", "traveller").

**字詞** — for a learner of classical Chinese. Cover: classical meanings that differ from modern ones (怒 = 奮發, 去 = 離開, 果然 = 飽貌, 文章 = 花紋), 通假字 (label and full explanation: §5a), special readings (§4), function words when they carry grammar (之 between subject and predicate, 者…也, 莫之夭閼 inversion, 奚以), names, places, allusions. Each gloss: plain modern meaning first, a short English gloss in （）only when it helps, then the evidence (釋文 / 郭 / 成 / 李頤 / 司馬彪 / 教育部). Quote the commentaries briefly and exactly as fetched. At most eight notes per sentence, 通假 notes not counted (one or two is fine for a simple line); none for words a C1 modern reader already knows.

**注疏** (`commentary`) — optional; only when 郭象 or 成玄英 says something that changes or deepens the reading. One or two sentences: a short exact quotation in 「」 plus a plain explanation. Never invent or paraphrase commentary as if quoted.

**注疏 English** (`commentary_en`, added at Chris's request: the commentary can be too academic even in 白話) — translate the whole note: render the quoted 郭象/成玄英 words in "double quotes" as a faithful plain-English translation (keep "…" where the Chinese has ……), then the explanation. Name them Guo Xiang and Cheng Xuanying (Cheng on second mention), the 釋文 "the Shiwen". Keep the key terms consistent with the English translation of the text (逍遙 = "at ease / roaming at ease", 無待 = "depending on nothing").

**爭議 English** (`disputed_note_en`, required for every disputed sentence; Chris asked for it because the disputes are what they most want to understand and where their Mandarin is weakest) — translate the whole note, clearly and completely: every reading, who holds it, the quoted words of each commentator in "double quotes" (faithful plain English), any textual variant, and which reading this book follows. Name commentators in pinyin (Guo Xiang, Cheng Xuanying, Sima Biao, Li Yi, Cui Zhuan, Xiang Xiu, Zhi Dun, Emperor Jianwen of Liang / Emperor Jianwen) and the 釋文 "the Shiwen"; give later scholars their pinyin name and era (Lin Xiyi (Song), Hanshan Deqing (Ming), Wang Xianqian (Qing), the modern scholar Wang Shumin). When a character or term is the point of the dispute, keep it in Chinese with a gloss. In the authoring .txt these are the `DE:` lines after the `D:` lines, one for each paragraph (§6).

**字詞 English** (`gloss_en`, required for every note) — an English definition first, then, when it helps, "Usage:" and one short note on grammar, reading or idiom (e.g. "Usage: in a negative sentence the pronoun 之 moves before the verb"). Do NOT translate the quoted example sentences or the commentary quotations inside the Chinese gloss; Chris asked for definitions and usage only. Do not repeat the Chinese gloss word for word; one or two short sentences.

## 5a. Loan characters: 通假字 (Chris, 2026-12-28)

Chris learned how often 莊子 writes one character for another and wants each case caught, clearly labelled and explained in depth in 字詞. The text (`T:`) keeps the character as transmitted; zhuyin and pinyin give the reading of the word meant.

**Four labels, exact shape** (kind, full-width colon, character, space, →, space, character, 。) at the very start of the gloss:

| label | English | when |
|---|---|---|
| `通假：蚤 → 早。` | `Loan character: 蚤 → 早.` | borrowed for its sound; its own meaning has nothing to do with the word meant (矢→屎, 齊→臍, 惡→烏) |
| `古今字：景 → 影。` | `Older form: 景 → 影.` | the later character split off from the earlier one to carry one of its own related senses (知→智, 反→返, 見→現, 冥→溟) |
| `異體字：迹 → 跡。` | `Variant form: 迹 → 跡.` | the same word, spelled differently |
| `或通假：培 → 馮。` | `Possible loan: 培 → 馮.` | a loan only some commentators see, or one that competes with reading the character as written: say who holds it and which reading this book follows |

Decide 通假 or 古今字 by whether the SENSE is related, not by whether the shapes are. Two loans in one term: two labels in a row.

**Do not label** (the 2026-12-28 review removed a dozen of these): an ordinary or extended sense (垂 "edge", 卷 "bent"); a plain gloss (司馬彪 「猶察察也」); a textual variant (本又作X) nobody treats as the same word; tone-change readings of the same word (王 ㄨㄤˋ to rule, 惡 ㄨˋ to hate); 若 "you", 予 "I", 奚 "what". Never write 「通」 or 「＝」 loosely in a gloss: use a label, or say why it is not a loan.

**Every occurrence is labelled**, function words included (邪→耶, 與→歟, 女→汝, 惡→烏, 而→爾 "you", 無→毋 "do not", 已→矣) but only where the context truly has that word. First occurrence in a chapter: full note. Later ones: label and meaning.

**Full note, in this order:** label; meaning in plain modern Chinese; the reading if unusual (「讀ㄧㄥˇ，不讀ㄐㄧㄥˇ」); why the one can stand for the other (same phonetic component, same or near sound; for 古今字, what the first character meant and how the later one split off), stated only as far as it is certain, with no invented Old Chinese; the evidence, quoted exactly (釋文 音X, 郭, 成, 王念孫 「讀為」, 俞樾, 郭慶藩, 教育部 通「X」), and if no source names the target character, say so. `gloss_en`: label, definition, "Usage:" with the point of the borrowing.

**On the 字卡 (Chris, 2026-12-30).** The labels also drive the character card (§9): `build.py` puts each label on the characters it covers (`lo` in the chapter JSON). It covers every occurrence in the sentence with the reading the note gives. Where only some of those are the loan, add `LN: 以=1` (or `LN: 而=2`) to the sentence block, counting that character's occurrences from 1. So the note's term and zhuyin must be right, and after adding a chapter the cards are rebuilt (§10) so the word meant has one.

**Where to look:** 釋文 「音X」 and 「本亦作X」; the ◎ notes of 王念孫, 俞樾, 李楨, 郭嵩燾 and 郭慶藩 in 《莊子集釋》 (讀為, 借字, 假借, 古字通); 教育部 `link` fields 通「X」/同「X」. Compare the 白話 and English with the note: they must follow the reading the note says the book follows (the review found three that did not).

**Reading:** the word meant (嚮→響 ㄒㄧㄤˇ, 清→凊 ㄐㄧㄥˋ), under the rule in §4. For 或通假 keep the reading the 白話 follows and give the other in the note.

**Check:** `python3 -I src/check_loans.py site/chapters` must report 0 problems; look by hand at the unlabelled occurrences it lists. Counts after this pass (labels): 逍遙遊 58, 齊物論 130, 養生主 24, 人間世 97; 309 in all (通假 134, 或通假 97, 古今字 40, 異體字 38).

**No "we" in the notes (Chris, 2027-01-01).** No "we", "our" or "us" for the editor, and no 我們, in any note of either book (爭議, 字詞, 注疏, 校字). Chris has not reviewed everything and does not want to stake a claim. Write "This book follows Guo Xiang", "The 白話 here follows …", 本書, or a neutral phrase. A suggestion that no commentator makes is still marked as this book's own, and worded no more firmly than the evidence allows. Quotations, commentators speaking, translations and dictionary senses of 我 are not affected.

## 6. When a sentence is "disputed"

Mark `disputed: true` only when the traditional commentaries (郭象, 成玄英, the readings 陸德明 collects in 釋文: 司馬彪, 崔譔, 向秀, 李頤, 簡文帝, 支遁 …) or the textual tradition genuinely disagree about meaning, sentence division, identity of a referent, or the wording of the text, in a way that changes what the sentence says. Do not mark sentences that are merely hard, or where commentators only add detail that does not conflict.

Since 2026-12-28 a sentence is also disputed when an influential later reading (§3a) changes what it says, even if the early commentators agree among themselves; the note then says plainly that the split is early against later.

The disputed note (`D:`/`DE:`), rule by Chris, 2026-12-31, for both books. The disputes matter most to them, and a solid block of text gets skipped.

- **Paragraphs.** First the question at issue, in one or two sentences. Then one paragraph for each view: who holds it, in what words, on what evidence; early first. Last, the reading this book follows and why, in a sentence or two. If the sentence has two or three separate questions, the first paragraph names them, and each is taken up in turn (「先說「施」。」「再說「介」。」, "First, 施." "Next, 介."). A note of only two or three sentences may stay one paragraph. No headings, bullets, numbers or filler.
- **In the file** each paragraph is its own `D:` line; the `DE:` lines follow in the same number and order, and `build.py` stops if the numbers differ. In the JSON the paragraphs are joined with a line break.
- **Neutral.** Each view is put as fairly and as strongly as its own holders would put it, with its best evidence, and evidence that cuts both ways is said to decide nothing. No word argues for the book's reading or belittles another (not 「其實」, 「勉強」, "merely", "of course", "the better reading"). The book's choice and its reason stand only in the last paragraph, worded as a choice (「本書依…，因為…」, "This book follows …, because …"). Difficulties of a view belong with that view, and the chosen one gets them too. In 莊子 the default is to follow 郭象 and 成玄英 (§3), so where the book simply does that, naming them is enough; any other choice needs its reason.
- **Credits and length.** Name who says what, one by one. No view goes in or out without a source, and quotations are word for word. Usually at most about 400 characters of Chinese; clear and complete comes before short. Later readings are credited by name under §3a; never name anyone from memory.
- **When reworking a note**, a separate reviewer compares old and new for claims lost, added or changed. Quotations must be the same set before and after.

逍遙遊 has 13 disputed sentences (of 80): 海運; 六月息; 之二蟲又何知; 湯之問棘也是已; 六氣之辯 (also 崔本作和); 至人無己…聖人無名; 子治天下 (郭象 vs. the surface text on 堯 and 許由); 偃鼠 (李頤 鼷鼠 vs. 成疏 「形大小如牛」); 猶時女也; 世蘄乎亂; 往見四子; 何不慮以為大樽; 以候敖者. Hard but not disputed, so only explained in 字詞: 摶/搏, 培風 (and 背 division), 歸休乎君 division, 徵 (信/成), 猶然, 狂 (李頤 讀誑), the extra clause after 鍾鼓之聲 in 崔/向/司馬 editions.

齊物論 has 23 disputed sentences (of 176): 大塊; 畏隹; 大言炎炎 (李頤 淡); 已信/己信; 真君 (遞相為君臣); 其我獨芒; 成心 (郭 neutral vs 成疏 偏執); 今日適越而昔至; 莫若以明 (book follows 郭 反覆相明, "using clarity"); 指/馬; 謂之道 division; 天均 (成疏 自然均平 followed; 崔譔 potter's wheel in the note); 昭文鼓琴, 枝策, 據梧; 以異於彼 division (郭象); 滑疑之耀; 有倫有義 (崔本 論/議); 大廉不嗛; 夫子 (= 長梧子, 向秀/成疏); 丘 and 黃帝/皇帝; 君乎牧乎 (崔本 跂乎); 化聲之相待 (possibly misplaced lines); 振於無竟; 蛇蚹蜩翼. Zhuyin exceptions (no 教育部 reading, explained in 字詞): 翏 枅 譹 慹 薾(=苶) 憰 䐇 涽, and the variants 园 牀 猨 鰌 鬭 read as 圓 床 猿 鰍 鬥. 誰 is ㄕㄟˊ throughout.

養生主 has 14 disputed sentences (of 36): 為善無近名 (郭 keep clear vs. 成 never fail to come near); 庖丁 (name vs. kitchen labourer); 進乎技 (go beyond vs. present to the lord); 技經肯綮; 割也 (崔 still cuts); 硎 (崔本 形); 天之生是使獨 (foot cut off by fate vs. later scholars' born one-footed); 樊 (崔 garden); 神雖王，不善也 (郭/成 unaware that it is good vs. later scholars' caged bird); 其人 (成 the mourners vs. later scholars' 老聃); 彼其所以會之 (郭 faults 老聃 vs. 成 faults the crowd); 遁天倍情 (成 rebuts 郭 by name; 倍 = 加 or 背); 帝之縣解 (崔 death as the release); 指窮於為薪 (指 fingers vs. later scholars' 脂; 不知其盡 follows 郭). Explained only in 字詞: 督 (後世 督脈), 殆, 官知 (知/智), 奏刀, 介, 有與. Zhuyin exception: 嚮 ㄒㄧㄤˇ (= 響, 釋文 許丈反; the dictionary lists only ㄒㄧㄤˋ). The 註疏 transcription has OCR typos (問 for 間, 拾 for 捨): quote around them.

人間世 has 28 disputed sentences (of 141): 衛君 (司馬彪/成 莊公 vs. 陸德明 出公); 若蕉; 盡行 (郭 vs. 成) and 相軋/札; 惡有其美 (崔本 育); 若唯無詔 (division; 崔本 詻); 其言雖教 division; 太多政，法而不諜; 暤天; 未始得使 division; 無門無毒; 絕迹易無 division; 執粗而不臧; 易施; 美成/惡成; 此其難者 (郭 hard vs. 成 not hard); 嬰兒/町畦; 僕緣; 蔽牛/蔽數千牛; 幾死之散人 division; 隱將庇 division (follows 郭/成, not the base punctuation); 狙猴之杙; 高名之麗; 會撮; 鼓筴播精; 何如德之衰; 寘/避 (book keeps 寘); 迷陽; 郤曲. Explained only in 字詞 or 注疏: 其用兵不止, 碎胸毀首 (成: the man is hurt), 彼亦直寄焉 (郭/成 agree against a later reading). 惡成 is ㄨˋ (郭/成), not ㄜˋ. Zhuyin exceptions: 咶 ㄕˋ, 柤 ㄓㄚ, 繲 ㄐㄧㄝˋ, 茀 ㄈㄨˊ, 暤 ㄏㄠˋ, 蜄 ㄕㄣˋ (= 蜃), 蜋 ㄌㄤˊ, 清 ㄐㄧㄥˋ (= 凊), and the variants 迹 鬭; 茀 and 繲 have no card (no 教育部 entry).

After the later readings were added (2026-12-28) the counts are: 逍遙遊 15, 齊物論 50, 養生主 16, 人間世 49. The lists above are the ones disputed among the early commentators; newly marked because of later readings are 逍遙遊 033, 062; 齊物論 004, 015, 016, 029, 030, 031, 057, 058, 068, 071, 074, 075, 077, 080, 096, 098, 102, 108, 112, 116, 122, 141, 142, 144, 163, 170, 176; 養生主 005, 018; 人間世 004, 019, 021, 022, 024, 026, 040, 043, 047, 048, 054, 071, 072, 081, 083, 089, 111, 112, 113, 133, 136. Where the lists above say "later scholars'", the names are now in the notes.

When the alternative reading is not in 郭象, 成玄英 or 釋文 (as with 六月息 = wind, 二蟲 = 蜩與鳩), credit it under §3a and say that the pre-Tang commentators agree among themselves.

## 7. Examples (finished sentences from 逍遙遊)

Abridged where marked "…"; the full records are in `chapters/01-xiaoyaoyou.json`.

A plain sentence with a special reading:

```json
{"id":"xiaoyaoyou-018","paragraph":2,"text":"小知不及大知，小年不及大年。",
 "chars":[{"c":"小","zhuyin":"ㄒㄧㄠˇ"},{"c":"知","zhuyin":"ㄓˋ"},{"c":"不","zhuyin":"ㄅㄨˋ"},{"c":"及","zhuyin":"ㄐㄧˊ"},{"c":"大","zhuyin":"ㄉㄚˋ"},{"c":"知","zhuyin":"ㄓˋ"},{"c":"，","zhuyin":""},"…"],
 "baihua":"小智慧比不上大智慧，短壽比不上長壽。",
 "english":"Small wisdom cannot reach great wisdom; a short life cannot reach a long one.",
 "notes":[{"term":"知","zhuyin":"ㄓˋ","gloss":"通「智」，智慧，讀ㄓˋ。《釋文》：「小知，音智，本亦作智。下大知……放此。」這是本篇最重要的破音字之一。","gloss_en":"Wisdom (= 智), read ㄓˋ. Usage: one of the chapter's most important characters with two readings."},
          {"term":"及","zhuyin":"ㄐㄧˊ","gloss":"趕上、比得上。","gloss_en":"To reach, equal."},
          {"term":"年","zhuyin":"ㄋㄧㄢˊ","gloss":"壽命。","gloss_en":"Lifespan."}],
 "disputed":false,"disputed_note":"",
 "commentary":"郭象：「物各有性，性各有極，皆如年知，豈跂尚之所及哉！」智與壽都有定分，不是踮起腳就追得上的。",
 "commentary_en":"Guo Xiang: \"Each thing has its nature and each nature its limit, like lifespan and wisdom; how could standing on tiptoe reach them!\" Wisdom and lifespan are fixed portions; you cannot catch up by straining."}
```

A grammar-heavy sentence:

```json
{"id":"xiaoyaoyou-014","text":"而後乃今培風，背負青天，而莫之夭閼者，而後乃今將圖南。",
 "baihua":"這樣以後才能憑著厚積的風；背上是青天，再也沒有什麼能阻擋牠，這樣以後才打算往南方飛去。",
 "english":"and only then does it ride upon the wind. With the blue sky on its back and nothing to block or break its way, only then does it set its course for the south.",
 "notes":[{"term":"莫之夭閼","zhuyin":"ㄇㄛˋ ㄓ ㄧㄠˇ ㄜˋ","gloss":"「莫夭閼之」的倒裝：沒有什麼能折斷、阻擋牠。否定句中代詞「之」提到動詞前。「夭」＝折，「閼」＝塞（成疏）。教育部辭典「夭閼」讀ㄧㄠˇ ㄜˋ，正引本句。"}, "…"],
 "disputed":false}
```

A disputed sentence:

```json
{"id":"xiaoyaoyou-007","text":"去以六月息者也。」",
 "baihua":"一飛離開就是六個月，到了才停下來休息。」",
 "english":"and it goes, with six months' flight before it rests.\"",
 "disputed":true,
 "disputed_note":"這句有兩種主要讀法。郭象、成玄英都把「息」當休息：「大鳥一去半歲，至天池而息」（郭），「塗經九萬，時隔半年……方言憩止」（成），即飛了六個月才歇下；唐以前的注家並無異說，宋末元初羅勉道、清代郭慶藩和王先謙也仍照這個意思講。宋代林希逸同樣當休息，但說「此鳥之往來必歇住半年方可動也」，是先歇半年才能動身。另一種讀法把「息」理解為氣息、風（下文「以息相吹」的「息」正是氣息）：明代憨山德清《莊子內篇註》說「息，即風也」，天地的風就像人身上的氣息，六月（他說是周曆，相當於夏曆四月）風最盛大，才推得動鵬的翅膀；清代郭嵩燾（郭慶藩《莊子集釋》引）說「去以六月息，猶言乘長風也」；近人張默生也主張是乘著六月的風。照後一種讀法，整句是說鵬乘著六月的大風離去，與下文「風之積也不厚」一段接得更緊。本書白話依郭、成。"}
```

A dialogue line with a 破音字 and an idiom source:

```json
{"id":"xiaoyaoyou-046","text":"庖人雖不治庖，尸祝不越樽俎而代之矣。」",
 "baihua":"廚師即使不好好下廚，主持祭祀的人也不會越過酒樽肉案，去替他做菜的。」",
 "english":"Even if the cook does not tend his kitchen, the priest at the altar does not step over the wine-jars and meat-stands to take his place.\"",
 "notes":[{"term":"越","zhuyin":"ㄩㄝˋ","gloss":"越過。成語「越俎代庖」即出於此句。"}, "…"]}
```

## 8. Workflow for a new chapter

This replaces the earlier rule that the main session annotates without subagents (changed 2026-12-01 to cut token use).

1. **One thread per chapter.** Start each chapter in its own thread. Small UI changes also get their own thread, and that thread reads only this guide and `index.html`, not the chapter data.
2. **Fetch to files, never into the conversation.** Save the base text, 註疏 and 釋文 (§3) as raw files under `sources/` and commit them (e.g. `base.wiki`, `zhushu.wiki`, `shiwen.wiki`). Extract, normalize and compare them with scripts, and print only counts, diffs and the lines you need. Never paste or read a whole page into the chat. If 維基文庫 cannot be reached, stop and tell Chris.
3. **Annotation: an Opus subagent.** Give it this guide, the source files (the later commentaries of §3a included), `src/01-xiaoyaoyou.txt` as the format model, and the 教育部 dictionary file. It writes `src/0N-<id>.txt` (text, zhuyin, 白話, English, 字詞 + gloss_en, every 通假字 labelled as in §5a, 爭議 + English, 注疏 + English) and returns a short summary: sentence count, disputed count, special readings, open questions. Long chapters can be split into paragraph ranges across subagents (齊物論 used two: @p1–5 and @p6–13, merged before the build). Do not hand annotators fixed English renderings that pre-empt a commentary reading: when 郭象/成玄英 read a term one way, the 白話 and English follow them (齊物論's review had to undo a suggested "potter's wheel" for 天均). Card English for many new senses can go to two Opus subagents splitting the worklist; they attach English by line index so the 中文 is never retyped.
4. **Build and automatic checks (scripts, main thread):** `build.py` (0 errors); `check_loans.py` (0 problems, §5a); Han characters identical to the normalized source; every zhuyin among the dictionary readings; rebuild `dict.json` (§10) and write the English for **every** new card sense now, until the worklist is empty: the cards must be finished before the review starts, never after it; `check_pinyin.py` with 0 mismatches (§4a).
5. **Review: a separate Opus subagent** that did not annotate. **Loan characters are a required step (§5a):** the reviewer goes through every sentence looking for 通假字 that were missed, checks the kind, evidence and reading of every label, removes labels that overclaim, and reports "checked N of N sentences, M labels". Do not publish without it. It also checks the text, every special reading, 白話/English against 郭象 and 成玄英, every named later reading against its source (§3a) and important later readings that are missing, disputed markers (and missing ones), all English (爭議, 注疏, 字詞), and JSON validity. It applies or lists fixes and returns a short summary of what it caught.
   **Card definitions: a full check, not a sample.** The reviewer (or a second one, if there are many) reads the English of every new card sense against its 教育部 definition as described in §10, and reports "checked N of N". Do not publish the chapter until N of N is reached. If card English is written or changed after the review, those senses are checked before publishing too. (人間世's cards were written after its review and only sampled; all 1,487 were checked on 2026-12-28 and 8 corrected. The 5,710 from 逍遙遊, 齊物論 and 養生主 were checked the same day and 44 corrected, so every card published up to 人間世 has now been read.)
6. **The thread keeps only the subagents' short summaries**, not their full output.
7. Add the chapter to `chapters/index.json`, **regenerate the font subset, simplified characters included** (first `node src/sc_chars.js <site-dir>` writes `src/sc-chars.txt`, the OpenCC simplified forms of everything shown; then `python3 -I src/subset_font.py <TW-Kai-98_1.ttf> <site-dir>`; the source TTF is not published, its header says where to get it; the script must report no missing characters other than known strays), publish `fonts/tw-kai-subset.woff2` with the other files, publish (commit and push to `main`), and check at desktop and phone size (zhuyin/pinyin alignment, click focus, arrow keys, double-click cards, panel, toggles, cards, long sentences).
8. Tell Chris in a few lines what the reviewer caught and how many sentences are disputed.

**After every large change** (chapters or anything else), check `ROADMAP.md` and tick off or move what is now finished; update `HANDOFF.md`, `METHOD.md` and `NOTES.md` if what they say has changed.

## 9. Reader decisions (so later chapters keep them)

- Zhuyin placement: Taiwan-style, vertical to the right of each character, drawn with plain HTML/CSS (flexbox), not with `<ruby>` and `ruby-position: inter-character`, because native inter-character ruby is implemented differently across engines, while the flexbox layout renders the same in Safari (WebKit) and Chromium. Pinyin always sits above the character (a one-cell grid so a long syllable widens its character's slot instead of overlapping). Settings 標音: 注 and 拼 are independent on/off switches (both can show), 關 turns both off; default 注 on, 拼 off. There is no "zhuyin above" mode any more. The switches apply to the main text and the panel's 原文; with 拼 on, 字詞 and 字卡 also show pinyin after the zhuyin.
- Fonts (Chris, 2026-12-31): the classical text and everything set like it is TW-Kai 全字庫正楷體 (楷), for everyone; there is no 宋 option or font button. PingFang TC for zhuyin and interface. TW-Kai is the Taiwan MOE/CNS 11643 standard kaishu (open government licence OGDL-TW 1.0, CC-BY-4.0 compatible), bundled as `fonts/tw-kai-subset.woff2`, subset to only the characters in `index.html` and `chapters/*.json` (about 2.8 MB), so there is no font CDN and no Google Fonts link. Fallback chain behind TW-Kai: BiauKai, Kaiti TC, STKaiti, Kaiti SC, DFKai-SB. Chris disliked the thin, uniform KaiTi (changed 2026-12-01). Both `@font-face` rules declare weight 400 only, so that bold headwords (字詞) are drawn bold by the browser: do not widen it. A character missing from the subset silently falls back to the system Kai, so the subset must be rebuilt whenever a chapter or the dictionary changes. `subset_font.py` also writes each font's content hash into its URL in `index.html` (`?v=…`), so browsers fetch a changed font at once: always commit `index.html` together with the fonts, and never remove or hand-edit the `?v=`. Without it, a browser can show a new chapter with the font it saved minutes earlier, and the new characters come out blank (2026-12-30, 𥸕 in 老子 64). TW-Kai does contain the simplified forms, so the subset also includes every character the 简 sidebar can show (`src/sc-chars.txt`), and 简 mode stays in 楷.
- Disputed marker (Chris, 2026-12-30): a small vermilion * at the upper right of the sentence's closing punctuation, tucked close so it cannot read as the start of the next sentence, and never wrapping away from it. Not a hollow circle, which looks like punctuation. In both books. **The * means 爭議 and nothing else**: scribal slips are shown only by red characters.
- Settings, the current chapter and the last sentence read are kept in localStorage (convenience only).
- Light/dark (Chris, 2026-12-30): a small round wordless sun/moon button in the top bar, just before ? (top right beside the title on phones), showing the mode a tap switches to. The page follows the device until the reader taps it; the choice is then remembered (`theme` in the same localStorage entry) and applied by a short script in `<head>` before anything is drawn, in `index.html` and `credits.html`. Any new page needs that script and the two `data-theme` rules. Colours use `light-dark()`, so never hard-code one.
- Chapter titles on hover (Chris, 2026-12-31): in the 老子 chapter menu, pointing at a number (or reaching it with the keyboard) shows that chapter's own title (`title` in `chapters/index.json`, not the 河上公 ones) in a small card by the number. Computers only: it follows `(hover:hover) and (pointer:fine)`, never screen width, so phones and tablets never show it. New chapters get it automatically. 莊子's list already prints its titles.
- Text size, two controls (Chris, 2026-12-30). The side panel or bottom sheet has its own small A−/A+ in its top row on every device (80% to 160%, remembered as `ns`); on phones that row runs copy, 繁/简, A−/A+ from the left with the arrows at the right. It sizes everything in the panel, 原文 included. The top bar's A−/A+ sizes everything else: main text, title, top bar, first-visit guide, book and chapter menu, search results, 字卡, colophon. Outside the main text the growth is capped (`--us` up to 1.5×, the top bar `--ub` up to 1.3×, never below 0.85×). Write new font sizes as `calc(Npx*var(--ns|--us|--ub,1))` according to where they are.
- Book name and chapter title (Chris, 2026-12-31): main text, then book name, then chapter title, each larger than the last on every device and text size. At the default size: laptop 28, 30, 36px; phone 24, 27, 30px. In CSS, `--th` is the title and `--bk` the book name. Phones (600px and under): title 30px times the text size step and never under 1.25 of the main text, book name halfway between text and title. Wider: title 28px to 36px by window width, never under 7/6 of the text; book name 6px under the title, never under 1.08 of the text. It is not held by the top bar's 1.3× cap. 德經／內篇 is 0.62 of the book name, in the soft colour.
- Keeping the reader's place (Chris, 2026-12-28): changing 注／拼／關 or A−/A+ reflows the text by many lines on a phone, so the page returns to the highlighted sentence (same spot if it was on screen, otherwise just below the top bar, never under the phone sheet). With no sentence highlighted, the character at the top of the screen stays put. Keep this through any change to the settings or layout code (`keepPlace`).
- Sentence focus (Chris, 2026-12-28): only a click (or keyboard) moves the focus; hovering never does, so an accidental mouse swipe cannot lose the reader's place. The focused (pinned) sentence gets a quiet thin outline (and the tint). There is no 「已固定」 label (Chris found it confusing). **Putting it away** (Chris, 2027-01-02): on touch, hold the selected sentence again for 0.3 s, anywhere on it; a tap on its blank space or punctuation does nothing. With a mouse, a single click on the selected sentence, anywhere on it; the keyboard's Enter does the same. Either way the outline, tint and notes all go, and on a narrow screen the sheet drops to its bar without disappearing. A mouse click waits 0.3 s (`OFF_MS`) before it acts, so a double-click (character card) or a drag to mark text cancels it; a double-click slower than that brings the sentence back. A click that only closes a card does not put the sentence away. Selecting stays instant. On touch a sentence is chosen by press and hold, not by a tap (below). Esc releases the outline.
- Arrow keys (Chris, 2026-12-28): ↓ and → go to the next sentence in the main text, ↑ and ← to the previous one. With a mouse or wide screen they work without a prior click (starting at the first sentence on screen). They do not take over while typing in search (↑ ↓ move through results there), with the chapter menu open, or with a modifier key held.
- Side panel or bottom sheet (Chris, 2026-12-30): the panel is at the side from 1000px wide (it was 1080px), so 9.7-inch iPads held sideways and large iPads held upright get it too: Chris would rather use the screen, as long as the main text still holds a good line. Below 1000px it is the bottom sheet. Phones must never get the side panel: the widest are about 440px upright and 956px sideways. The 1000px value appears in several places in `index.html` (CSS and `matchMedia`); change them together.
- Wide windows (1000px and up; Chris, 2026-12-30: no wasted white space, less scrolling). The page grows with the window: side margins stay `min(5vw,64px)`, the page stops at 2200px, and the panel grows from 400px (at 1200px wide) to 860px, the main text taking the rest. With the bottom sheet none of this applies. Resizing keeps the reader's place (the chosen sentence, or the character at the top, stays at the same height; the same one is kept until the reader scrolls or clicks).
- No 原文 in the side panel (Chris, 2026-12-30): beside the main text it only repeats it. The bottom sheet (under 1000px) keeps it, because readers there go sentence by sentence inside the sheet. Exception: with 白文 on, the side panel shows it, to check the punctuation (§11). The copy button copies 原文 either way. In the CSS this is `.panel .orig.dup`.
- 爭議 is shown in paragraphs, Chinese first and then English (Chris, 2026-12-31); the text files hold them as separate lines (§6).
- One column in the side panel (Chris, 2026-12-30): two columns were tried the same day (白話, English and 爭議 beside the notes, from 640px of panel width) and Chris chose one wide column, which scrolls less. Do not split it again unasked.
- Sidebar copy button is the standard copy icon (two overlapping rounded rectangles, inline SVG, 16px, no text), styled like the other sidebar buttons, with `aria-label`/`title` 「複製這句原文」. After a copy it shows a check mark for 1.5 s (label 「已複製」). It copies the sentence's classical text with its punctuation and no zhuyin, in whatever script the sidebar shows.
- Desktop panel (1000px and wider): the bordered grey box (`.panel .card`) stays fixed in the viewport (sticky, `max-height:calc(100dvh - 100px)`, `overflow:hidden`), so its top and bottom borders never scroll away. Only `.cbody#card` inside it scrolls, with the box's padding on `.cbody`. Same structure as the mobile sheet, minus the `#grab` bar (hidden on desktop). Do not put `overflow:auto` on `.panel` or `.card` on desktop.
- Sidebar 繁/简 switch (remembered with the other settings): 简 converts all Chinese in the sidebar (原文, 白話, 字詞, 爭議, 注疏, but **not** 字卡 and not 教育部 definitions, see §10) with OpenCC Taiwan→Simplified (`from:'tw', to:'cn'`, character forms only, no vocabulary changes). The main text and every card always stay Traditional. Data files stay Traditional; conversion happens in the browser. Each `.ch` carries `data-c` with the original character so a card opened from simplified text still finds its entry.
- 字卡 (character card): double-clicking any character, in the main text or in the panel's 原文 (where it is shown), opens a general dictionary card for that character. On phone and tablet (Chris, 2027-01-02; replaces the 2026-12-28 rule of first tap selects, second opens): **a tap opens the card, a hold selects the sentence**, so the two never get in each other's way. One tap on any character, in the main text (selected sentence or not) or the panel's 原文, opens its card and leaves the selection as it is. Resting a finger on a sentence for 0.3 s (`HOLD_MS`; the drift allowed is `HOLD_SLOP`, 10px) selects it as soon as the time is up, without waiting for the finger to lift, and lifting it opens nothing. A drag, a scroll or a second finger calls the hold off and opens nothing. The browser's own long press (text selection, callout menu) is switched off in the main text so it cannot compete; copying is done with the panel's copy button. Holding the selected sentence again puts it away (above); no tap does. A mouse, also one plugged into a tablet, still selects with a click; the keyboard selects with Enter. On every device the card must never cover the character it was opened from (zhuyin and pinyin included): it goes below, else above, shrinking and scrolling inside if needed, else beside it on short screens. Hovering does nothing (Chris, 2026-12-28). The card stays open until ✕, Esc or a click elsewhere. It is NOT tied to the passage: it is the same card wherever the character appears, so Chris can learn the range of meanings and judge the one in context themself. Passage-specific help stays in the panel's 字詞. Card order: readings used anywhere in the book first, then the others (on the card, the reading in the tapped sentence comes first).
- 字卡 on a loan character (Chris, 2026-12-30: all borrowed characters): only on the occurrences that carry a label (§5a), the card's heading reads 胃 → 謂 with the kind (通假・loan character, 古今字・older form, 異體字・variant form), and it gives the definitions of the word meant, not of the written character. For 或通假 the heading adds ？ and 或通假・possible loan, and both characters' definitions are shown, so the card does not settle what the notes leave open. Two labels on one character show both targets. A target with no 教育部 entry says so and the written character's entry follows. Everywhere else the card is the plain one.
- 字卡 on a possible scribal slip (Chris, 2026-12-30; rule in §11): the heading reads 千 → 仁（仞） with 疑為誤字 over Possible slip in vermilion, so it is not mistaken for a loan; it gives the definitions of the word meant first, then those of the printed character. Every slip is shown by red characters (--red), with no underline, dot or asterisk (Chris, 2026-12-31): the printed character in the main text and the panel's 原文 (the character only; zhuyin and pinyin keep their colour), the term in 字詞, and the words of 白話 and English that follow the correction. Red wins over the faded ink of a supplied character. The page does this from the label and the {…} marks, so a new slip needs no page change.
- Card labels (all kinds): Chinese on one line, English under it with a capital first letter (通假 / Loan character); never joined by ・.
- Previous and next chapter (Chris, 2026-12-31): the same pair above the chapter text and below it, quiet links with the earlier one on the left (`‹`) and the later on the right (`›`): secondary colour, no border, tap area at least 44px, in the colophon's column (68ch) and pulled in from its edges toward the middle (not side by side). 老子 shows the chapter numbers (`‹ 65`, `67 ›`) in the manuscript order of `chapters/index.json` (66 is followed by 80); 莊子 shows the chapter names in Chinese only (`‹ 養生主`). Chapters with no data file are never linked, so either end has one link, and a new chapter joins by itself. The new chapter opens at its top.
- No explanatory filler in the reader (Chris calls it "AI fluff"): no stats line under the chapter title, no how-to hint paragraph, no "一次讀一篇" in the menu. Keep interface text to what is needed.
- Mobile panel (under 1000px): a bottom sheet whose bordered box never scrolls or gets cut off. A bar at the top of the box, marked with a centred handle of three horizontal lines, wider than tall (Chris, 2027-01-02: a down arrow did not say it drags; thin, in `--soft`, no words, and the bar keeps the panel's own colour in every state, touched or peeking), puts it away and returns to the text; it stays put while the content scrolls inside the box (`.card` > `#grab` + scrolling `.cbody#card`). There is no ✕ button. The sheet opens at 48% of the viewport height; dragging the bar up or down resizes it (remembered in `st.sh`, it can reach the top bar but never cover it), and tapping the bar, or dragging it down to the bottom, puts it away (the bar stays, see below). The text above stays visible, scrollable and tappable; there is no overlay or scroll lock. Under 1000px the sheet **never leaves the screen** (Chris, 2027-01-02): at its lowest only the bar with the three lines shows at the bottom, above the home indicator; tap it or drag it up to open. Reopening shows the sentence just put away if it is still on screen, otherwise the first one on screen. The page keeps enough space at its end that the bar covers nothing. The sheet shows no scroll bar: on Chris's iPhone the system one flickered fast (2026-12-29; cause not found, not reproducible outside iOS), so it is hidden under 1000px. The bar follows the finger whenever it shows, the peeking position included (drag up opens and keeps resizing in one motion). iPad and iPhone can keep the bar's old touch area after the sheet slides, which leaves it stuck until the notes are scrolled (Chris, 2027-01-02): keep the `touchmove` cancel on `#grab` and the restyle after `transitionend`.
- First-visit guide (Chris, 2026-12-30: "nothing is obvious and everything must be taught"): a short bar under the top bar has the reader do each step, moving on only when done. **Touch screens** (Chris's order, 2027-01-02): (1) tap a character to open its card, (2) press and hold to select a sentence, (3) drag the sheet's three-line bar to resize it (left out where the notes are at the side, 1000px and up), (4) scroll to the bottom of the notes (the words mention 爭議 without promising it for the chosen sentence), (5) 符號. **Mouse:** (1) click a sentence, (2) scroll to the end of its notes, (3) double-click a character, then 符號. Chinese with English under it, a pulsing red mark on the thing to use, 略過 Skip always there, 完成 Done at the end; 下一步 appears only if the notes are too short to scroll. The closing step leads to **符號說明 Symbols** (`keyHTML`; Chris, 2027-01-01), which shows each mark as it looks on the page: the red * (爭議), faded characters, red possible slips, 通假 / 古今字 / 異體字 / 或通假 with one real example each, and the 校字 line. Its examples are copied from 老子 1, 31 and 64 (`KEY_EX`): if a mark's look or meaning changes, or those sentences change, update the key. The first step has a 符號 button too, so ? reaches the key in two taps. Shown until skipped or finished (`st.toured`). A small round **?** button replays it (top right beside the title on phones, end of the top bar otherwise); Chris wants help there, not in the menu. If a gesture changes, change the guide bar's words with it. This bar and the key are the one exception to the no-how-to-text rule below.
- Search (搜尋): a pill-shaped field at the right end of the top bar (on phones a 🔍 button opens a full-width field under the bar). A small, subtle magnifying-glass icon sits inside the field on its left at every screen size (desktop included), in the soft text colour, non-interactive; no placeholder or hint text. It searches the classical text, 白話 and English of every chapter that has a data file, so new chapters are included automatically; Traditional and Simplified queries both match (both sides folded with OpenCC), punctuation is ignored, Latin queries search the English; zhuyin and pinyin are not searched. Results (max 60, one per sentence) drop down under the bar with chapter・段・句, the field matched and the match highlighted; ↑ ↓ Enter and Esc work. Choosing a hit loads its chapter if needed, pins that sentence (opening the panel) and scrolls to it.
- Highlight box in running prose (Chris, 2026-12-31): the box around a selected sentence clears the pinyin above (extra top room only while pinyin is on) and the tallest zhuyin below. Done with vertical padding on the inline `.s` in em, so no line moves and it holds at every size. 老子 verse lines are blocks and are not touched.

## 10. Character cards (`chapters/dict.json`)

Source: 教育部《重編國語辭典修訂本》 via g0v `moedict-data` (`https://raw.githubusercontent.com/g0v/moedict-data/master/dict-revised.json.xz`, reachable from the cloud container; moedict.tw itself is blocked there). Licence CC BY-ND 3.0 TW: quote the 中文 definitions verbatim, never edit them, and keep the attribution (card footer and colophon).

**Never show a 教育部 definition in simplified characters (Chris, 2026-12-30).** The Ministry's 使用說明 (`LICENSES/MOE-dictionary-usage.txt`, which must stay with the data) forbids changing an entry's headword, form, reading or definition 「或轉為簡化字」. So the 字卡 is never converted, and in the 简 sidebar a definition quoted in the notes keeps its traditional characters. For that to work, write such quotations as 教育部…「definition」 in one sentence: the page protects every 「…」 after 教育部 up to the next 。 or ；. The English on the cards stays, marked discreetly in the card footer as added by this book and not official.

**Site credits:** `credits.html` (linked from the foot of each chapter) lists the dictionary with its 使用說明, the TW-Kai font, opencc-js and the text sources. When a source, font or library is added, update it together with `CREDITS.md`.

Shape: `{"meta":{source, license, pos_en}, "chars":{"為":{"r":[{"zy":"ㄨㄟˊ","s":[[pos, 中文釋義, English], …]}, {"zy":"ㄅㄛˋ","note":"(一)之讀音。","note_en":"literary reading of ㄅㄟˇ","ref":"ㄅㄟˇ"}], "variant_of":"餐"}}}`.

Built by `src/dict/build_dict.py <dict-revised.json>`, which reads every chapter file and:
- takes every 破音字 reading (heteronym) separately, with all its senses and part of speech; drops 姓, 部首, 人名/地名用字 senses; if a reading has more than 12 senses, keeps the first 6 plus every sense the dictionary supports with a classical quotation;
- a reading with no senses (又音/讀音/語音, name-only) is shown as a one-line note;
- variant forms whose entry is only 「X」的異體字 (湌→餐, 穅→糠) borrow the standard form's senses; add new ones to `VAR`;
- an empty definition that only links (狸: 同「貍」) uses the link text.
English for each sense lives in `src/dict/dict-en.json` (`{char:{zhuyin:[[中文釋義, English], …]}}`), matched on the exact 中文 text. Run with `--worklist missing.txt` to list senses without English; write them (Opus, in the main session), rerun until no sense is missing its English (characters listed as NO ENTRY are not in the dictionary and get no card). English style: a short dictionary gloss ("to go to; to marry (of a woman)"), not a sentence; mark tags like (= 智) for 通假; vulgar or modern senses get a plain neutral gloss.

Checking the English (required for every new sense, §8 step 5): number the new senses in a file and read all of them, English beside 中文. The short 中文 definition can mislead by itself, so for any sense that is not plain, also read the dictionary's own examples and quotations for it in `dict-revised.json` (逆 「倒出的」 is the 逆 of 逆鱗, "reversed", not "regurgitated"; 根 「事物的存底」 is the 根 of 票根, a "stub"). For 「參見「X」條」 entries, look X up and translate what its entry says, not what X usually means. Use the entry for the card's own reading (大夫 read ㄉㄞˋ is a doctor, not an official), and never leave a bare "see X": always add the meaning in English. One-line reading notes need English too: the build prints any that have none.

## 11. Second book: 老子・德道經 (Chris, 2026-12-30)

**Name (Chris, 2026-12-30).** The full name is 老子・德道經（馬王堆帛書乙本）: unlike 莊子, the 老子 survives in several rival early texts, so the name says which manuscript is printed. The book's `title` is 老子, and its `section` in `chapters/index.json` is 德道經（馬王堆帛書乙本）, shown in the book picker beside 老子 in the same small style as 內篇 beside 莊子. Where the two do not fit on one line, it breaks before （. The top bar shows 老子 with the half being read (德經 / 道經), and the page title just 老子.

**No explanatory text in the menu (Chris, 2026-12-30).** No full-name heading and no note about the book, in Chinese or English, in the chapter menu or over the chapters. Chris plans to explain the arrangement, the order and the title in an intro chapter later; do not write it until they ask. Keep 道德經 only in titles of other works (傅奕《道德經古本篇》).

Everything above applies, with the same look and features. Only these things are added or different.

**Base text.** 馬王堆帛書乙本, printed as it stands, in the silk order (德經 first; 41 before 40, 80–81 after 66, 24 before 22; the full order is in `chapters/index.json`), with the familiar chapter number shown. Keep the manuscript's own spellings (无, 亓, 句, 后, 乃, 泊, 罷 …): they are not normalized, but labelled as in §5a and read as the word meant. Punctuation is ours.
- 維基文庫 `老子 (帛書乙本)` and `(帛書甲本)` only transclude `Page:長沙馬王堆漢墓簡帛集成 第一冊 老子乙本及卷前古佚書襯頁 圖版.pdf/N` and `…老子甲本 圖版.pdf/N`; fetch those pages. The transcription is by volunteers, unproofread, and names no source, so it is never used alone: see "Settling the text" below.
- Do not copy a modern edition's reconstruction or notes, 維基文庫's 校勘版 included. Do not reproduce the photographs.

**Settling the text (Chris, 2026-12-30): the standard procedure for every 老子 batch, done before annotation.** Two transcriptions are compared character by character, for 乙本 and for every 甲本 character used in a fill: 維基文庫, and the 1980 edition (國家文物局古文獻研究室《馬王堆漢墓帛書〔壹〕》, 文物出版社), which 中研院史語所 puts online in full, both copies, without an account: https://w9.ihp.sinica.edu.tw/wenwu/posts/309 (open it in the built-in browser). No single source is followed blindly.
1. **Both agree:** use it, and mark it uncertain if the plate shows a hole there (rule 4).
2. **They differ only because one modernised the spelling:** use the silk's form (无 not 無, 亓 not 其, 毋 not 毌, 閒 not 間). No photograph and no 校字 needed.
3. **They really disagree, the character is rare, or 1980 shows a different written form:** look at the plate photograph on the 維基文庫 page (built-in browser; the image loads there at 3840px, the container cannot reach it) and decide. Otherwise the photograph is needed only for repeat marks, gap sizes, and characters that look damaged.
4. **The photograph is too faint, torn or small to be sure:** do not guess. Follow the 1980 reading and say that it is uncertain (存疑). If 1980's written form cannot be read online either, print the word it reads and say that the form is uncertain. Where both transcriptions have a character but the plate shows a hole, keep the character outside 〔 〕 and mark it uncertain (41 以, 42 唯).
5. **The printed editions (Chris, 2026-12-30).** Where 1 to 4 leave a doubt, or a character is rare, look it up in the printed 1980 book and in 裘錫圭主編《長沙馬王堆漢墓簡帛集成》第四冊 (中華書局, 2014). They are a cross-reference only: open only the pages needed, and put no page image, note or passage into the repository. In the 2014 volume 乙本's 德篇 is on pages 193 to 197, its notes from 197, and its 道篇 from 204. Weight: 2014, then 1980, then our own look at the photograph. Print the form the editions show if it can be typed (欮, 𧠹, 籋); if not, the word they read, and describe the form in the 校字 line (穀). Where 1980 and 2014 differ, the 校字 line gives both (45 𡩫: 窘 / 窮). 45 prints 窮 rather than 𡩫, because 2014 also reads 窮 there in 乙本 itself, from ink offset.
6. **Characters recovered in 2014 (Chris, 2026-12-30: print them, credited to 2014).** The 2014 edition reads many characters of 乙本 that 維基文庫 and 1980 treat as lost, from loose fragments, ink offset on the lining sheets (反印墨跡) and traces on the plate.
   - What 2014 prints outside its 【 】 is 乙本's own text: print it without 〔 〕, in the order and spelling 2014 gives, and write no 補字 note for it. What it prints inside 【 】, or as □, is still a gap: fill it by our own fixed rule, never with 2014's fill. Exception: where 維基文庫 and 1980 both read a character that 2014 leaves as □, keep it outside 〔 〕 and mark it uncertain in the 校字 line, as under 4 (39 將).
   - Every sentence changed this way says so in its 校字 line, in our own words, single readings only: the characters, that 維基文庫 and 1980 treat them as lost (or what they had), and what 2014 reads them from.
   - Then reread 字詞, 白話, English, 爭議, 注疏 and the chapter `source` note: a recovered character can change the sense (46 欲利, 48 𦔻人之取天下), the order (45 巧, 直, 𦀚) or an argument (40 生).
   - Finer spelling differences that only 2014 shows (its forms for 笑, 明, 退, 遠, 基) are not followed.
- **校字 line.** `K:` and `KE:` (JSON `textual_note`, `textual_note_en`), after `C`/`CE`: one small muted line at the very end of the sentence's panel, in 中文 and English, only for sentences under 3 to 6. It gives the character, what each transcription has, what the photograph shows and what we print. The page adds 校字：, so the text does not. Format example only: `K: 拙。維基文庫作「掘」，1980年釋文作「拙」；據帛書照片作「拙」。` / `KE: Reading: 拙. Wikisource has 掘, the 1980 edition 拙; the silk photograph supports 拙.`
- **After publishing, tell Chris** every character looked at on the photograph: chapter, what each source has, what was chosen, how sure.
- **Copyright.** The 1980 and 2014 texts are all rights reserved. A single reading or correction may be described and credited; never copy their running text, fills or notes into the repository, a script there or the project files. Our fills still follow the fixed rule below, not theirs.
- **Reading the 中研院 page.** 𠊠 stands for 无; 其 for 亓; 啇 for 強; 稺, 琔, 兠 and other odd characters followed by （ ） are stand-ins for forms the database cannot show, so do not copy them. 【 】 editors' fills; （ ） the word meant; 〈 〉 a slip corrected; small numbers are silk lines (〔上〕〔下〕 halves). It has typing slips of its own (甲本 39 將將恐渴: the silk has one 將). The printed book decides if it matters.

**Filled gaps.** Characters lost or cancelled in 乙本 are supplied by a fixed rule: 甲本 first; only if 甲本 is broken too, 王弼本 or 傅奕本, whichever better fits the size of the gap and the silk's wording around it, and 王弼本 if both fit (Chris, 2026-12-31). The note says why when it is not 王弼本, or when the other text would not fit. 郭店 serves only as a check, from a published edition: where it differs from a fill the note says so, but its words are never printed in the text. 北大 is not used for fills. In `T:` they stand in 〔 〕 (`build.py` sets `"fill": true`). **On screen the brackets are never shown** (Chris, 2026-12-30: they take too much room and break up the line): the supplied characters are only faded (`--fill`: a muted bronze in light mode, because a grey was too close to the black; a muted grey in dark mode). This holds in the main text, the panel's 原文 and search results. Copied text drops 〔 〕 too (Chris, 2026-12-30), both selected text and the 複製 button (`COPY_BRACKETS` in index.html).

**Copying (Chris, 2026-12-30).** Copying the classical text, by selecting it or with the 複製 button, gives the characters run on (名與身孰親？): no spaces or line breaks between characters or poem lines; a new line only between paragraphs or stanzas. With 注音 or pinyin switched on, the readings go on their own line under the characters, 注音 first, then pinyin, only the ones switched on (Chris chose this over characters only and over a reading after each character); paragraphs are then separated by a blank line. Pinyin lines use Western punctuation. In 白文, no punctuation. Both books. Text written for readers (colophon, notes) says 淺色字, not 〔 〕. Each 〔…〕 needs an `N:` note whose term is the supplied text and whose gloss starts `補字：據甲本。` (傅奕本 / 王弼本) and gloss_en `Supplied from: `; the build fails without it. If the space on the silk does not fit the supplied text, follow the rule anyway and say so in the note.

**北大漢簡 (Chris, 2026-12-31).** The Peking University bamboo text was bought from a dealer and given to the university in 2009; nobody knows where it was found. It may be mentioned secondhand, from a paper or edition that was opened, but nothing may rest on it alone: no fill, no 疑為誤字, no choice of reading, no "so this wording is early". **One exception, in one direction only (Chris, 2026-12-31): 北大 can negate a possible slip, but never create one.** If the safeguard under 疑為誤字 would otherwise be met but 北大 has the silk's own wording, the character stays merely disputed: no label, no red, and 爭議 gives both sides. If only 北大 has the corrected character, there is no label either. Each note that mentions it says so once: 北大漢簡（來歷不明）, "the Peking University bamboo text (origin unknown)". The chapter's `commentary` note carries the longer sentence (copy it from `meta-laozi-41.json`). Do not call it 出土 or "excavated".

**What a quotation is attached to (Chris, 2026-12-31).** That a quotation exists is not enough. For each one ask: which words of the 老子 does the source attach it to? For 王弼 and 河上公 that is the line the comment follows, for 韓非子 and 淮南子 the line after the next 故曰. Example: 子罕's jade in 64 belongs to 欲不欲, not to 學不學. If a passage about another line helps here, use it and name that line. Run `python3 -I src/check_attach.py NN` for every chapter and read what it lays out. All of 38 to 81 was checked on 2026-12-31: `src/laozi-batch/fix-log.md`.

**Fix log (Chris, 2026-12-31).** When finished chapters are corrected, write each fix into `src/laozi-batch/fix-log.md` first (original, fix, reason, kind of error); then a separate reviewer checks the fixes.

**After the blind recheck (2026-12-31; counts in `src/laozi-batch/blind-recheck/RESULTS.md`).** These hold for every new chapter:
- **What the text leaves out (Chris, 2026-12-31, after the blind recheck).** How the reader is used: the classical line, the translation, back to the line, the word notes, back to the line, until it is clear how the sentence works. It is for intermediate learners of classical Chinese, not a guided course from zero. So a subject, object, "if", "yet" or "so" that the text leaves out needs no note when the translation already shows it. Write a 字詞 note only where the gap can be filled in more than one way, where the translation cannot show it, or where a word behaves unexpectedly (可以 as "can be used to"; how far 欲, 使 or 相 reaches). This puts the weight on the translations: both must make the left-out parts visible and get them right. Polish still does not matter. Say that something is left out only when it is; otherwise "here we understand …".
- **爭議 stays neutral and comes in paragraphs (Chris, 2026-12-31): the rule is in §6.** Do not argue for the chosen reading. Give the best evidence against it as well, above all in the words next to the quotation. If something cuts both ways, say that it does not decide.
- **Several commentators.** "They agree" only on the exact point on which each says it. "Follows X" only if the book also has X's grammar; otherwise say which part is taken.
- **Check both translations against each other (2026-12-31, after the grammar recheck of the other 183 sentences; `RESULTS-grammar.md`).** Six of the nine mistakes were in a translation. Before review, compare 白話, English and 字詞 for each sentence: the same subject, the same object, the same "and" or "yet". Where the line leaves open who or what is meant and the sources split, the translation must not settle it silently.
- **One note for several parallel lines:** go through the lines one by one before writing "all four"; the one that differs is the one that misleads.

**Repeat marks (Chris, 2026-12-30).** Where the silk writes ﹦ after a character instead of writing it again, `T:` prints the character in full (祿﹦ → 祿祿; 道生一﹦生二 → 道生一，一生二). No 〔 〕, because the mark itself is on the silk.
- 字詞 says so in Chinese and English, in the note on that word: call it 重複號「﹦」, "the repeat mark ﹦", and say that the character before it is read again. One note may cover several marks in a sentence.
- Marks on neighbouring characters can repeat the whole phrase (玄﹦德﹦ → 玄德，玄德), not each character by itself. Decide by the sense and the other copies.
- If a mark could be read in more than one way, 爭議 gives each reading.
- For every chapter, list each ﹦ in the 乙本 transcription, check it on the photograph, and see that it is printed out and has its note. 38 to 44 have nine: 39 祿, 硌; 40 有; 42 一, 二, 三, 萬, 物, 云.

**Possible scribal slips: 疑為誤字 (Chris, 2026-12-30).** The English label is "Possible slip" (Chris, 2026-12-31; it was "Probable slip"); the rule for when to mark one is the same. The text always prints the manuscript's character, never a correction. Where a slip is clear, it is flagged so that the intended meaning is not lost.
- **Safeguard, both parts needed:** (1) a published edition (1980 or 2014) calls the character a slip or suspects one, and (2) another early text supports the correction. **If the evidence is split, no label:** the translation follows the silk and 爭議 explains. 北大 can negate but never create: it never counts as the early text that supports a correction, but if it agrees with the silk, that is enough to keep the label off (Chris, 2026-12-31; see "北大漢簡" above). It is split when another early text (郭店, 嚴遵) agrees with the silk, or when 甲本 alone stands against all the others. One character for one, or one character miswritten as two (51 之心 for 志): skipped, added or reordered words keep their own treatment (〔 〕, 校字, a 字詞 or 爭議 note).
- **Text and zhuyin:** the printed character with its own reading (千 ㄑㄧㄢ, 敢 ㄍㄢˇ), unlike a loan, which is read as the word meant.
- **字詞:** the gloss opens with `疑為誤字：千 → 仁（仞）ㄖㄣˋ。`, gloss_en with `Possible slip: 千 → 仁 (仞) ㄖㄣˋ.` （仞） is the word meant when the corrected character is itself a loan; otherwise leave it out: `疑為誤字：敢 → 故 ㄍㄨˋ。` / `Possible slip: 敢 → 故 ㄍㄨˋ.` Then: what the silk literally has, what was meant, who calls it a slip, which early text supports it. Say "suspect" where the edition only suspects. Never together with a 通假 label. The term's zhuyin is the printed character's. `LN: 敢=1` picks the occurrence, as for loans. When one character was written as two, the label gives both, `疑為誤字：之心 → 志（恃）ㄕˋ。`; `build.py` puts it on each of the two, and the card of either is headed 之心 → 志（恃）.
- **白話 and English** follow the word meant. Put that phrase in {…} in `B:` and `E:`, one pair for each slip; the page marks it (§9). `build.py` fails if labels and marks do not match, and `check_loans.py` checks the label.
- **Slips so far:** 15 女 → 安 (1980 and 2014; 王弼, 河上公, 傅奕, 想爾注; 郭店 too, marked uncertain by its editors. 甲本 also has 女: Chris decided on 2026-12-31 that this does not keep the label off, since both editions and all the received texts have 安). 51 之心 → 志（恃） (2014, after 陳劍; 甲本 寺, all received texts 恃; 郭店 writes 志 for 恃 in the same phrase in chapter 2; label confirmed 2026-12-31). 62 鄉 → 卿 (1980 and 2014; 甲本). 64 千 → 仁（仞） (1980; 2014 suspects 人, also for 仞; 甲本, 嚴遵). 67 敢 → 故 (1980 and 2014; 甲本, 韓非子, all received texts).
- **Looked at and left out:** 41 段 for 殷 (label taken off on 2026-12-31: only 北大 has 殷; the translation keeps "vast", the sense that 1980's 褒 and 2014's 殷 share), 41 天 for 大 (郭店 also has 天, though 李零 and 彭浩 call that a slip too and 劉信芳 does not: split), 77 又 for 恃 (1980 suspects a slip and all received texts have 恃, which could just meet the safeguard; but 北大 has 弗有, which keeps the label off, and copy B often writes 又 for 有. Settled by Chris, 2026-12-31), 78 水 for 柔 (split without any help from 北大: 嚴遵 has 水 too), 79 左 for 右 (only 甲本 has 右), 68 故 for 古之 (one character for two; 甲本 has neither). Not one character for one: 38 德 (cancelled by the scribe, 義 supplied), 51 a stray 故, 39 the missing 以, 42 the order of 損 and 益, 54 the village line, 58 the skipped words, 70 the missing 我, 78 the extra 曰 (甲本 has it too).

**Lines and stanzas (Chris, 2026-12-30).** 老子 is set in lines like a poem, not in blocks. The silk runs on without breaks, so this is our own arrangement and the chapter `source` note says so. Rule:
- **Where the lines fit (computers, most tablets): one complete statement per line**, a claim with its result (上德不德，是以有德；), so that parallel statements stack and the reader sees what changes between them. Break inside a statement only when it is too long (keep a line to about 12 characters) or when the parallel lies within it (居亓實/而不居亓華). A topic or lead-in to parallel lines stands alone (夫禮者，/…, 是以大丈夫/…).
- **Where they do not fit (phones, large type, the side panel): the mechanical version**, the same lines folded at every punctuation mark, with no indent: every line starts at the left edge so the characters stand in columns (Chris, 2026-12-30).
- The page measures the column and picks one version for the whole chapter (`layoutVerse`); it never goes by device. In the wide version each half follows straight on from the one before, with no gap, **except in true parallels**, whose second halves share a column (Chris, 2026-12-30; a gap between halves that are not parallel reads as a mistake). **Hard rule (Chris, 2026-12-31):** the page lines a set up only if its halves differ by at most one character; otherwise they all follow on with no gap. Never work around it chapter by chapter.
- Every sentence starts a new line. A new stanza (`@pN`) starts where the thought turns (often 故, 夫, 是以), not after every sentence.
- **Wherever a different break or different punctuation changes the meaning, 爭議 says so and gives the other reading** (for example 常無，欲以觀其妙 against 常無欲，以觀其妙). Look at the silk's own particles (也, 者, 矣) first: they often settle the division, and the note should say when they do.
- In `T:`, `/` ends a line; `~` marks the turn inside a line, where a narrow screen folds it (put one at each punctuation mark inside a line); `=` is a turn like `~` that also shares a column with the other `=` lines of its stanza (`=2`, `=3` for further sets in the same stanza). Use it only where the wording is parallel: the same frame with words swapped (亓正閔閔，=亓民屯屯 / 亓正察察，=亓國夬夬). Equal length alone is not enough, and a chain that passes a word on (重積德則无不克 / 无不克則…) is not a set. Length needs no judgement: the page drops sets whose halves differ by more than one character. `^` lines a phrase up with the other `^` lines of its stanza (故^失道而后德，/^失德而句仁，). `"verse": true` in the meta file turns the layout on. `build.py` keeps the marks out of `text` and writes them to `chars` as `"br": "line"`, `"br": "half"` (with `"col": n` for `=`) and `"al": true`. 莊子 stays prose.
- Sentences are numbered through the whole chapter, not per stanza. 白話 and English stay as running sentences.

**白文 switch (Chris, 2026-12-30).** A 白文 button beside the 老子 chapter title hides our punctuation, line breaks, stanzas and dispute marks in the main text, so the reader can divide it alone. Supplied characters stay faded. Selecting a sentence and the cards work as usual, and the panel's 原文 keeps its punctuation, which is how the reader checks (with 白文 on the panel shows 原文 even at the side, where it is otherwise hidden, §9). 注音 has its own switch. The choice is remembered (`st.bw`). 莊子 has no 白文 button.

**One word over several lines (Chris, 2026-12-30).** When one word governs a run of parallel lines (胃/謂 "this means that", 使 "suppose that"), its note says how far it reaches and how the reader can tell (the pattern repeats; a new pattern or a word like 故 ends it). If the run goes on into the next sentence, that sentence gets a short 字詞 note of its own saying that the word above still governs it, because the panel shows one sentence at a time. Put that note first, under the words that open the lines (39: 「神、谷、侯王」). Never add the word to `T:`; if 甲本 repeats it, say so after checking the transcription.

**Commentators.** Main voices: 韓非子〈解老〉〈喻老〉, 嚴遵《老子指歸》 (德經 only), 河上公, 想爾注 (only from the middle of chapter 3 to chapter 37), 王弼. Later ones only when a reading is very widely quoted, by name. Modern scholars only in notes on wording, substitutions and manuscripts. 河上公 and 王弼 comment on the received wording: say so where it differs from the silk. 維基文庫's 指歸 has modern corrections in （）【】: do not quote those spots. 郭店 (about 300 BC) holds only part of the text (no chapter 38).

**Dating, checked 2026-12-30.** Tomb closed 168 BC. 甲本 writes 邦; 乙本 writes 國 instead but keeps 恆, so it is usually placed after 劉邦 became emperor and before 文帝. 北大漢簡: mid Western Han.

**Order and first page (Chris, 2026-12-30).** 老子 comes before 莊子 wherever the books are listed (the picker and search results follow the order of `books` in `chapters/index.json`), since it is the foundational text. A first-time visitor whose link names no chapter lands on 老子 38 (上德不德), where the first-visit guide starts; a returning reader opens where they left off, and a link to a chapter opens that chapter. This is a stopgap until Chris adds a homepage and an introduction to the project.

**Reader.** The heading of the chapter menu is the book picker (Chris, 2026-12-30): the book's title and section (老子's subtitle, in the same place as 莊子's 內篇) with a chevron, which drops down a list of every book in `chapters/index.json`, so a new book needs no page change. The current book is named only there. Picking a book lists its chapters and the menu stays open. It works by tap, click and keyboard (↑ ↓ Home End; Esc closes the list first, then the menu). 老子 chapters are a grid of familiar numbers in silk order. The chapter title is the opening words, with 今本第N章 beside it. Files: `src/laozi-NN.txt`, `src/meta-laozi-NN.json`, `chapters/laozi-NN.json`, id `laoziNN`; add the chapter to the book's `chapters` in `chapters/index.json`. Sources go in `sources/laozi/`.

**Chapter 38** (approved and published 2026-12-30): 10 sentences, 6 disputed (不德; 無以為/無不為 and the missing 下德 sentence; 有以為; 攘臂而乃之; 失道而后德; 前識). Zhuyin exceptions: 句 ㄏㄡˋ, 乃 ㄖㄥˊ, 罷 ㄅㄧˇ.

**Chapters 39, 41, 40, 42, 43, 44** (published 2026-12-30): 34 sentences, 20 disputed. Text settled again on 2026-12-30 by the procedure above, with chapter 38: 校字 in 38 (義), 39 (欮; 穀), 41 (以), 42 (唯, 穀). Second pass the same day for the characters recovered in 2014: 38 亓厚不; 39 已靈; 40 生; 41 揄, 段 (not 褒); 42 萬物, 是故人之所教, 義而, 死, 為學; 43 柔, 之至, 益, 下希能及之. 44 has none.
- Disputed: 39, 5 of 8 (the missing 萬物 lines and 正/貞; 毋已/無以; 非也; 數輿; 不欲). 41, 6 of 10 (堇; 類; 建德如揄; 免成; 道段 and 天象; 善始且善成). 40, 2 of 3 (反; 有生於无). 42, 4 of 6 (一二三; 中氣; 夕義而教人; 學父). 43, 1 of 4 (无有入於). 44, 2 of 3 (得與亡; 甚愛, 大費).
- Zhuyin exceptions (the character is read as the word meant): 浴 ㄍㄨˇ, 蓮 ㄌㄧㄝˋ, 堇 ㄑㄧㄣˊ, 費 ㄇㄟˋ, 免 ㄨㄢˇ, 欮 ㄐㄩㄝˊ, 亞 ㄨˋ, 云 ㄙㄨㄣˇ, 夕 ㄧˋ, 揄 ㄊㄡ. (段 keeps its own ㄉㄨㄢˋ; see 疑為誤字 above.)
- Seen on the photographs: 維基文庫 prints 毌 where the silk has 毋, and 無 where it has 无; in 39 the silk itself writes 浴 in one place and 谷 in another. In 40 we first took 有﹦於无 for a slip that left out 生; 2014 points out that the upper part of 生 is still visible, so there is no slip. (A real omission by the scribe would be supplied in 〔 〕, with a note that nothing is torn there.)

**Chapters 45 to 50** (published 2026-12-30): 27 sentences, 16 disputed. 校字 in 45 (拙), 47 (𧠹; 籋 twice), 49 (𦔻, 欱), 50 (椯). Characters recovered in 2014: 45 用不窮, 大, 大直如屈, 大𦀚如; 46 莫, 於欲利, 故知足之足恆; 47 以; 48 為也, 𦔻人之, 有不, 下矣; 49 𦔻, 德, 人皆, 之; 50 出, 徒十又三, 死, 夫, 刃, 夫何故, 死地焉也.
- Disputed: 45, 3 of 5 (大𦀚如絀/大辯若訥; 勝; 正). 46, 2 of 4 (生於郊; the 可欲 line). 47, 1 of 3 (不見而名). 48, 2 of 4 (聞道者日云; 无不為/無以為). 49, 4 of 5 (恆无心/無常心; 善之 and 德/得; 欱欱, 渾心; 咳). 50, 4 of 6 (出生入死; 十有三; 生生 without 之厚; 不辟 and 被).
- Zhuyin exceptions: 朕 ㄕㄥˋ, 炅 ㄖㄜˋ, 云 ㄙㄨㄣˇ, 省 and 生 (百省, 百生) ㄒㄧㄥˋ, 欱 ㄒㄧˋ, 𦔻 ㄕㄥˋ, 咳 ㄏㄞˊ, 𧠹 ㄎㄨㄟ, 籋 ㄇㄧˊ, 僮 ㄉㄨㄥˋ, 椯 ㄔㄨㄞˇ, 蚤 ㄓㄠˇ, 𦀚 ㄧㄥˊ, 有 ㄧㄡˋ (48, 50). No card: 欮, 欱, 椯, 𦀚 (no 教育部 entry). 𦔻 borrows the card of 聖, 𧠹 that of 窺.
- Repeat marks: 48 云; 49 欱; 50 生 (twice).
- 正 is "head" in 45 and "level and true" in 39, because 河上公 reads it differently; the notes say so. 取 in 48 is 治 (河上公). "常 replaced 恆 because of the name of 劉恆" is written as the usual explanation, never as a fact.
- Characters from U+20000 up (𦔻, 𧠹, 𡩫, 𦀚, 𠎿, 𧒒) come from a second bundled font, `fonts/tw-kai-extb-subset.woff2`, built by the same `src/subset_font.py`.
- Only 甲本, 傅奕本 and 王弼本 fill gaps. 郭店 readings come from the 2011 edition (陳偉、彭浩主編《楚地出土戰國簡冊合集（一）郭店楚墓竹書》, 文物出版社, 2011), 北大漢簡 readings only from named scholars' papers that were opened.
- **郭店, how to use it (Chris, 2026-12-31): a check only.** Its words never go into the text and never fill a gap. A note mentions it where it differs from a fill, or bears on a disputed reading, and credits the edition: 「據2011年《郭店楚墓竹書》整理本」 / "the 2011 edition of the Guodian bamboo slips". There 整理者 means the first editors (1998) and 裘按 means 裘錫圭: name them, since the 2011 editors often differ. Single readings in our own words only; the book is all rights reserved. Where scholars disagree, say so. In the 德經 it covers 40, 41 (end lost), 44, 45, 46 (second half), 48 (first half), 52 (middle), 54, 55, 56, 57, 59, 63 (short form), 64 (second half twice) and 66; nothing of 38, 39, 42, 43, 47, 49 to 51, 53, 58, 60 to 62 and 65 to 81 except 66. In the 道經: 2, 5 (middle), 9, 13, 15, 16 (first half), 17, 18, 19, 20 (opening), 25, 30, 31, 32, 35, 37. All 德經 notes were checked against the book on 2026-12-31.
- Anonymous web editions are not used, not even as pointers in a note.
- Quotation check, run for every chapter: `python3 -I src/check_quotes.py src/laozi-NN.txt sources/laozi/*.txt` lists each 「…」 of four or more characters that is in none of the source files. Look at each by hand (our own phrasing and quotations of the text itself also show up).
- Test the layout at phone width in every chapter, with zhuyin on: a chapter whose lines have no `~` (42, 43) once ran off the right edge.

**Chapters 51 to 56** (published 2026-12-30): 33 sentences, 19 disputed. Text compared in 維基文庫, 1980 and 2014, with the photographs for the rare characters. Characters only 2014 reads are printed without 〔 〕 and credited in the 校字 line.
- Disputed: 51, 3 of 5 (器成/勢成; 爵/命; who does it all, and 亭 毒). 52, 5 of 6. 53, 4 of 5 (佗/施; 𠎿/徑; 除; 盜竽/盜夸). 54, 2 of 4 (what is 建 and 抱; 以身觀身). 55, 3 of 7 (朘怒; 和曰常, 祥, 強; 不道蚤已, added 2027-01-01 to match 30). 56, 2 of 6 (弗言; 玄同).
- 校字: 51 (a stray 故, not printed; 育; 之心), 52 (㙂; 事, 冬; 曰; the last sentence), 53 (佗; 𠎿; 芜; 猒, 有; 竽), 54 (不拔，善抱者不脫; 夆, 溥; 此), 55 (𧒒, 癘; 嚘, 至也; 曰 twice; 壯), 56 (㙂, 塵, 兌; 不可, 疏; 不可).
- Zhuyin exceptions: 㙂 ㄉㄨㄟˋ, 佁 ㄉㄞˋ, 冬 ㄓㄨㄥ, 堇 ㄑㄧㄣˊ, 佗 ㄧˇ, 𠎿 ㄐㄧㄥˋ, 芜 ㄨˊ, 齎 ㄗ, 夆 ㄈㄥ, 茲 ㄗㄞ, 癘 ㄔㄞˋ, 赫 ㄕˋ, 孟 ㄇㄥˇ, 朘 ㄗㄨㄟ, 𧒒 ㄈㄥ, 兌 (= 銳, 56) ㄖㄨㄟˋ. No card: 𠎿, 夆. 㙂 borrows the card of 兌, 芜 of 蕪, 𧒒 of 蜂.
- 㙂 (openings, 孔竅) and 兌 (= 銳, sharpness) are two words in 56, and copy B writes them differently. 玄 is "dark" in 玄德 and 玄同.
- 52 齊亓事，冬身不棘 (reopened and decided with Chris, 2026-12-31; replaces an earlier choice of 救): the translation follows the silk's own characters. 齊 is read as written, ㄑㄧˊ "make even, keep level"; 棘 is "urgent, hard pressed" (2014 reads 棘 so, and allows 齊 as written, 使事情齊同; "keep level" is our wording). 齊 keeps the label 或通假：齊 → 濟, because 甲本 and all received texts have 濟 (§5a: a loan that competes with reading the character as written). 爭議 gives both sides without arguing for either, names the difficulty (closing and opening both end well), and says that nobody has settled the line. The sense that joins the two lines is this book's own inference and is called so; never credit it to 河上公, who takes the opening as looking at desires.
- 46, 57, 76: a few near-parallel lines are not lined up, because their halves differ by more than one character. Settled 2026-12-31: no exceptions by chapter.
- 54: copy B's gap is too short for 以鄉觀鄉, which we still fill from 甲本 by the fixed rule and say so; likewise the 也 in 51 生而弗有也.
- Repeat marks: 55 不道 (the phrase); 56 言.

**Chapters 57 to 62** (published 2026-12-30): 29 sentences, 21 disputed. Text settled from 維基文庫, 1980, 2014 and the photographs before annotating, as for 51 to 56.
- Disputed: 57, 3 of 4 (之 = 治/持; 奇物, 法物; 欲不欲/無欲). 58, 5 of 5 (國/邦 and 夬夬; 極; 无正; who is astray; 廉). 59, 4 of 5 (嗇; 服; 有國之母; 氐/蒂). 60, 2 of 4 (不傷人/弗傷; who the two are and where 德 goes). 61, 3 of 6 (交, and how 天下之牝 and 天下之交 divide; 於; the second 取). 62, 4 of 5 (注/奧, 所保; 市尊/尊行; 共之璧, to whom it is offered; 不胃/不日).
- 校字: 57 s3, s4; 58 all five (閔, written 門 with 糸 inside; the skipped words in 福禍; 復為奇; 人, 𢘻; 劌); 59 s2 to s5 (探, 氐); 60 s3, s4; 61 s1, s4 to s6 (并); 62 s1 (𤨷, 保), s4, s5 (the character between 此 and 何 is there but unreadable: 者 is our fill).
- 58: no words were torn away between the two 福 lines; the scribe skipped them, and 妖 too. Both are still filled in 〔 〕, with a note that says so.
- Zhuyin exceptions: 之 (= 治) ㄓˋ, 畸 ㄑㄧˊ, 才 (= 哉) ㄗㄞ, 又 (= 有) ㄧㄡˇ, 夬 ㄑㄩㄝ, 𢘻 ㄇㄧˊ, 兼 (58) ㄌㄧㄢˊ, 紲 ㄙˋ, 眺 ㄧㄠˋ, 探 ㄕㄣ, 朕 ㄕㄥˋ, 注 ㄓㄨˇ, 𤨷 ㄅㄠˇ, 賀 ㄐㄧㄚ, 𦔻 ㄕㄥˋ. (鄉 keeps ㄒㄧㄤ: a possible slip for 卿, see 疑為誤字.) No card: 𢘻 (the 教育部 lists it only as a variant of 悉, another word). 𤨷 borrows the card of 寶.
- Repeat marks: 58 閔, 屯, 察; 59 蚤服, 重積, 不克, 莫知亓極, 有國 (phrases); 61 小國; 62 人.
- 畸 (57) and 奇 (58) are one word, "strange", and the notes point to each other.

**Chapters 63, 64, 65, 66, 80, 81** (published 2026-12-30): 32 sentences, 15 disputed. Text settled from 維基文庫, 1980, 2014 and the photographs as above. In the silk, 80 and 81 follow 66; 67 comes after 81.
- Disputed: 63, 4 of 7 (大小多少 and 報怨以德; 不為大; 多難; 猷難之). 64, 3 of 9 (百千之高 against 千里之行, 𥸕土; 學不學 and 復…所過; 能輔). 65, 3 of 5 (愚; 以不知知國; 反). 66, 1 of 4 (民弗害). 80, 1 of 4 (十百人器; 遠徙 without 不). 81, 3 of 3 (多/辯; 既; 人之道).
- 校字: 63 s1 (事), s4 (難作, 作), s7 (猷); 64 s3 (𥸕, 千, 下), s5 (也); 65 s1 (愚), s4 (稽); 66 s1 (王, 善), s4 (以); 80 s4 (鄰).
- 64: copy B's opening is lost for an unknown length, and no known copy's wording is sure to fit it. It is still filled by the fixed rule, with a note that says so. 千 is clear on the photograph and is translated as it stands.
- A fill that runs over several sentences must be closed and opened again in each `T:` line (`〔…〕。` / `〔…〕`): `build.py` starts each sentence outside a fill and reports no error.
- Zhuyin exceptions: 冬 ㄓㄨㄥ, 若 (= 諾, 63) ㄋㄨㄛˋ, 𥸕 ㄌㄟˊ, 浴 ㄍㄨˇ, 誰 (= 推) ㄊㄨㄟ, 又 (= 有) ㄧㄡˇ, 𦔻 ㄕㄥˋ. 𥸕 borrows the card of 蔂.
- Repeat marks: 65 知國, 玄德 (phrases); 81 美, 博, 多.
- Long lines without punctuation get a `~` too, so that they fold on a phone (使有十百人器~而勿用).

**Chapters 67 to 72** (published 2026-12-30): 20 sentences, 14 disputed. Text settled from 維基文庫, 1980, 2014 and the photographs as above. In the silk they follow 81. No character here is recovered by 2014 alone.
- Disputed: 67, 4 of 6 (大 and 肖; the cause runs the other way in copy B, 不宵 → 大; 成器長/成事長; 建, 如 and 垣). 68, 1 of 2 (肥天，古之極也). 69, 3 of 4 (行 and 乃; 無敵/輕敵; 哀). 70, 2 of 3 (who is 无知; 則我貴/則我者貴). 71, 2 of 2 (知不知; 病病). 72, 2 of 3 (畏/威; whose 居 and 生, 狎/狹).
- 校字: 67 s3 (𤥯), s4 and s5 (男); 69 s3 (無, 𤥯, a crossed-out character); 72 s1 (the repeat mark after 畏), s2 (𠇺).
- 男 in 67 (and 73) is how the silk's 勇 looks: 2014 prints 男, 1980 勇. We print 男, label it 異體字 and read it ㄩㄥˇ. 敢 in 檢，敢能廣 is a possible slip for 故: labelled 疑為誤字 and read ㄍㄢˇ as printed. 無 in 69 s3 is written in full on the silk, unlike the other 无.
- 72 s2: 王弼, 河上公 and 嚴遵 all take 亓 as one's own, so the translation does; "the people's" is only mentioned.
- 三寶 in English: tender care, sparing use, not daring to go ahead of all under heaven.
- Zhuyin exceptions: 宵 ㄒㄧㄠˋ, 市 ㄔˊ, 茲 ㄘˊ, 檢 ㄐㄧㄢˇ, 男 ㄩㄥˇ, 敢 ㄍㄨˋ, 單 ㄓㄢˋ, 朕 ㄕㄥˋ, 肥 ㄆㄟˋ, 又 ㄧㄡˇ, 乃 ㄖㄥˊ, 依 ㄞ, 畏 (= 威) ㄨㄟ, 罷 ㄅㄧˇ. 𤥯 borrows the card of 寶, 𠇺 that of 狎.
- Repeat marks: 67 大; 69 無敵 (phrase); 70 知; 71 知, 病; 72 畏.

**Chapters 73 to 79** (published 2026-12-30; the end of the 德經): 28 sentences, 16 disputed. Text settled from 維基文庫, 1980, 2014 and the photographs as above.
- Disputed: 73, 3 of 4 (兩者; the missing 猶難之 line; 單 = 戰 or 爭, 坦/繟/默). 74, 2 of 4 (畸 and who kills; 司殺者). 75, 3 of 4 (𨁑: 稅/隧; 有以為/有為; whose 求生). 76, 1 of 4 (兢/兵/共/折). 77, 3 of 4 (張弓; 奉於天/奉天下; 弗又/不恃). 78, 2 of 4 (水/柔; 訽/垢). 79, 2 of 4 (左/右 tally; 徹).
- 校字: 73 s1 (男), s4 (𧙔); 74 s1 (䂂, a blotted 畏); 75 s1 (𨁑); 76 s1 (恆, 椊, 𣒞); 77 s3 (者); 78 s1 (無), s2 (莫), s3 (訽); 79 s3 (勶), s4 (人). Only 2014 reads 莫 and 人.
- 75 s1 is a real split: 1980 reads 𨁑 as 稅, tax; 2014, after 裘錫圭, as 隧, "ways of getting food". The book follows 稅 with the early commentators and says that neither silk copy has 上 "those above" here.
- 76: the character before 信 is 骨 + 恆, in no dictionary and not typable: 恆 is printed, marked 存疑, and glossed "stiff" as a guess. 兢 is read provisionally as 㮓 "come to an end" (1980); 2014 leaves it open.
- 單 in 73 s3 stands for two words, 戰 and 坦. 78 s1 writes 無 in full, like 69 s3.
- Fills longer than the gap, kept by the rule and said so: 74 吾將, 77 有以取, 78 也, 79 夫. In 78 the fills combine 甲本 with 傅奕本 (而攻, 先; 之能); the note names both.
- Zhuyin exceptions: 男 ㄩㄥˇ, 栝 ㄏㄨㄛˊ, 亞 ㄨˋ, 單 ㄓㄢˋ and ㄊㄢˇ, 朕 ㄕㄥˋ, 𧙔 ㄏㄨㄟ, 䂂 ㄐㄩˋ, 畸 ㄑㄧˊ, 又 ㄧㄡˇ, 𨁑 ㄕㄨㄟˋ, 生 (百生) ㄒㄧㄥˋ, 信 ㄕㄣ, 椊 ㄘㄨㄟˋ, 𣒞 ㄎㄨ, 兢 ㄍㄥˋ, 酉 ㄧㄡˊ, 印 ㄧˋ, 云 ㄙㄨㄣˇ, 訽 ㄍㄡˋ, 禾 ㄏㄜˊ, 芥 ㄑㄧˋ, 勶 ㄔㄜˋ, 𦔻 ㄕㄥˋ. Cards borrowed: 𧙔 恢, 䂂 懼, 椊 脆, 𣒞 枯, 勶 徹, 訽 詬. No card: 㮓, 𨁑 (its card shows 稅 as a possible loan and must not repeat it as its own meaning).
- Repeat marks: 73 𧙔.
- After 79 the silk has the title 《德》 and the scribe's count 三千卌一 (3,041); the chapter `source` note says so.

**Chapters 1 to 6** (published 2026-12-31; the start of the 道經): 25 sentences, 22 disputed. Text settled from 維基文庫, 1980, 2014 and the photographs as above; the three agree on every character of copy B here except spelling.
- Disputed: 1, 5 of 5 (可道 and 恆; where 无名/有名 is divided; where 无欲/有欲 is divided, 噭, 亓; 兩者 and 同; 玄). 2, 4 of 5 (why beauty is ugly; 盈/傾; 始/辭; what does not leave). 3, 3 of 3 (見, and who is not disordered; whose heart; 使夫知不敢弗為). 4, 4 of 5 (沖; who does the four things; 或存; 吾 and what is not known). 5, 3 of 4 (不仁 and 芻狗; 橐籥; 聞/言, 數, 中). 6, 3 of 3 (谷神 and 玄牝; the gate; 堇).
- 校字: 4 s3 (塵), s4 (佁, written mirror-reversed); 6 s3 (縣, marked 存疑).
- Fills, all from 甲本: 1 s1, s3; 2 s2; 5 s1.
- 無欲 and 無名 are read as units, because the silk has 也 after 欲. The division after 無 and 有 (司馬光, 蘇轍, 林希逸) is in 爭議.
- 3 s3 is divided 使夫知不敢、弗為而已 with 2014, and 知 is the verb. 王弼 and 河上公 comment on another wording there.
- 5 芻狗 is "straw dogs", after 莊子 and 淮南子, against 王弼 and 河上公 (grass and dogs). The note says so openly. 不仁 follows 王弼 and 河上公.
- 6 堇 is "toil", as in 52, though 1980 and 2014 prefer "used up". 2 盈 "fill" is the book's own reading, and the note says so.
- Left open in the translation because the silk leaves them open: 亓 in 1 s3 and 3 s2, 兩者 in 1 s4, the subject of 4 s3, 中 in 5 s4, who does not toil in 6 s3.
- Zhuyin exceptions: 眇 ㄇㄧㄠˋ, 又 ㄧㄡˇ, 亞 ㄜˋ, 昔 ㄗㄨㄛˋ, 兌 ㄖㄨㄟˋ, 佁 ㄙˋ, 淈 ㄑㄩ, 浴 ㄍㄨˇ, 縣 ㄇㄧㄢˊ, 堇 ㄑㄧㄣˊ, 𦔻 ㄕㄥˋ.
- Repeat marks: 6 玄牝, 縣.
- 郭店 covers only 2 and the 天地之間 lines of 5 here.

**Chapters 7 to 12** (published 2026-12-31): 25 sentences, 19 disputed. Text settled from 維基文庫, 1980, 2014 and the photographs as above. No character is recovered by 2014 alone, and there is no 疑為誤字.
- Disputed: 7, 1 of 4 (私). 8, 3 of 4 (上善; 有爭/有靜/不爭; whom the seven lines describe, 善, 予善天). 9, 2 of 4 (持, 盈; 允). 10, 7 of 7 (載營魄 and 一; 摶/專; 鑒/覽; 毋以知; 天門; 毋以知 or 為; who does it). 11, 4 of 4 (當无，有 or 當无有; 有 and 无). 12, 2 of 2 (blind, 行妨; whose belly).
- 校字: 7 s2 (生), s3 (the extra clause); 9 s1 (㨁), s2 (𢵦); 10 s1 (𥙃), s2 (槫, 存疑); 11 s2 (𡑋, 存疑), s3 (鑿); 12 s1 (a blotted character after 貨, not printed).
- 7 s3: the scribe wrote 外亓身而身先 by mistake (1980 and 2014). It is clear on the silk, so it is printed and translated, and 字詞 tells the reader how to skip it. Not a 疑為誤字, which is for single characters. (The stray 故 of 51 is not printed: only ink offset shows it, and only 2014 reads it.)
- 8 s2: 爭 is read 靜 ㄐㄧㄥˋ with copy A and labelled 或通假; 夫唯不爭 at the end speaks for 不爭, and the note says so.
- 9 允 is read 銳, and 揣 "hammer". 10 follows the silk in 玄監 (鑒, mirror), 槫 (摶) and the second 能毋以知乎.
- 11 is divided 當亓无，有車之用也 with 2014; 1980 has 當其无有，車之用也. No early commentator says where to pause.
- Fill, from 甲本: 12 聾.
- Zhuyin exceptions: 㨁 ㄔˊ, 𢵦 ㄔㄨㄞˇ, 允 ㄖㄨㄟˋ, 亞 ㄨˋ, 爭 (8 s2) ㄐㄧㄥˋ, 戴 ㄗㄞˋ, 𥙃 ㄆㄛˋ, 槫 ㄊㄨㄢˊ, 栝 ㄏㄨㄛˊ, 𡑋 ㄕㄢ, 臘 ㄌㄧㄝˋ, 仿 ㄈㄤˊ, 𦔻 ㄕㄥˋ. No card: 㨁, 𢵦, 𥙃, 槫, 𡑋 (the card shows the word meant).
- Repeat marks: 8 水.
- 郭店 covers only 9 here.

**Chapters 13 to 18** (published 2026-12-31): 25 sentences, 20 disputed. Text settled from 維基文庫, 1980, 2014 and the photographs as above. One 疑為誤字: 15 女 → 安.
- Disputed: 13, 4 of 4 (寵辱 and 貴大患若身; what 為下 is; 無身; 貴為身於為天下). 14, 3 of 6 (which name goes with which sense; 謬 and 忽; 今 or 古). 15, 4 of 6 (為道 or 為士; 客 or 容; 女 as 如 or 安; 𧝬而不成). 16, 4 of 4 (極 and 篤; 天物, 夫物 or 天道; 命; 容 and 王). 17, 3 of 3 (大上; 安; 猷, and who says 我自然). 18, 2 of 2 (安; the same).
- 校字: 14 s1 (捪; a blotted 聽 before it, not printed), s2 (𦀲), s4 (沕); 15 s1 (善, 存疑), s3 (渙, 鄰), s4 (湷, 𣼥), s5 (女), s6 (𧝬, 存疑; a clause the scribe left out); 16 s2 (𥘟), s4 (久, left out by the scribe); 18 s1 (大, read by 2014 alone), s2 (昏, 存疑: the silk's form, 問 over 心, cannot be typed).
- 女 in 15 s5 is a possible slip for 安 (Chris, 2026-12-31): printed and read ㄋㄩˇ, translated "at rest"; 爭議 keeps 如 "if" as the other view. 女 in 13 s4 stays a loan for 如 "then" (或通假).
- 安 in 17 and 18 is "then", with no label (the dictionary lists 安 itself in this sense); "how" is the other view. Keep both chapters the same.
- 14 s3: 謬 and 忽 are taken as written, because no edition says what word 謬 stands for.
- 𥘟 (魂) and 𧝬 (敝) are 異體字, and their cards show those words (`VAR` in build_dict.py).
- Fills. From 甲本: 13 矣, 14 名, 15 不 and 夫唯不欲, 16 王乃, 17 之 and 次, 18 偽. From 王弼: 15 盈, 16 久. From 傅奕: 15 善. In 15 夫唯不欲盈 and 16 久 nothing is torn: the scribe left them out.
- Zhuyin exceptions: 弄 ㄔㄨㄥˇ, 橐 ㄊㄨㄛ, 女 (13) ㄖㄨˊ, 捪 ㄇㄧㄣˊ, 計 ㄐㄧㄝˊ, 𦀲 ㄏㄨㄣˋ, 尋 ㄕㄥˊ, 沕 ㄏㄨ, 望 ㄏㄨㄤˇ, 眇 ㄇㄧㄠˋ, 志 ㄕˋ, 嚴 ㄧㄢˇ, 澤 ㄕˋ, 沌 ㄉㄨㄣ, 湷 ㄉㄨㄣˋ, 𣼥 ㄎㄨㄤˋ, 浴 ㄍㄨˇ, 重 ㄉㄨㄥˋ, 𧝬 ㄅㄧˋ, 督 ㄉㄨˇ, 旁 ㄅㄧㄥˋ, 𥘟 ㄏㄨㄣˊ, 芒 ㄨㄤˋ, 又 ㄧㄡˇ, 母 ㄨˇ. No card: 捪, 𦀲, 湷, 𣼥.
- Repeat marks: 14 一, 尋; 16 𥘟, 靜, 復命, 芒, 容, 公, 王 (lost), 天, 道.
- 郭店 covers 13, 15 to 18 here, not 14.

**Chapters 19 to 24** (published 2026-12-31, in silk order 19, 20, 21, 24, 22, 23): 35 sentences, 28 disputed. Text settled from 維基文庫, 1980, 2014 and the photographs as above. No 疑為誤字.
- Disputed: 19, 2 of 3 (what is to be given up, and the slips' different three lines; 文 and 令之有所屬). 20, 9 of 12 (whether 絕學无憂 belongs to 19; 呵 or 阿; 未咳; 遺; the "fool"; 海 or 晦; 食母). 21, 6 of 6 (孔 and 容; 道之物; 精 or 情; 眾父; 以此). 24, 4 of 4 (炊; 贅行; 有欲者 or 有道者). 22, 4 of 5 (a law of things or advice; 牧 or 式, and 一; 幾語才). 23, 3 of 5 (希言; 德 as 得 or virtue; who gains and loses).
- 校字: 19 s3 (厶, 存疑); 20 s5 (巸), s6 (𠧞, 存疑), s7 and s8 (獨遺 and 我, left out by the scribe; 湷), s9 (昏, the form 問 over 心, as in 18), s10 (沕), s11 (門, a stray character that is printed, with a note to skip it; 元); 21 s2 and s3 (沕); 24 s3 (𥺌); 22 s1 (𧝬, 存疑); 23 s2 (𦾑, 存疑).
- Words the book reads: 炊 as 吹 (或通假, uncertain, the note says so), 請 as 精 (或通假; 2014 reads 情), 幼 as 窈, 幾 as 豈, 德 in 23 as 得 (certain only in 德之). 20 門 is not a 疑為誤字: it is an extra character, not a wrong one.
- 𠧞 (兆) and 𥺌 (餘) are 異體字, and their cards show those words (`VAR` in build_dict.py).
- Fills: 20 獨遺 and 我 from 甲本. Nothing is torn there: the scribe jumped from one 我 to the next.
- Zhuyin exceptions: 亞 ㄜˋ (20) and ㄨˋ (24), 佁 ㄙˋ, 元 ㄨㄢˊ, 兄 ㄎㄨㄤˋ, 冬 ㄓㄨㄥ, 又 ㄧㄡˇ, 咳 ㄏㄞˊ, 巸 ㄒㄧ, 幼 ㄧㄠˇ, 幾 ㄑㄧˇ, 才 ㄗㄞ, 望 ㄏㄨㄤˇ, 汪 ㄨㄤˇ, 沕 ㄏㄨ, 湷 ㄉㄨㄣˋ, 請 ㄐㄧㄥ, 鄉 ㄒㄧㄤˇ, 鬻 ㄙㄨˊ, 𠧞 ㄓㄠˋ, 𥺌 ㄩˊ, 𦾑 ㄆㄧㄠ, 𧝬 ㄅㄧˋ. No card: 巸, 湷, 𦾑.
- Repeat marks: 20 巸, 湷, 昭 and the other doubled words; 21 沕, which ends one sentence and opens the next.
- 郭店 covers 19 (its lines differ, given neutrally in 爭議) and only the opening of 20; not 21 to 24.

**Chapters 25 to 30** (published 2027-01-01): 30 sentences, 25 disputed. Text settled from 維基文庫, 1980, 2014 and the photographs as above. No 疑為誤字.
- Disputed: 25, 5 of 6 (all but s3; what 有物昆成 is; 母; whether 大, 筮, 遠, 反 move or only describe; 王 or 人; 自然). 26, 4 of 5 (甾重, a cart or a figure; 環官 and 昭若; 輕於天下; 本 or 臣). 27, 4 of 4 (which skill the five lines mean; 曳明; who teaches whom, and 資; a fault or the highest conduct). 28, 4 of 4, one sentence to a strophe (雞 as 溪 or 奚; 辱, soiled or disgraced; whether the third strophe is early, and 貸; 用, 大制 and 夫). 29, 3 of 5 (s1, s2, s4). 30, 5 of 6 (all but s3; 還; 取強; 毋得已居; 不道蚤已). Chapter 55 ends with the lines of 30 s6, and its last sentence has been marked too since 31 to 37 went in (林希逸 and 葉夢得 comment on it there).
- 校字: 25 s2 (𪻞, 存疑), s5 (王, clear on the photograph); 26 s1 and s5 (趮, 存疑); 27 s1 (檮, 策, 𦄿; a cancelled 數 before 閉 is not printed), s2 (㤹); 28 s1 (离; 歸 and 兒 read by 2014; the gap before 兒 has room for two characters); 29 s4 (䂳; 或吹，或強 left out by the scribe); 30 s5 (不 left out by the scribe).
- Words the book reads: 昆 as 混, 國 as 域, 官 as 館, 昭 as 超, 曳 as 襲, 已 in 29 as 矣 (all 或通假), 達 as 轍, 適 as 謫, 籥 as 鑰, 雞 as 溪, 貸 as 忒, 隋 as 隨, 陪 as 培, 諸 as 奢. 環 in 26 as "ringed round" is the book's own reading. 26 於 is "before, in the eyes of" (韓非子, 想爾注), not "than". 30 還 comes back on the doer (想爾注), against 王弼 and 河上公; 30 毋得已居 follows 2014 (已 as 以), against the commentators. Each note says so.
- 𦄿 (纆) is a 異體字, and its card shows that word (`VAR` in build_dict.py).
- Fills. From 甲本: 28 嬰, 知; 29 天下而為之吾見亓弗; 30 所居楚, 而, 不. From 王弼: 30 事好還, 師之, 勿. From 傅奕: 29 或吹，或強.
- Zhuyin exceptions: 㤹 ㄐㄧㄡˋ, 䂳 ㄘㄨㄛˋ, 冬 ㄓㄨㄥ, 國 ㄩˋ, 官 ㄍㄨㄢˇ, 昆 ㄏㄨㄣˋ, 昭 ㄔㄠ, 曳 ㄒㄧˊ, 檮 ㄔㄡˊ, 浴 ㄍㄨˇ, 眇 ㄇㄧㄠˋ, 离 ㄌㄧˊ, 蕭 ㄐㄧˊ, 諸 ㄕㄜ, 迹 ㄐㄧ, 達 ㄔㄜˋ, 適 ㄓㄜˊ, 雞 ㄒㄧ, 𦄿 ㄇㄛˋ, 𦔻 ㄕㄥˋ, 𪻞 ㄍㄞˇ. No card: 𪻞, 㤹, 离, 䂳.
- Repeat marks: 25 筮, 遠, 大; 26 若; 27 善人; 28 the 恆德 lines; 30 不道.
- 郭店 covers 25 and the upper and middle part of 30; not 26 to 29.

**Chapters 31 to 37** (published 2027-01-01): 28 sentences, 22 disputed. The 道經, and with it the whole 老子, is complete. Text settled as above. No 疑為誤字.
- Disputed: 31, 4 of 6 (有欲者 or 有道者; 銛𢤱; what is not to be 美; 立 as 蒞 or 泣). 32, 4 of 5 (道恆无名; 俞 and what is 均; 始制有名; what is the sea and what the streams). 33, 2 of 4 (強行; 所, and 忘 or 亡). 34, 3 of 4 (all but s3; flooding or floating, 左右; 恆无欲也 and the line that stands twice; 大). 35, 4 of 4 (執 or 設, 安平大; 樂與餌; how far 曰 reaches; 不足). 36, 2 of 2 (古 as 固, a stratagem or a law of things, 微明; 利器). 37, 3 of 3 (无名 or 無為; 欲作 and who 吾 is; 辱, 欲 or 足).
- 校字: 31 s3 (𢤱, worn but recognizable on the photograph; corrected 2027-01-01, the first look had taken the damaged 為 below it for this character), s6 (之, read by 2014; 戰 or 單); 34 s1 (事, read by 2014); 35 s4 (視, clear on the photograph); 36 s1 (㩉; a cancelled 張 before 強之 is not printed).
- Words the book reads: 𢤱 as 功, 上 in 上左 as 尚, 俞 as 逾, 命 as 名 (all 或通假), 依 as 哀, 立 as 蒞, 洛 as 露, 卑 as 譬, 渢 as 汎, 大 in 35 as 泰, 格 as 客, 㩉 as 翕, 古 as 固, 與 in 36 as 舉, 說 as 脫, 闐 as 鎮. Against the early commentators, and each note says so: 31 銛功 "keen and solid", said of weapons (裘錫圭, 2014), not 恬淡 "calm"; 31 蒞, not 泣; 33 忘 "forgotten" as written, not 亡; 37 辱 as written, not 欲.
- 37 道恆无名: the 1980 editors suspect a mistake for 無為, but allow that it was changed on purpose, and both silk copies have it, so there is no 疑為誤字 label; 爭議 gives both sides. 34 萬物歸焉而弗為主 stands twice: printed as it is.
- Fills, all from 甲本: 31 之故有欲者弗居, 君, 之, 上左喪事上右, 人眾以悲依, 戰; 32 民莫之, 道之; 34 而; 35 餌; 36 之.
- Zhuyin exceptions: 㩉 ㄒㄧˋ, 亞 ㄨˋ, 依 ㄞ, 卑 ㄆㄧˋ, 古 ㄍㄨˋ, 命 ㄇㄧㄥˊ, 唯 ㄙㄨㄟ, 朕 ㄕㄥˋ, 格 ㄎㄜˋ, 洛 ㄌㄨˋ, 浴 ㄍㄨˇ, 渢 ㄈㄢˋ, 與 ㄐㄩˇ, 說 ㄊㄨㄛ, 闐 ㄓㄣˋ, 𢤱 ㄍㄨㄥ, 𦔻 ㄕㄥˋ. No card: 𢤱, 㩉.
- Repeat marks: 32 名, 知止; 35 往; 37 化, the whole of 闐之以无名之樸, 不辱.
- 郭店 covers the middle and end of 31, and 32, 35, 37; not 33, 34, 36. The silk ends with the title 道 and the count 2426.

## 12. Making a 老子 batch

What worked for the 德經, about six chapters at a time in silk order, one batch after another. Briefs and scripts: `src/laozi-batch/` (its README explains each file). In 維基文庫 page titles: 王弼 `道德經 (王弼本)`, 河上公 `老子河上公章句/上` (道經) and `/德經`, 想爾注 `老子想爾注`, 傅奕 `道德經古本篇`, 嚴遵 `老子指歸/卷N`, 韓非子 `韓非子/解老` and `/喻老`.

1. Fetch the sources and cut out the chapters. For the 道經 嚴遵 stops and 想爾注 begins in chapter 3.
2. **Settle the text before anyone annotates** (§11): compare 維基文庫, 1980 and 2014 for the whole batch, then the photographs. Comparing afterwards cost a full revision of 51 to 56. Note on the way every character that 1980 or 2014 marks 〈 〉 or calls a slip (誤, 訛, 脫, 衍 in the notes), for 疑為誤字, and mark true parallels with `=`. Write the results into a findings file for the annotators: single readings in our own words. Keep that file out of the repository if it holds more than that.
3. Annotators, then separate reviewers, two of each for six chapters or more. The briefs list the mistakes earlier reviews caught; give them from the start.
4. Add the 校字 lines, then the dictionary cards. Pull `main` before listing the missing cards, and never overwrite English that is already there. The word a loan stands for needs a card too.
5. Build, checks, fonts, layout test at phone width (§8, §11), publish, and send Chris the list of characters checked on the photographs. Record the batch at the end of §11 in the same form as the others.

Do not quote 維基文庫's 郭店 page: it is unproofread and names no source.

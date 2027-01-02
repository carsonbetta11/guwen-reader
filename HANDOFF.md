# Handoff guide

For anyone taking this project over: Chris after a long break, another person, or an AI tool that has never seen it. Everything needed to understand the project is in this repository or linked here. Written 2027-01-01.

## If you are Chris, coming back

1. Your site: https://carsonbetta11.github.io/guwen-reader/. Your files: https://github.com/carsonbetta11/guwen-reader.
2. Give your new AI tool this repository (connect it to your GitHub account, or download it with **Code → Download ZIP** and upload it) and say:
   > Read HANDOFF.md, ROADMAP.md and ANNOTATION_GUIDE.md in full before doing anything. Then tell me where the project stands and what you propose next.
3. Pick a tool that can open web pages, run scripts, look at images and publish to GitHub. Ask for the strongest model for chapters and text questions; a cheaper one is fine for design changes.
4. Keep your own copies of the three reference books (the 1980, 2014 and 2011 volumes under [Sources](#sources-and-what-each-is-for)). They are under copyright, so they are not in this repository.
5. A downloaded ZIP is also a complete backup. Make one now and then.

## What this is and why

A free reading site for the 老子 (Laozi, Daodejing) and the Inner Chapters of the 莊子, made from public sources, as a gift to the Taoist community and to learners of Chinese. It is meant to stay public. It is for intermediate to advanced learners: read a line, check the translation, go back, check the grammar notes, read it again.

Each sentence has zhuyin or pinyin, 白話, English, word notes (字詞), disputed readings (爭議), commentary (注疏) and dictionary cards. The text, translations and notes were written with AI (Claude), then checked by a separate AI review and by scripts. No human specialist has reviewed them.

Chris plans to write an introductory chapter and, some day, their own English translation of the 老子. Both are theirs to write: do not draft them.

## Where it stands

- 老子: complete. 81 chapters, 381 sentences, 263 marked disputed.
- 莊子: 逍遙遊, 齊物論, 養生主, 人間世 (433 sentences, 130 disputed). Not started: 德充符, 大宗師, 應帝王, then perhaps the 外篇 and 雜篇.

[ROADMAP.md](ROADMAP.md) is the live list of what comes next, ideas and open points. It is the one to trust if this page falls behind.

## Where everything is

| What | Where |
|---|---|
| The rules for text, notes, design and workflow (**the single source of truth**) | [ANNOTATION_GUIDE.md](ANNOTATION_GUIDE.md) |
| How printed characters and disputed readings are decided, in plain words | [METHOD.md](METHOD.md) |
| State, next steps, ideas | [ROADMAP.md](ROADMAP.md) |
| Page numbers in the printed books, open choices, working habits | [NOTES.md](NOTES.md) |
| Sources, their terms, and licences | [CREDITS.md](CREDITS.md), [LICENSE](LICENSE), `LICENSES/` |
| Fetched source texts, dictionary and font packages | `sources/` ([list](sources/README.md)) |
| The reader itself | `index.html`, `chapters/`, `fonts/`, `lib/`, `credits.html` |
| Files each chapter is written in, and the build and check scripts | `src/` (guide §1) |
| 老子 briefs for writers and reviewers, corrections made, accuracy checks | `src/laozi-batch/` |

## Sources and what each is for

Exact editions, links and terms are in [CREDITS.md](CREDITS.md).

**老子: the text**

| Source | Used for |
|---|---|
| 帛書乙本 (Mawangdui silk copy B) | The printed text, in its own order and spelling |
| 帛書甲本 (copy A) | First choice for filling gaps in copy B |
| "The 2014": 裘錫圭主編《長沙馬王堆漢墓簡帛集成》第四冊, 中華書局, 2014 | Highest weight where readings differ |
| "The 1980": 國家文物局古文獻研究室《馬王堆漢墓帛書〔壹〕》, 文物出版社, 1980 | Compared character by character. Its text is also [online at 中研院](https://w9.ihp.sinica.edu.tw/wenwu/posts/309) |
| 維基文庫 transcription | The other side of that comparison. Never used alone: it was wrong somewhere in every batch |
| Plate photographs on 維基文庫 | Rare or disputed characters. Last in weight |
| 王弼本, 傅奕本 | Filling gaps where copy A is broken too |
| 郭店 slips, from the 2011 edition 《楚地出土戰國簡冊合集（一）郭店楚墓竹書》 | A check on fills and notes only. Never printed |
| 北大漢簡 | Secondhand only; nothing may rest on it alone |

**老子: the readings**

| Source | Used for |
|---|---|
| 王弼, 河上公, 嚴遵 (德經 only), 韓非子〈解老〉〈喻老〉, 想爾注 (part of ch. 3 to 37) | The main early commentators the translation leans on |
| 李榮, 蘇轍, 司馬光, 林希逸, 彭耜, 焦竑, 王念孫 | Later readings, named |
| 淮南子, 呂氏春秋, 史記, 戰國策 and other early books | Quotations that bear on a line |

**莊子**

| Source | Used for |
|---|---|
| 維基文庫 received text, 《南華真經註疏》 | The printed text and its check |
| 郭象注, 成玄英疏, 陸德明《經典釋文》 | The readings the translation follows |
| 郭慶藩《集釋》, 王先謙《集解》, 羅勉道, 憨山, 吳澄, 林希逸, 焦竑, 王念孫, 褚伯秀, 王雱 | Later readings, named |

**Both**: 教育部《重編國語辭典修訂本》 for zhuyin and the dictionary cards; 全字庫正楷體 for the font.

## How to continue

1. Read the guide, and a finished chapter of the same book, before writing anything.
2. One batch or chapter at a time, each in a fresh conversation. Fetch sources into files with scripts; never type classical text or commentary from memory.
3. Follow guide §8 (any chapter), §3 and §3a (莊子 sources), §11 and §12 (老子).
4. **Always have a second AI, which did not write the notes, check them against the sources.** This is the main protection: accuracy has to come from the process, not depend on Chris checking it.
5. Before a design change, show Chris the plan. Any new feature needs its first-use help (guide §9). Fix layout problems with one general rule, not chapter by chapter.
6. Publish: commit and push to `main`, wait a few minutes, check the live page. Then update ROADMAP.md, the guide if a rule changed, and this page if the picture changed.

**Working with Chris:** they read modern Traditional Chinese well and are intermediate in classical Chinese. They are not a programmer: do the work for them, explain briefly, never ask them to run code. Accuracy comes first, and an official published reading counts for much more than an AI reading a photograph.

## Mistakes to expect

From the reviews so far; tell both the writer and the reviewer:

- A commentator put under the wrong view or the wrong line, or credited with more than they say.
- An early view left out (想爾注 most often).
- "All", "only", "earliest" or "has no such word" claimed without checking.
- A loan character missed or overstated.
- 白話 and English silently filling a gap in two different ways.
- English or a scholar's view drifting too close to a modern translation.

Rates from blind rechecks, and what has not been rechecked: `src/laozi-batch/blind-recheck/`.

## Practical traps

- **The site** is GitHub Pages from the root of `main`; it must stay turned on. The old name `zhuangzi-reader` is a small second repository that only forwards old links. Never put the reader in it, and never delete it.
- **Fonts:** rebuild them after any new characters, and commit `index.html` with them (guide §8, §9).
- **`chapters/index.json`:** edit as text; do not rewrite it with a JSON tool.
- **維基文庫** limits how fast pages can be fetched (guide §3). **ctext.org** blocks automated access; respect that.
- **Testing** so far has been in simulated browsers only.
- **Copyright:** never commit a modern translation, commentary, page image or an edition's notes. Cite single readings in your own words.
- **The repository is public:** commit nothing personal.

# Roadmap: where this project stands and what comes next

New to this project? Read [HANDOFF.md](HANDOFF.md) first. Last updated 2027-01-02. Update it whenever something below is finished, decided or dropped.

**What this is:** a free reading site for the 老子 and the 莊子, for intermediate to advanced learners of Chinese: https://carsonbetta11.github.io/guwen-reader/. Each sentence has zhuyin or pinyin, modern Chinese, English, word notes, disputed readings, commentary and dictionary cards. Everything needed to continue is in this repository.

## Where it stands

| Book | Done | Not started |
|---|---|---|
| 老子 (Mawangdui silk copy B) | complete: the 德經, chapters 38 to 81, and the 道經, chapters 1 to 37 (finished 2027-01-01) | |
| 莊子, Inner Chapters | 逍遙遊, 齊物論, 養生主, 人間世 | 德充符, 大宗師, 應帝王 |

The reader itself is complete: search, light and dark, a first-visit guide, phone and tablet layouts.

**The old address.** Until 2026-12-30 this repository was called `zhuangzi-reader`. A second, tiny repository now has that name and only sends visitors on to the same page and chapter here, so links people have already shared keep working. It must stay, with its GitHub Pages turned on. Never put the reader in it.

## Next, already agreed

- **A blind check of the four live 莊子 chapters, before 德充符**: about 40 random sentences, notes and grammar, by the method in `src/laozi-batch/blind-recheck/`. Recheck the rest only if it finds a real problem.
- **莊子**: 德充符, then 大宗師, then 應帝王.
- **Make the English notes match the Chinese** (asked 2027-01-01, not started): in 字詞, 注疏 and 爭議 of both books, the Chinese is sometimes much more detailed than the English.

All 老子 chapters are done. The work above starts when Chris says so.

Where rigor is concerned, the 老子 comes first (Chris, 2026-12-31): each word carries more weight there, the text draws more scrutiny, and printing silk copy B is a less usual choice.

## Ideas for later

Chris's own list. None of these has been started or designed.

- **The whole 莊子, at some point.** After the Inner Chapters, Chris also wants the 外篇 (15 chapters) and the 雜篇 (11), all 33 in the end.
- **An English mode for readers who don't know Chinese.** Chris's reasoning: even with an English translation of everything, the amount of Chinese on the screen would overwhelm someone who doesn't read it. For now the site stays aimed at learners.
  - *A first sketch by the AI, a proposal and not a decision:* a mode chosen on the first visit and switchable at any time. Menus, buttons and guide in English only; the English translation as the main text, with the Chinese smaller beside it and pinyin instead of zhuyin; tapping a sentence shows only the English notes, with 爭議 as "Disputed" and 注疏 as "Commentary". The present version stays as it is.
  - *The catch:* the English was written to help people read the Chinese, so it is faithful but plain. It would need a pass for flow, and some notes only make sense if you know the characters. Mock up one 老子 chapter for Chris before changing the site.
- **Vertical text.**
- **Other editions or versions of the 道德經.**
- **Perhaps the 論語.**
- **An introductory chapter, written by Chris: do not draft it.** It is to cover:
  - who Chris is, why they chose this project, and their method;
  - the sources used and how each was used, explained in full. For example, the site often says "the 1980" and "the 2014" without saying what they are: 國家文物局古文獻研究室《馬王堆漢墓帛書〔壹〕》 (文物出版社, 1980), the official transcription of the Mawangdui silk manuscripts, and 裘錫圭主編《長沙馬王堆漢墓簡帛集成》 (中華書局, 2014), a later re-edition with new photographs and readings ([CREDITS.md](CREDITS.md) has the full list of sources);
  - the 老子's arrangement, order and title;
  - that the two books work differently: the 老子 starts from an excavated manuscript, the 莊子 from the received text and its commentaries.
- **Chris's own English translation of the 老子.** Chris will write it: do not draft it. The English on the site now was written by AI. Whether Chris's version replaces it or stands beside it is not decided.
- **A better homepage.** Chris will add this later. Until then a first-time visitor whose link names no chapter lands on 老子 38 (上德不德), as a stopgap.
- **Maybe, low priority** (Chris does not much care about it for now): compare the quoted 王弼, 河上公 and other commentary passages with a second copy, such as an old printing in the 四部叢刊, because our files come from 維基文庫 and may have typing mistakes (perhaps 喻 in 王弼 on 64).

## Small open points

- Touch screens (2027-01-02): hold a sentence to select it, tap a character for its card, and the notes sheet rests as a bar that never fully closes (guide §9). Still to confirm on real devices: that the bar no longer gets stuck on iPhone and iPad, and that at rest it clears Safari's address bar on an iPhone.
- Choices in the 老子 notes that Chris may overrule, and one undecided point about marking uncertain characters: [NOTES.md](NOTES.md#choices-chris-may-still-overrule).
- Changes have been tested only in simulated browsers, never systematically on real phones or tablets, nor in Safari. One thing to look at on an iPhone: the notes panel's scroll bar used to flicker and is now hidden.
- No human specialist has checked the annotations. They were written by AI, then checked by a separate AI review and by scripts. A blind recheck of 30 random sentences from 老子 38 to 81 (2026-12-31) found 3 with something wrong, all fixed; that rate suggests more in the sentences not checked. Counts, method and limits: `src/laozi-batch/blind-recheck/RESULTS.md`. The other 183 were then rechecked for grammar only: 9 had a mistake, all fixed (`RESULTS-grammar.md` beside it). Their word senses, loans and commentary have not had a blind recheck.
- 郭店 (the oldest 老子 text, partial) now serves as a check on the fills and notes of 40 to 66, from the 2011 edition (done 2026-12-31). It changed no printed character. The 道經 chapters it covers were checked against it from the start (list in guide §11).
- Shrinking the text slightly so that a line that just misses fitting stays whole: Chris said not yet. Exact line breaks matter little to them; lined-up parallels do matter.

## For whoever continues

1. Read [ANNOTATION_GUIDE.md](ANNOTATION_GUIDE.md) first. It is the single source of truth for text, notes, design and workflow. Where it says "Opus", read "the strongest model you have".
2. To publish, commit and push to `main`. The site updates itself within a few minutes; then check the live page. Guide §1 explains how to build from this repository alone.
3. Add chapters by the workflow in guide §8, and for the 老子 also §11 and §12. The scripts are in `src/`, the raw texts in `sources/`.

**Working with Chris:** they read modern Chinese well and are intermediate in classical Chinese. Accuracy has to come from the process, not depend on Chris checking it. They are not a programmer: do the work for them, explain briefly, never ask them to run code. Show a plan before a design change. Write any feedback that should last into the guide.

**Decisions that stand** (the guide has the detail):

| Decision | Guide |
|---|---|
| Text and commentary are fetched, never typed from memory; modern translations are never copied | §3 |
| Later readings are included and credited by name, only from a source actually opened | §3a |
| The classical text is never changed; loan characters are labelled and read as the word meant | §5a |
| "Disputed" is only for real disagreement that changes the meaning | §6 |
| A separate reviewer checks every chapter and every new card before it is published | §8 |
| No filler or hint text in the interface; the first-visit guide is the one exception, because nothing is obvious to a new reader | §9 |
| The red * means disputed and nothing else; red characters mean a possible scribal slip | §9, §11 |
| 教育部 definitions are quoted unchanged and never shown in simplified characters | §10 |
| The 老子 prints silk copy B in the silk's order, gaps filled by a fixed rule, published editions trusted over our own reading of the photographs | §11 |
| True parallels in the 老子 line up under each other | §11 |
| The site stays free and public; Chris's own work is CC BY-SA 4.0, and sources keep their own terms | [CREDITS.md](CREDITS.md) |

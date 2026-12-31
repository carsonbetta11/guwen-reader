# Blind recheck of 30 sentences, 老子 38 to 81 (2026-12-31)

Counted before anything was fixed, on commit adcd6c7. The fixes are in `../fix-log.md`.

**Method.** 30 of the 213 sentences, drawn by `draw.py` (Python `random.Random(20261231).sample`, chapters in number order). Two fresh reviewers (Claude Opus) got only the settled text, the source files and the 教育部 dictionary, never our notes, and wrote down word senses, grammar, loans, commentators and disagreements (`brief-blind.md`). Their tool calls were searched for our files: none was opened. Two other reviewers compared the result with our notes and cards and went back to the sources for every difference (`brief-compare.md`). The session that ran the check then went through their rulings, raised two from minor to wrong, and compared the grammar point by point.

**Drawn:** 38-003, 004; 39-005, 006; 41-010; 42-001, 003, 006; 45-005; 49-003; 50-002, 004, 005; 52-003, 006; 55-002; 59-002; 61-005; 62-002, 005; 63-001, 003; 64-009; 65-001; 70-001; 74-003; 77-001; 79-003, 004; 80-004.

## Counts

| Type | Claims checked | Wrong | Incomplete, matters | Minor |
|---|---|---|---|---|
| Word sense | 161 | 0 | 0 | 1 |
| Grammar | 71 | 1 | 1 | 2 |
| Loans | 49 | 0 | 1 | 0 |
| What commentators say | 150 | 2 | 0 | 6 |
| Disputes | 37 | 0 | 3 | 2 |
| Dictionary cards | 236 | 0 | 0 | 3 |
| 白話 and English (meaning only) | 60 | 0 | 0 | 0 |
| **All** | **764** | **3** | **5** | **14** |

Wrong = false, or would mislead. Incomplete = nothing false, but something needed to judge or read the sentence is missing. 3 of 30 sentences (10%) had something wrong; 7 of 30 (23%) something wrong or an incomplete point that matters. With 30 sentences the true share for all 213 could be about 2% to 27% for "wrong" and 10% to 42% for the two together (95%).

**Wrong**
1. 65-001, 爭議 (English): 嚴遵 「非以生知起事」 was rendered "inborn knowledge"; 生知 is verb and object, "give rise to knowing", like 起事, 開世, 導俗 beside it.
2. 79-003, 爭議: 「早期三家相同：有德的人只看契約合不合」. Only 河上公 says that. 王弼 says something else about 司契. The three agree on 徹 only.
3. 64-009, 字詞 弗: 「不敢替它們做」, "do it for them". The object left out is the things themselves: act upon them. The English translation had the same mistake; the comparison missed that, and the review of the fixes caught it. Counted once, here.

**Incomplete**
4. 45-005, 爭議: the 呂氏春秋 passage was quoted for "ruler", without the words just before it (有准不以平，有繩不以正), which favor "standard".
5. 50-004, 爭議: 披 was chosen because 革 cannot wound, without saying that 兵 does, and that the next sentence speaks of its blade.
6. 42-006: 學 was explained only as "learn", though it may stand for "teach" and 42-005 is about teaching.
7. 62-002, 爭議: said to follow 王弼 on 加人, without saying that his grammar differs from ours.
8. 62-002: no note on 可以, which 44, 45 and 59 have.

**Left aside:** 9 differences where both readings are possible, 10 open (mostly modern papers and printed editions not in the files, so not checked here), 6 where the blind reader was wrong.

## Grammar, point by point

The blind readers starred 66 grammar points as needed by a novice. Our notes explain 53 of them, in the sentence or elsewhere in the chapter. The other 13 can be seen only from the 白話. None of what we do say about them was wrong. They are nearly all of one kind: **what the text leaves out or does not mark**, such as an unstated subject or object, an "if" or "yet" with no word for it, or how far a word reaches: 38-003 而; 41-010 the objects of 始 and 成; 52-003 no word for "if"; 52-006 毋 as result; 61-005 欲 over two verbs; 62-002 可以; 70-001 易知 "easy to be known"; 74-003 no subject; 77-001 the doer of the four verbs; 79-003 者 left out; 79-004 the two halves; 80-004 相, and an unmarked "yet".

## Patterns

- **What is left out is not pointed out** (13 of 66 grammar points): the clearest pattern.
- **The case for our chosen reading is put too one-sidedly** (45, 50; also 62): 3 of 18 disputed sentences.
- **A commentator is credited with a bit too much or merged with others** (79, 64, 42-001).

## Limits

30 sentences give a rough rate only. The blind readers and the comparers are Claude, like the annotators, so a misreading that Claude tends to make can pass all of them. Word senses, 0 wrong of 161, may look better than they are for that reason. The severity marks are judgments. Manuscript readings, the choice of printed characters and modern papers were outside this check.

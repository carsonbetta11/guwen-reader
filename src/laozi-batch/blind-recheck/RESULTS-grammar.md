# Grammar recheck of the other 183 sentences, 老子 38 to 81 (2026-12-31)

Counted before anything was fixed, on commit ed5ed4d. The fixes are in `../fix-log.md`. The first 30 sentences are in `RESULTS.md`; this pass covers all the rest, for grammar only.

**Method.** Five fresh readers (Claude Opus) split the 183 sentences between them. Each got only the settled text and the source files and wrote down how every sentence is built and what it leaves out (`brief-blind-grammar.md`; `draw-grammar.py` made the files). Five others compared that with our notes and translations and went back to the sources for every difference (`brief-compare-grammar.md`). One more checked the fixes. An omission that the translation already shows was not counted as missing (guide §11).

## Counts

| Type | Checked | Wrong | Incomplete, matters | Minor |
|---|---|---|---|---|
| Grammar statements in the notes | about 1,520 (the 爭議 included) | 2 | 5 | 8 |
| Grammar inside 爭議 | in the row above | 1 | 4 | 4 |
| 白話 and English (who does what, how clauses connect) | 366 | 6 | 2 | 11 |
| **All** | **about 1,890** | **9** | **11** | **23** |

Wrong = false, or would mislead. Incomplete = nothing false, but the sources split and we did not say so, or neither translation shows who is meant. 9 of 183 sentences (5%) had something wrong; 19 of 183 (10%) something wrong or incomplete. The numbers of statements were tallied by hand by the comparers and are rough; the numbers of sentences and findings are exact.

**Wrong**
1. 42-005, 白話: 再拿來教人 said that he teaches the same thing others teach. The commentators split on that, and our own 爭議 says the translation leaves it open.
2. 46-002, 白話: war horses "gave birth to foals"; the line and the English say that war horses are born there.
3. 47-003, 白話: 不去做就能成功 made the sage the one who succeeds; it is things that are completed (王弼, 河上公).
4. 55-001, note: the child was called the subject of all four sentences that follow. In 弗赫, 弗捕 it is the object, in 骨筋弱柔 only the owner.
5. 58-003, 白話: 難道就沒有……嗎 implies that there is a fixed standard. The line doubts it.
6. 59-004, 爭議: we said that by 韓非子's division it is the source that lasts, and chose the other for that reason. For him too it is the person.
7. 62-003, both translations: "what is there to throw away" hid that it is people who would be cast off.
8. 70-002, both translations: gave 无知 an object, "do not know this". It is "have no understanding", as our own note says.
9. 73-003, note on 而: said that all four lines have the form "does not …, and yet …". The fourth has no 不.

**Incomplete:** 38-005, 39-002, 41-005, 41-007, 58-003 (爭議: whose grammar we follow, or what 亓 points to); 41-002, 50-006, 52-001, 68-002, 78-001 (another reading in the commentators not mentioned); 58-005 (no person visible in either translation).

**Left aside:** 35 differences where both readings are possible, 7 open, 5 where the blind reader was wrong.

## Patterns

- **The translations, not the notes, are the weak place.** Mostly the 白話 names a subject or object that the line leaves open, and the English fills it differently.
- **One note for several parallel lines** misses the line that differs (55, 73).
- **"This book follows X"** where only X's sense of a word is taken, not X's grammar (38, 39, 41, 49).
- Particles and word order were sound: no false statement about an inversion, and very few about 之, 以 or 而.

## Limits

Readers, comparers and checker are all Claude, like the annotators, so a misreading that Claude tends to make can pass all of them. No human specialist has looked at this. Manuscript readings, modern papers and the printed editions were outside this check, and so was everything that is not grammar: word senses, loans and what the commentators say were checked blind only in the first 30 sentences.

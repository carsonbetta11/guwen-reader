# 老子 (silk copy B), chapters NN to NN: annotator's brief

Read `ANNOTATION_GUIDE.md` §4, §4a, §5, §5a, §6 and all of §11. Format and quality model: `src/laozi-67.txt` and `src/laozi-72.txt`, with their meta files.

You get a skeleton per chapter with the `T:` lines already settled. Under each, add Z, B, E, N…, D/DE, C/CE. **Do not change a `T:` line**: report doubts. Leave out `K:`/`KE:` (added afterwards). You also get a findings file: what is a fill, what is recovered, which readings are disputed. It lists facts, not finished wording.

Quote exactly, and only from the source files supplied. State a 郭店 reading only from the 2011 edition (guide §11, "郭店, how to use it"), and a 北大漢簡 reading only from a scholarly page you opened, with its address.

## Mistakes earlier reviews caught
1. **Claims credited to commentators who do not make them.** Before "河上公說…" reread his whole comment with the line it belongs to. Write "the received texts all have X" only after checking 王弼, 河上公, 嚴遵 and 傅奕 one by one.
2. **Usual explanations stated as fact.** 常 for 恆 (劉恆), 國 for 邦 (劉邦) is 「一般認為」. The same goes for etymologies and scribal errors.
3. **English too close to a known translation** (Henricks, Lau, Legge, Red Pine, Mitchell, Watson, Mair, Ames/Hall, Graham, 陳鼓應), famous lines above all. Write from the silk's own words, then check. Keep key terms as in the finished chapters (search their `E:` lines): the Way, all under heaven, 玄德 "dark virtue".
4. **Modern scholars misreported.** Name one only if you opened a scholarly page where that view stands. Anonymous web editions, blogs and shops are never sources.
5. **Early readings missed:** 韓非子, 淮南子, 莊子, 史記.
6. **Loans overclaimed.** 通假 only with evidence, 或通假 where contested. Explain recurring loans (胃, 亓, 无, 弗, 𦔻) as the finished chapters do.

白話 and English follow the silk's own words. Where 王弼, 河上公 and 嚴遵 agree, the translation follows them unless the silk's words forbid it; a reading that is the book's own is called so. At most eight notes a sentence, loans and fills not counted. Someone with rudimentary classical Chinese must be able to follow, using the translations and the notes together. No filler.

A fill's term is the bracket's content exactly as in `T:`, without `/`, `~`, `=` or `^`. A loan inside a bracket gets its own note. Repeat marks are explained in both languages.

## Before you finish
Build each chapter (no errors), compare its `.han.txt` with the settled characters, and run `check_quotes.py`, `check_loans.py` (0 problems) and `check_zhuyin.py` (deliberate exceptions only). Return a summary under 250 words: sentences and disputed per chapter, zhuyin exceptions, addresses used, open questions.

## Added after the blind recheck of 2026-12-31

- **What the text leaves out (Chris, 2026-12-31, after the blind recheck).** How the reader is used: the classical line, the translation, back to the line, the word notes, back to the line, until it is clear how the sentence works. It is for people with some rudimentary classical Chinese, not a guided course from zero. So a subject, object, "if", "yet" or "so" that the text leaves out needs no note when the translation already shows it. Write a 字詞 note only where the gap can be filled in more than one way, where the translation cannot show it, or where a word behaves unexpectedly (可以 as "can be used to"; how far 欲, 使 or 相 reaches). This puts the weight on the translations: both must make the left-out parts visible and get them right. Polish still does not matter. Say that something is left out only when it is; otherwise "here we understand …".
- **爭議: neutral and in paragraphs (Chris, 2026-12-31; guide §6).** One `D:` line for each paragraph, then as many `DE:` lines. First the question, then one paragraph for each view with its holders and evidence, last the reading this book follows and why. Do not argue for the chosen reading anywhere else. Give the best evidence against it as well, above all in the words next to the quotation. If it cuts both ways, say that it does not decide.
- **Several commentators.** "They agree" only on the exact point on which each says it. "Follows X" only if the book also has X's grammar; otherwise say which part is taken.

- **No "we", "our", "us" or 我們 in any note (Chris, 2027-01-01; guide §5).** Write "this book", 本書 or neutral wording.

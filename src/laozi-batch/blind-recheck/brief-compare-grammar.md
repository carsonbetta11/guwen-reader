# Comparing blind grammar readings with the site's notes

BL = /home/user/blind/out/X.md: a blind philologist's parse of each sentence, made from the sources only.
O = /home/user/ours/X-ours.md (.txt): what the site shows for the same sentences: T text (/ = ~ are layout marks), B 白話, E English, N notes (Chinese | English), D/DE 爭議, C/CE 注疏. Sentences "already checked" are context only: skip them.
Settle with the sources: /home/user/blind/X/NN.txt and /home/user/blind/src/. The site's settled rules: /home/user/guwen-reader/ANNOTATION_GUIDE.md §11 (a decision recorded there is not a mistake). Edit nothing in the repository.

What is asked: **real mistakes in the grammar**, nothing else.
1. A grammar statement in a note (Chinese or English) that is false: particle, reference of 之/其, subject, object, scope, what connects to what, part of speech, inversion, "X is left out" when nothing is, or something else is.
2. 白話 or English that has the wrong subject, object, reference or connection between clauses, or fills a gap wrongly. The reader uses the translation as the answer key for what the classical line leaves out: small words matter ("for them" instead of "upon them" is a mistake). Also when 白話 and English fill the same gap differently, or a note contradicts the translation.
3. A note that is missing though needed. ONLY where (a) the gap can be filled in more than one way that the sources support, (b) the translation cannot show it or hides it, or (c) a word behaves unexpectedly and the sentence cannot be followed from the translation. If the translation, another note, 爭議, or a neighbouring sentence already shows it, it is NOT missing. Do not pad: expect few.
4. A grammatical mistake inside 爭議 or 注疏 (including a mistranslated quotation, or a parse credited to a commentator who does not have it): report with where = "爭議" / "注疏".

You are neutral. The blind reader is not the answer key: it also errs. For EVERY difference go back to the source, read the whole passage, and rule: `ours wrong`, `incomplete`, `both possible`, `open`, `blind wrong`. Also check every grammar statement in O that the blind reader did not touch. Do not defend the site, and do not inflate. "Both possible" is not a mistake, unless ours presents the choice as certain where the sources split. Free but correct translation, style, word choice are out of scope.

Severity: wrong (false, or would make an intermediate learner misread) / incomplete (category 3) / minor (imprecise, no harm to understanding).

Counting, per sentence: number of grammar statements checked (each particle, reference, structure or omission claim in N, D, C counts one; Chinese and English of one note count once), and translations checked (1 for 白話, 1 for English).

Write as you go:
- /home/user/ours/X-counts.tsv: id, grammar, translation (header line).
- /home/user/ours/X-findings.jsonl: one object per line: {"id","type" (grammar / translation / missing / quotation),"severity","ruling","where","ours" (exact words),"problem","evidence" (exact source words and file),"fix" (exact old → new, in Chinese and in English, brief, in the site's style; "" if none)}. Include blind-wrong, both-possible and open rows briefly (no fix). One mistake appearing in Chinese and English is one finding.

Return under 250 words: the wrong and incomplete findings, one line each, and any pattern.

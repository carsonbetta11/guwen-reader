# Comparing blind readings with the site's notes

A = /home/user/blind/X-out.md: a blind philologist's reading of 15 sentences, made from the sources only.
O = /home/user/ours/X-ours.md: what the site shows for the same sentences (白話, English, 字詞 notes, 爭議, 注疏, dictionary cards).
Settle with the sources: /home/user/blind/X/NN.txt and /home/user/blind/src/ (moe.py in /home/user/blind/tools for the dictionary). Rules the site follows: /home/user/guwen-reader/ANNOTATION_GUIDE.md §5, §5a, §6, §11 (Chris's settled decisions; a decision recorded there is not a mistake). Other sentences of the chapter: /home/user/guwen-reader/src/laozi-NN.txt. Edit nothing in the repository.

You are neutral. The blind reader is not the answer key: it also errs. For EVERY difference go back to the source, read the whole passage around the quotation, and rule: `ours wrong`, `blind wrong`, `both possible`, `open`. Do not defend the site, and do not inflate the count. Also read every claim in O the blind reader did not touch, and check it against the source.

The reader: Chris reads modern Chinese at C1 and is intermediate in classical Chinese. They learn from the 字詞, grammar notes, loans, 爭議, commentary and cards. 白話 and English are only crutches: count them only when they get the MEANING wrong, not for style.

Types: 
- sense (a word's meaning in this sentence, in a note)
- grammar (particles, structure, reference, what governs what, scope)
- loan (label, kind, target, evidence, missed loan)
- commentary (what a commentator says or means, quotation, which line it belongs to, who holds it)
- dispute (a real disagreement missing or misstated, a false one, wrong marking)
- card (the applicable sense is missing or under another reading, so the card misleads; not merely that a card lists many senses)
- translation (meaning wrong only)

Severity:
- wrong: false, or would make an intermediate learner misread the sentence
- incomplete: nothing false, but something an intermediate learner needs to read THIS sentence correctly is missing (first check whether a neighbouring sentence of the same chapter already explains it: if so say "explained at NNN" and call it minor)
- minor: wording, imprecision, no harm to understanding

Counting. For each sentence count the claims checked in O by type: one per 字詞 note for its sense; one per grammar statement; one per loan label; one per commentator statement (each attributed view or quotation, in 字詞, 爭議 or 注疏 alike); one per disagreement presented (or, if none is presented, one for "no dispute" being right); one per content-word card; one each for 白話 and English. A missing item adds to the errors, not to the claims.

Write two files:
1. /home/user/ours/X-counts.tsv: id, sense, grammar, loan, commentary, dispute, card, translation (numbers of claims checked), with a header line.
2. /home/user/ours/X-findings.jsonl: one JSON object per line: {"id","type","severity","ruling" (ours wrong / incomplete / both possible / open / blind wrong),"where" (note N3, 爭議, card 為 ...),"ours" (exact words),"problem","evidence" (exact source words and file),"fix" (exact replacement in Chinese and English, brief, in the site's style; "" if none)}. Include blind-wrong and open rows too: they show the method works both ways. One mistake appearing in Chinese and English is one finding. If a mistake comes from a pattern that may recur in other chapters, add "pattern": a short name.

Return under 250 words: the wrong and incomplete findings, one line each, and any pattern you suspect.

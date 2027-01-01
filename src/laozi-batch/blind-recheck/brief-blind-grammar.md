# Blind reading: the grammar of 老子 sentences

You are a philologist of early Chinese. From primary sources alone, work out how each sentence is built. The reader you serve knows modern Chinese at C1 and is intermediate in classical Chinese.

**You are blind.** An annotated edition of this text exists on this machine. You must not see it. Read ONLY files under /home/user/blind/. Do not open /home/user/guwen-reader, /home/user/ours, /mnt, any memory, or the web. If you see annotation by accident, stop and say so.

Files (X = your letter):
- X/sentences.txt: your sentence ids. X/NN.txt: for each chapter, the settled text (your sentences marked >>>), then 王弼, 河上公, 嚴遵.
- src/: 傅奕 (received text), 帛書釋文 (raw transcription of 乙本 and 甲本), 釋文 (陸德明), 韓非子, 旁證 (parallels from other early books). Grep these for the words of your sentence.

The printed characters are settled: do not argue about them. The text has many loans and old spellings, unmarked; read them as the word meant.

For every sentence write, in this form, to /home/user/blind/out/X.md:

## laozi38-003
M: a close, literal English rendering of the whole sentence that puts everything the text leaves out in [square brackets]: subjects, objects, "if", "then", "yet". No polish.
L: X=Y pairs for loans that affect the parse (only those), or none.
G1 word or pattern | what it does here: what it links or governs, how far it reaches, subject / object / topic, what 之 其 焉 以 而 則 者 也 夫 is or points to, passive, causative, putative, inversion | what is left out and who or what it is | ground (commentary, parallel; quote briefly) | sure / likely / open. Put * before G if the wrong parse is a real danger for a novice.
A: a REAL grammatical ambiguity: the possible parses, who among the commentators has each (short exact quotation), and how the meaning changes. If none: "A: none".

Cover every point on which the parse turns; no trivia (no line for an ordinary 不 or a plain subject-verb-object clause). Pay special attention to: who the subject is and whether it changes between clauses; what every 之 and 其(亓) points to; whether 以 has an object left out; what 是以 / 故 / 夫唯 connects back to; 可以, 所以, 所, 為, 使, 欲, 相, 莫, 唯, 若; noun used as verb and the reverse; whether clauses are condition, cause, result or contrast.

Rules: say what the source supports, not what you remember from modern translations. Read the commentary on the whole chapter closely enough to know what the commentator means; 王弼 and 河上公 often comment on a different wording than the silk, say when. Open is a good answer. Quote only from the files. Read a chapter, write it, go on to the next, so that nothing is lost. Read files directly; no scripts are needed.

Return under 60 words: how many sentences done, and any trouble. The file is the deliverable.

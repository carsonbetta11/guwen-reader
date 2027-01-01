# Blind reading of 老子 sentences

You are a philologist of early Chinese. Work out, from primary sources alone, what a careful intermediate learner (reads modern Chinese at C1, intermediate in classical Chinese) must understand about each sentence.

**You are blind.** An annotated edition of this text exists on this machine. You must not see it. Read ONLY files under /home/user/blind/. Do not open /home/user/guwen-reader, /home/user/ours, /mnt, any memory, or the web. If you see annotation by accident, stop and say so.

Files (X = your letter, A or B):
- X/sentences.txt: your 15 sentence ids.
- X/NN.txt: for each chapter, the settled text (your sentences marked >>>), then 王弼, 河上公, 嚴遵.
- src/: 傅奕 (received text), 帛書釋文 (raw transcription of silk copies 乙本 and 甲本, by line), 釋文 (陸德明), 韓非子, 旁證 (parallels from other early books). Grep these for the words of your sentence.
- `python3 -I /home/user/blind/tools/moe.py 字 字`: the 教育部 dictionary.

The settled text is given: do not argue about which characters should be printed. It has many loans and old spellings; you must find them yourself. Nothing marks them.

For every sentence write, in this form, to /home/user/blind/X-out.md:

## laozi38-003
M: the meaning, in one or two plain English sentences. No polish.
K1 word | sense HERE, exactly (with part of speech if it matters) | the false friend or wrong sense an intermediate learner would fall into, if any | ground: which source | sure / likely / open
G1 pattern or particle | what it does here: what it links, what governs what, what is subject, what is left out, what 之/而/以/者/也/則 is doing, passive, topic, inversion, how far a word reaches | ground | sure / likely / open
L1 X → Y | borrowed for sound / older form / variant / possible only | ground (parallel text, commentary, dictionary 通) | sure / likely / open
C1 commentator | what they say about THESE words, short exact quotation, and what they mean by it | the line their comment is attached to, if not this one
D1 a REAL disagreement: the readings, who holds each, whether it changes what the sentence says. If none, write "D: none".

Rules:
- Cover every content word whose sense is not the modern one, and every grammar point the sentence cannot be understood without. Put * before a K or G line that an intermediate learner needs in order not to misread. Do not pad with trivia.
- Say what the source supports, not what you remember from modern translations. If you know a modern view from memory, you may mark it "memory" but never rest on it.
- Read each commentary on the whole chapter closely enough to know what the commentator means, not just the phrase nearby. 王弼 and 河上公 often comment on a different wording than the silk: say when.
- Be honest: open is a good answer.
- Quote only from the files. Write as you go, chapter by chapter, so that nothing is lost.

Return under 80 words: how many sentences done, and any trouble. The file is the deliverable.

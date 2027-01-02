# Working notes

Things learned while building the site that the other files do not say. For how to take the project over, start with [HANDOFF.md](HANDOFF.md).

## Where to look in the three printed books

The books are under copyright and are not in this repository. Get your own copies, cite single readings in your own words, and copy no text, notes or page images. Page numbers are the printed ones.

**2014:** 《長沙馬王堆漢墓簡帛集成》第四冊 (中華書局, 2014)

| 老子 chapters | 乙本 text | 乙本 notes | 甲本 text | 甲本 notes |
|---|---|---|---|---|
| 德經 as a whole | 193–197 | from 197 | 3–7 | from 7 |
| 39–50 | 194 | 198–200 | | |
| 51–56 | 195 | | | |
| 57–62 | 195–196 | 201–203 | 5 | 28–32 |
| 63–81 | 196–197 | 203–204 | 5–7 | 32–39 |
| 道經 (1–37) | from 204 | after the text, by about 216 | | |

甲本 begins on page 1. Empty cells were not recorded.

**1980:** 《馬王堆漢墓帛書〔壹〕》 (文物出版社, 1980). Printed page numbers were not recorded. Its transcription of both copies is [online at 中研院](https://w9.ihp.sinica.edu.tw/wenwu/posts/309) (open it in a browser). In that online text 𠊠 stands for 无, 其 for 亓 and 啇 for 強, and some rare characters have wrong stand-ins; 【】 marks the editors' fills, （） the word meant, 〈〉 a scribal error corrected. For a rare character, check the printed book.

**2011 郭店:** 《楚地出土戰國簡冊合集（一）郭店楚墓竹書》 (文物出版社, 2011). 老子 is on pages 1–20: 甲 text 1–4, notes 4–13; 乙 text 13–14, notes 14–17; 丙 text 17–18, notes 18–20. A check only (guide §11).

| Slips | 老子 chapters they cover, wholly or partly |
|---|---|
| 甲 | 2, 5, 9, 15, 16, 19, 25, 30, 32, 37, 40, 44, 46, 55, 56, 57, 63, 64, 66 |
| 乙 | 13, 20, 41, 45, 48, 52, 54, 59 |
| 丙 | 17, 18, 31, 35, 64 (second half) |

## Choices Chris may still overrule

These were made while writing the notes, mostly without a decision from Chris. Each sentence's notes give the other readings. Do not change one unasked.

| Chapter | What the book does |
|---|---|
| 8 | Reads 有爭 as 有靜 |
| 20 | Prints the stray 門 that is on the silk |
| 23 | Reads 炊 as 吹, and 請 as 精 |
| 26 | 於 as "in the eyes of" (韓非子), not "than"; 環 as "ringed round" |
| 30 | 還 comes back on the doer (想爾注); 已 as 以 (2014) |
| 31 | 銛𢤱 as 銛功, "keen and solid" weapons (裘錫圭, 2014), not 恬淡. Chris asked for the reasons and left it as it is |
| 33 | 忘 "forgotten" as written, not 亡 |
| 37 | 辱 "disgrace" as written, not 欲; 无名 printed and translated, with no slip label |
| 46, 57, 76 | Lines left unaligned |
| 51 | 之心 labeled a possible slip for 志（恃） |
| 52 | Follows the silk: 齊 "keep even", 棘 "hard pressed" (Chris asked for the silk to be followed) |
| 55 | Last sentence marked disputed, to match 30 |

Settled by Chris: 5 芻狗 stays "straw dogs"; 13 女 is a loan for 如; 15 女 is a possible slip for 安; 31 prints 𢤱, as both editions do.

Undecided: whether to highlight the characters marked uncertain (存疑) in the 校字 lines, for example in orange. The AI advised against it for now.

## Working habits that paid off

- Compare 維基文庫, 1980 and 2014 **before** anyone annotates. Doing it afterwards cost a full rewrite of one batch.
- Run chapter batches one at a time. Large checks use a great deal of the AI usage allowance; run them alone.
- Pull `main` before listing the dictionary cards that are missing, and never overwrite English already there.
- Tell writers and reviewers the usual mistakes from the start ([HANDOFF.md](HANDOFF.md#mistakes-to-expect)).
- A web page summarized by an AI tool can be wrong. Ask twice, or read the page itself.
- `src/build.py` and `src/dict/build_dict.py` expect a `site/` folder (guide §1). For a quick rebuild in place, make a temporary `site` link to the repository root and remove it before committing.
- Do not spend review effort polishing 白話 and English: Chris uses them to get a grip on the meaning. The text, word notes, loans, 爭議, commentary and cards matter most.

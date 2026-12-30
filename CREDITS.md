# Sources and their terms

| Material | Where | Source | Terms |
|---|---|---|---|
| Dictionary: 教育部《重編國語辭典修訂本》 | `chapters/dict.json`, `sources/dictionary/` | 中華民國教育部; JSON by g0v/moedict-data (@kcwu) | [CC BY-ND 3.0 TW](https://creativecommons.org/licenses/by-nd/3.0/tw/). Chinese definitions are quoted unaltered. The English renderings were added by this project and are not official. Definitions are never converted to simplified characters. The Ministry's usage statement, which must be kept with the data: `LICENSES/MOE-dictionary-usage.txt`. Version: 臺灣學術網路第六版 (November 2021). http://dict.revised.moe.edu.tw/ |
| Kai font: 全字庫正楷體 (TW-Kai) | `fonts/` (subset), `sources/fonts/` (original package) | © 國家發展委員會 / CNS 11643 (now 數位發展部) | [Open Government Data License, Taiwan 1.0](https://data.gov.tw/license), compatible with CC BY 4.0 |
| opencc-js 1.4.2 (繁/简 conversion) | `lib/` | [nk2028/opencc-js](https://github.com/nk2028/opencc-js), © 2020-2021 The nk2028 Project; dictionaries from BYVoid/OpenCC and contributors | Code: MIT (`LICENSES/MIT-opencc-js.txt`). Dictionaries: Apache License 2.0 (`LICENSES/Apache-2.0.txt`) |
| 維基文庫 transcriptions | `sources/wikisource/`, `sources/commentaries/` (林希逸, 焦竑, 王念孫, 褚伯秀, 王雱) | zh.wikisource.org contributors (page list in `sources/wikisource/index.json`) | Texts are public domain; transcriptions [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| 老子・德道經: 帛書《老子》甲本、乙本 transcription, 王弼, 河上公, 嚴遵, 韓非子〈解老〉〈喻老〉, 傅奕本, short quotations from 淮南子 and 韓非子〈六反〉 | `sources/laozi/`, `chapters/laozi-*.json` | zh.wikisource.org contributors; silk readings checked by this project against the plate photographs shown there | Texts are public domain; transcriptions CC BY-SA 4.0. The plate photographs (《長沙馬王堆漢墓簡帛集成》, 中華書局, 2014) are not reproduced here. |
| 《南華真經循本》《莊子內篇訂正》 | `sources/kanripo/KR5c0135`, `KR5c0134`, matching files in `sources/commentaries/` | [Kanseki Repository](https://kanripo.org/) | CC BY-SA 4.0 |
| 憨山《莊子內篇註》 | `sources/kanripo/KR6s0075`, `sources/commentaries/憨山*` | CBETA 電子佛典 (L153n1636), via Kanseki Repository | **Non-commercial only.** [CBETA terms](https://cbeta.org/en/copyright), CC BY-NC-SA 4.0. The files in `sources/kanripo/` are unchanged; those in `sources/commentaries/` have normalised characters. |
| 郭慶藩《莊子集釋》、王先謙《莊子集解》 | `sources/collections/`, matching files in `sources/commentaries/` | Digital editions by [Ancient-China-Books](https://github.com/Ancient-China-Books), based on 東里書齋 | Nineteenth-century texts, public domain. The digital editions state no licence. The modern collators' notes have been removed; modern punctuation remains. |

The website shows these credits on `credits.html`, linked from the foot of every chapter.

# Sources

The raw material behind the chapters. Kept in the repository, left out of the website. Terms: `../CREDITS.md`.

- `wikisource/`: base text, 郭象注 and 成玄英疏, 經典釋文 卷26, and later commentaries, as fetched (re-fetched 2026-12-29, so wiki edits since the chapters were written may show). `index.json` maps files to page titles.
- `kanripo/`: 羅勉道, 憨山 and 吳澄, unchanged.
- `collections/`: 郭慶藩 and 王先謙, whole books as text, without the modern collators' notes.
- `commentaries/`: the cleaned files used for chapters 1 to 4, with `find.py`. Point `LATER=sources/commentaries/` at it for `src/later/check_patch.py`. Nine entries in `src/later/evidence.json` quote a modern collator's note and so no longer match; the other 895 do.
- `dictionary/`: 教育部 dictionary dump (`xz -dk` to unpack).
- `fonts/`: the TW-Kai package used by `src/subset_font.py`.
- `work/`: intermediate files from chapter work.

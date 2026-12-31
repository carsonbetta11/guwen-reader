# Tools for a 老子 batch

Method: `ANNOTATION_GUIDE.md` §11 and §12. The website does not load anything here.

- `annotator-brief.md`, `reviewer-brief.md`: the instructions given to the annotator and to the separate reviewer. Fill in the chapter numbers.
- `fix-log.md`: corrections made to finished chapters, with the reasons.
- `fetch.sh "page title" outfile`: gets one 維基文庫 page as raw wikitext, waiting when rate-limited.
- `layout-test.js <chapter id>`: with the site served at localhost:8123 and Playwright installed, opens a chapter at eight screen sizes and reports lines that wrap or run off the screen (`wrapped` and `over` should be 0). It saves screenshots in `/root/w/shot/`.
- `example-73-79/`: the scripts of the last batch, as a worked example (`install.sh` is from 67 to 72). They are not general tools: chapter numbers, readings and the scratch folder `/root/w` are written into them. Copy and change them.
  - `prep.py` cuts the fetched pages into one source file per commentator.
  - `skel.py` holds the settled text lines and writes empty chapter files.
  - `kins.py` inserts the 校字 lines (`K:` / `KE:`) after annotation.
  - `cards.py` adds the English of new dictionary cards.
  - `install.sh` builds the chapters and lists card senses that still lack English.

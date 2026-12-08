# CLAUDE.md — VA SID Studio

## Kézikönyv PDF

A `docs/VA SID Studio Manual.pdf` a `VA SID Studio Manual.md`-ből készül, **headless böngészővel**
(Edge → Chrome → Chromium → Brave), nem reportlabbal vagy más PDF-könyvtárral: azok más kinézetet adnak.

- Markdown → HTML, stílus a gyökérbeli `manual.css`, képek a `docs/manual-images/`-ből, A4.
- Generálás: `node scripts/build-manual-pdf.mjs` (függőség nélkül; böngésző felülírása: `MANUAL_PDF_BROWSER=<útvonal>`).
  A C64 Visual Assembler szkriptjéből jön, a képeket (`![…](…)`) itt `<img>`-ként rajzolja.
- A kész PDF ~1,3 MB, 13 képpel; ha jóval kisebb, a képek kimaradtak.
- Minden kézikönyv-módosítás és verzióemelés után újra kell generálni.

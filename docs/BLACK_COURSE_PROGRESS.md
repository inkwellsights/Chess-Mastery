# Black repertoire v4: progress

Caro-Kann against 1.e4, ...c6/...d5 setups against everything else. Built as a private Chessable course in the style of a coach-led course: thematic chapters, a Quickstarter, move-order rules, model games and refutations, every line engine-checked. Each chapter also gets a narrated board video (moves and arrows appear on the spoken word, play-along recap at the end).

The course content itself is private and not in this repository: it draws on books the owner bought, and those stay off public hosting. This file only tracks progress and method.

## Method
- Chapter order comes from the owner's own rated games as Black: what opponents actually play, and where the score is lowest, goes first.
- Repertoire choices are consistent with one main line (Classical 4...Bf5, Advance 3...Bf5).
- Image-only books are read with `tools/ocr_book.py` (Tesseract, 4 threads, resumable). OCR output stays local.

## Chapters
| # | Chapter | Status |
|---|---|---|
| 1 | Quickstarter | v1 on Chessable, rebuild to template pending |
| 2 | Exchange structures (3.exd5, 2.Nf3 d5 3.exd5, 2.Nc3, 2.Bc4) | done: 16 lines on Chessable, engine-checked; video next |
| 3 | Advance (3...Bf5, Short system ...c5) | planned |
| 4 | Two Knights | planned |
| 4b | Panov (4.c4) | planned |
| 5 | Classical 4...Bf5 | planned |
| 6 | Anti-Caro sidelines (2.Bc4, 2.f4, KIA, 2.c4, Fantasy) | planned |
| 7 | Move orders, model games, refutations | planned |
| 8 | Phase 2: ...c6/...d5 against 1.d4 and flank openings | planned |
| 9 | Phase 3: tactical awareness from recurring mistakes | planned |

## Log
- 2026-12-02: sources collected, OCR tool added, game statistics done, chapter order set.
- 2026-12-02: chapter 2 (Exchange structures) built and imported. Built around one setup and four rules: bishop out before ...e6; ...Nc6 + ...Qc7 against Bd3/c3; no ...f5; ...e6/...Bd6/castle then ...b5-b4 or ...e5. An engine scan of the owner's games in this structure found ~80% of first big mistakes came before move 15, so this was an opening problem worth a chapter.

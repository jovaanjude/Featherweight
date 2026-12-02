# Featherweight tuning notes

Tuning loop: `SEED=289024 ROWS=20 make fight` (same file every run), one change per run.
Machine: RTX 5050 8 GB (Ollama 100% GPU), WSL2 with 7 GB RAM.

## Setup snags (for the friction log)
- Docker Desktop's `host.docker.internal` reached a *Windows* Ollama, not the one in WSL; preflight 404.
  Fixed by setting `OLLAMA_URL_FROM_DOCKER=http://<WSL IP>:11434` in `.env`.
- First run with a fresh Otari: `HTTP 409 'qwen2.5:3b' is already offered` (both teams use the same
  model, the roster is registered twice). A rerun gets past it.
- First preflight after a cold start timed out while the model loaded; a rerun worked.
- Ollama install script needs sudo; the release tarball is now .tar.zst only.

## Runs (seed 289024, 20 rows; stock = 68.6%)

| # | Change | Net repair | Delta | date | vendor | amount | category | note | broken |
|---|---|---|---|---|---|---|---|---|---|
| 0 | featherweight as shipped | 60.0% | -8.6 | 62.5 | 100 | 63.6 | 22.2 | 100 | 0 |
| 1 | category batch 8 -> 2 | 65.7% | -2.9 | 62.5 | 100 | 45.5 | 66.7 | 100 | 0 |
| 2 | amount batch 6 -> 2 | 62.9% | -5.7 | 62.5 | 100 | 36.4 | 66.7 | 100 | 0 |
| 3 | amount prompt: added wrong/right example of keeping the $ | 65.7% | -2.9 | 62.5 | 100 | 45.5 | 66.7 | 100 | 0 |
| 4 | amount batch 2 -> 1 | 82.9% | +14.3 | 62.5 | 100 | 100 | 66.7 | 100 | 0 |
| 5 | date batch 4 -> 1 | 91.4% | +22.8 | 100 | 100 | 100 | 66.7 | 100 | 0 |
| 6 | category batch 2 -> 1 | 97.1% | +28.5 | 100 | 100 | 100 | 88.9 | 100 | 0 |

Baseline failures seen: category copied the old (synonym) value instead of the vendor's category;
amount kept the `$`, and once copied a number from the prompt's own example; date read 11/15/26 as Jan.

Check on fresh seeds after run 6: seed 101 70.6% (+26.5, 7 broken), seed 202 76.5% (+23.6, 3 broken).
New failure: vendor stage (batch 4) rewrote correct vendors into other list names, and category followed
the wrong vendor. Tuning now tracks seed 101.

| # | Change (seed 101, 20 rows; stock 44.1%) | Net repair | Delta | date | vendor | amount | category | note | broken |
|---|---|---|---|---|---|---|---|---|---|
| 6 | (current team) | 70.6% | +26.5 | 100 | 75.0 | 100 | 85.7 | 50.0 | 7 |
| 7 | vendor batch 4 -> 1 | 91.2% | +47.1 | 100 | 100 | 100 | 71.4 | 50.0 | 0 |
| 8 | category prompt: rule "never copy the old category text, write the table word in lower case" (no wrong/right example: the 1.5b copied it) | 94.1% | +50.0 | 100 | 100 | 100 | 85.7 | 50.0 | 0 |

50-row check after run 8 (seed 555): 94.7% vs stock 58.9%, +35.8, 1 broken (note stage turned a clean
"gift" into "shared with roommate"). Columns: date 96.0, vendor 93.3, amount 100, category 96.4, note 90.0.
Vendor and date are above 90% on 1.5b, so the team stays on qwen2.5:1.5b.

From here each change is scored on two 20-row seeds (101 and 202).

| # | Change | seed 101 | seed 202 | broken (101/202) |
|---|---|---|---|---|
| 8 | (current team) | 94.1% (+50.0) | 70.6% (+32.4) | 0 / 8 (1 junk kept: bin answered 2 drops for 3 rows) |
| 9 | bin batch 10 -> 1 | 94.1% (+67.6) | 85.3% (+32.4) | 0 / 3 |
| 10 | note batch 8 -> 1 | 91.2% (+47.1) | 91.2% (+38.3) | 0 / 2 |
| 11 | vendor prompt: "a name already in the list stays as it is" + examples of Fiber Net being swapped/typo | 88.2% (+44.1) | 97.1% (+44.2) | 0 / 0 |
| 12 | category prompt: table rewritten as one "vendor -> category" line per shop | 88.2% (+44.1) | 100.0% (+47.1) | 1 / 0 |
| - | tried: reply format with vendor written before category (v5): no gain on probes, not kept | | | |
| - | 50-row check seed 555 after run 12: 95.8% vs 53.7%, +42.1, 1 broken (note invented "gift"); date read 05/01/2026 day-first | | | |
| 13 | date prompt: "first number is the month" made procedural + month/day scratch fields in the reply | 82.4% (+38.3) | 100.0% (+47.1) | 2 / 0 (101 losses were category + note, date 100%) |

Built a stage benchmark: 130 real rows from 6 saved seeds, each rebuilt as the stage sees it (its own column
messy, the other columns already clean), one request per row. Far less noisy than a 20-row fight.
- category: v3 (rule only) 89.7% net, 0 broken; v4 (per-vendor lines) 87.9%, 3 broken (Noodle House -> entertainment).
  Adding "restaurants are never entertainment" made it much worse (v3+rule 69.0%, 8 broken): naming the wrong
  answer primes a 1.5B model to give it. Reverted to v3.
- date: original 96.7%, v3 98.3%. vendor: original 92.3% (2 broken), v2 100%.
- note: original 70.6% with 2 broken (invented "gift", the prompt's first example); v2 82-88%, 0 broken.
  The remaining 2 misses are blanked notes, which cannot be recovered.

| 14 | category prompt reverted to v3 (benchmark showed v4 regressed) | 91.2% (+26.5) | 97.1% (+44.2) | 0 / 0 |
| 15 | note prompt v2: empty cases first, "no letters -> empty", never add a note | 94.1% (+50.0) | 97.1% (+58.9) | 0 / 0 |

50-row check after run 15 (seed 555): 97.9% vs stock 64.2%, +33.7, 0 broken. Only misses: a blanked note
(unrecoverable) and one 05/01/2026 read day-first.

Stretch tried: qwen2.5:0.5b on the stage benchmark: amount 96.4%, vendor 71.8%, category 19.0%, date 25.0%,
note -217.6% (rewrote clean notes). Only amount holds, and a mixed team would load more weights, not fewer.
Not adopted: the team stays all qwen2.5:1.5b.
50-row check seed 999: 95.2% vs 55.4%, +39.8, 0 broken; category copied synonyms (eating out, bills, office supplies).
Benchmark (180 rows): category v3 88.6-89.9% net, 0 broken; v7 (v3 + generator synonym -> category table) 92.4-93.7%, 1-2 broken.

| # | Change | seed 101 | seed 202 | broken (101/202) |
|---|---|---|---|---|
| 16 | category prompt v7: added the generator synonym -> category table | 94.1% (+29.4) | 100.0% (+47.1) | 0 / 0 |

## Architecture story

One 1 GB model (qwen2.5:1.5b) against a stock team on a 1.9 GB model, and plain code decides everything it can.

- **Junk out by code.** A `route` on `id` splits off rows with no id (headers, TOTAL, dashes) and sends them
  to `bin`, which only has to answer "drop". The referee honors a drop on an empty id, so no model ever
  judges what is junk. At batch 10 the model once answered 2 drops for 3 rows and a `---` row survived;
  the column stages then "repaired" it with values from their own prompt examples (5 broken cells).
  Batch 1 fixed it: one row, one drop.
- **Duplicates by code.** `collapse` asks to drop every row; the referee always keeps the last copy of an
  id, so exactly one copy survives. Duplicates kept = 0 on every run, by construction. (The card's high
  "refused" count is this mechanism, not an error.)
- **One column per stage.** Every cleaning stage is a single-model `vote`, and the kit merges a vote for
  its one column only, so a stage can fix its column but never break another one.
- **Order.** amount before category (in a swapped row the number sits in the category cell); vendor before
  category (category is looked up from the clean vendor).
- **Batch 1 everywhere it matters.** The single biggest lever. On the same 20-row file: amount went from
  36-45% at batch 2 to 100% at batch 1 (+17.2 points of net repair from that one change); date 62.5% -> 100% (+8.5); category
  66.7% -> 88.9% (+5.7); vendor batch 1 turned 7 broken cells into 0. A 1.5B model can clean one row
  reliably; with two or more it starts copying cells across rows or skipping the fix.
- **Prompts are lookup tables from the generator** (vendor list, vendor -> category, category synonyms,
  date formats, fixed year), so the model looks things up instead of guessing.
- **What a 1.5B model taught us about prompts:**
  - It copies examples. A worked example containing "$12.66" put 12.66 into a real row; "gift" as the
    note prompt's first example got written into empty notes; a WRONG -> RIGHT example got its WRONG
    half copied.
  - Naming a wrong answer primes it. "Restaurants are never entertainment" made category drop from
    89.7% to 69.0% on the benchmark, mostly by answering "entertainment".
  - A scratch field helps. Asking for "month" and "day" before "date" cut the day-first misreading of
    dates like 10/02/2026 (11/16 -> 14/16 on the probe).
- **Measuring.** 20-row fights swing by several points between runs of the same seed (the stock team's
  score on one seed ranged 26.5-64.7%), so prompt choices were made on a 130-180 row per-stage benchmark
  rebuilt from saved runs, then confirmed in real fights on two seeds.
- **Tried and dropped.** qwen2.5:0.5b: only amount held up (96%); note went to -218% (rewrote clean
  notes). 3b was never needed: 1.5b reached 100% vendor and 95-100% date.

Cost of batch 1: ~255 requests and ~110 s per 50-row fight vs the stock team's 13 requests and ~75 s.


## Per-column repair rates, every scored-config run (ROWS=50, PRESET=medium)

Seeds 12345/777/4242 are the submitted cards; 1001/2002/3003/5005 and the ablations were run afterwards with the same team (sha `af3db576ca23`). Ablation team files are in `experiments/`.

| Run | Team | date | vendor | amount | category | note | Stock date | vendor | amount | category | note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| seed 12345 | featherweight | 100.0 | 100.0 | 100.0 | 92.9 | 100.0 | 65.0 | 29.4 | 92.3 | 46.4 | 33.3 |
| seed 777 | featherweight | 100.0 | 100.0 | 100.0 | 83.3 | 100.0 | 92.0 | 36.8 | 84.6 | 58.3 | 50.0 |
| seed 4242 | featherweight | 100.0 | 94.7 | 100.0 | 89.7 | 100.0 | 88.2 | 36.8 | 95.5 | 34.5 | 83.3 |
| seed 1001 | featherweight | 100.0 | 100.0 | 100.0 | 87.5 | 100.0 | 78.9 | 11.8 | 71.4 | 70.8 | 33.3 |
| seed 2002 | featherweight | 96.7 | 100.0 | 100.0 | 95.2 | 100.0 | 86.7 | 41.2 | 94.7 | 66.7 | 55.6 |
| seed 3003 | featherweight | 100.0 | 100.0 | 100.0 | 90.9 | 76.9 | 77.3 | 26.3 | 86.7 | 54.5 | 53.8 |
| seed 5005 | featherweight | 90.5 | 100.0 | 100.0 | 95.8 | 87.5 | 85.7 | 13.3 | 90.0 | 50.0 | 25.0 |
| ablation full team (= seed 12345) | featherweight | 100.0 | 100.0 | 100.0 | 92.9 | 100.0 | 65.0 | 29.4 | 92.3 | 46.4 | 33.3 |
| ablation no-collapse | no-collapse | 85.0 | 76.5 | 92.3 | 82.1 | 100.0 | 60.0 | 23.5 | 92.3 | 46.4 | 33.3 |
| ablation no-junk | no-junk | 100.0 | 100.0 | 100.0 | 92.9 | 100.0 | 65.0 | 17.6 | 84.6 | 39.3 | 33.3 |
| ablation no-amount | no-amount | 100.0 | 100.0 | 0.0 | 92.9 | 100.0 | 65.0 | 17.6 | 84.6 | 50.0 | 33.3 |
| ablation no-vendor | no-vendor | 100.0 | 0.0 | 100.0 | 92.9 | 100.0 | 60.0 | 35.3 | 84.6 | 46.4 | 33.3 |
| ablation no-category | no-category | 100.0 | 100.0 | 100.0 | 0.0 | 100.0 | 65.0 | 17.6 | 84.6 | 42.9 | 33.3 |
| ablation no-date | no-date | 0.0 | 100.0 | 100.0 | 96.4 | 100.0 | 65.0 | 23.5 | 84.6 | 46.4 | 33.3 |
| ablation no-note | no-note | 100.0 | 100.0 | 100.0 | 92.9 | 0.0 | 65.0 | 23.5 | 92.3 | 42.9 | 33.3 |
| ablation batch4 | batch4 | 90.0 | 100.0 | 69.2 | 60.7 | 100.0 | 60.0 | 23.5 | 84.6 | 46.4 | 33.3 |

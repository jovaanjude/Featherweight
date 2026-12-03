# Submission

Fill this in, commit it to your public repo, and link the repo on DoraHacks. Your email address
goes in the DoraHacks form, not here: this file is public.

## 1. Fight card

Scored config (`ROWS=50 PRESET=medium`), three seeds, same machine. All three cards pass `make check-card`.

| Seed | Featherweight (qwen2.5:1.5b, 0.99 GB) | Stock (qwen2.5:3b, 1.93 GB) | Delta | Clean cells broken (yours / stock) | Duplicates kept | Junk kept (yours / stock) | Net repair per GB (yours / stock) | Seconds (yours / stock) |
|---|---|---|---|---|---|---|---|---|
| 12345 | 97.5% | 22.2% | **+75.3** | 0 / 26 | 0 / 0 | 0 / 3 | 98.5 / 11.5 | 122 / 69 |
| 777 | 95.3% | 57.6% | **+37.7** | 0 / 8 | 0 / 0 | 0 / 0 | 96.3 / 29.8 | 108 / 80 |
| 4242 | 95.7% | 52.7% | **+43.0** | 0 / 9 | 0 / 0 | 0 / 1 | 96.7 / 27.3 | 111 / 70 |

Cards were made from a clean clone of mozilla-ai/otari-fight-night main with this repo's team.yml and prompts copied in.

Best card (seed 12345):

### Fight card: Otari Fight Night

**featherweight** beat the stock team by **+75.3 points**: net repair 97.5% vs 22.2% on 50 rows (58 messy, 81 problems), preset `medium`. Generated 2026-12-02T18:26:27+00:00.

Net repair = (dirty cells fixed - clean cells broken) / dirty cells. An untouched file scores 0. Removing duplicates and junk earns nothing (the referee can do that); keeping them costs.

#### Machine

- OS: Linux 6.18.33.2-microsoft-standard-WSL2 (x86_64)
- CPU: AMD Ryzen 9 8940HX with Radeon Graphics
- RAM: 7 GB
- GPU: NVIDIA GeForce RTX 5050 Laptop GPU (8151 MiB)
- Ollama 0.40.19, Otari 0.54.0 at http://localhost:8000

#### Stock vs your team

| | stock | yours |
|---|---|---|
| Team file | `teams/stock.yml` | `team.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:1.5b` |
| Net repair | 22.2% | **97.5%** (+75.3) |
| Problems fixed | 44 / 81 | 79 / 81 |
| Clean cells broken | 26 | 0 |
| Cells exactly right (reference) | 76.2% | 99.2% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 3 | 0 |
| Rows a model lost or garbled (kept as-is) | 9 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 43 | 45 |
| Request seconds (including failures) | 68.9 | 122.2 |
| Requests | 12 | 257 |
| Model weights loaded | 1.93 GB | 0.99 GB |
| Net repair per GB | 11.5 | 98.5 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 65.0%, vendor 29.4%, amount 92.3%, category 46.4%, note 33.3%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 92.9%, note 100.0%

#### Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 257 |
| Errors | 0 | 0 |
| Prompt tokens | 17568 | 154345 |
| Completion tokens | 6554 | 12602 |
| Avg gateway latency (ms) | 5711 | 446 |
| Cost | $0.00 | $0.00 |

#### Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| bin | qwen2.5:1.5b | 3 | 3 | 0.7 | 0 | 0 |
| collapse | qwen2.5:1.5b | 4 | 55 | 6.2 | 0 | 0 |
| amount | qwen2.5:1.5b | 50 | 50 | 21.0 | 0 | 0 |
| vendor | qwen2.5:1.5b | 50 | 50 | 18.8 | 0 | 0 |
| category | qwen2.5:1.5b | 50 | 50 | 23.2 | 0 | 0 |
| date | qwen2.5:1.5b | 50 | 50 | 31.5 | 0 | 0 |
| note | qwen2.5:1.5b | 50 | 50 | 20.8 | 0 | 0 |

##### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| bin | 551 | 60 | 0.4% | 0.6% | ollama: 3 |
| collapse | 3892 | 833 | 2.8% | 5.1% | ollama: 4 |
| amount | 29001 | 2475 | 18.9% | 17.2% | ollama: 50 |
| vendor | 33151 | 2023 | 21.1% | 15.4% | ollama: 50 |
| category | 28865 | 2647 | 18.9% | 19.0% | ollama: 50 |
| date | 40859 | 2100 | 25.7% | 25.8% | ollama: 50 |
| note | 18026 | 2464 | 12.3% | 17.0% | ollama: 50 |

Most request time: **date** (25.8%). Most tokens: **date** (25.7%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

#### Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://172.25.95.65:11434`
- Prompt bytes: stock 1746, yours 9036
- Answer-key check: no dataset ids or golden rows found in prompts

#### Reproduce

`TEAM=team.yml SEED=12345 PRESET=medium ROWS=50 make fight`. Messy file sha256 `4dfac1d1a095`. Team file sha256 `af3db576ca23`, stock `13571dac3037`.

#### All seeds (ROWS=50, PRESET=medium, same machine)

Seeds 12345, 777 and 4242 are the cards above; 1001, 2002, 3003 and 5005 were run afterwards with the identical team (same team sha `af3db576ca23`) to check that the delta holds.

| Seed | Ours | Stock | Delta | Broken (ours/stock) | Dup kept (ours/stock) | Junk kept (ours/stock) | Seconds (ours/stock) | Source |
|---|---|---|---|---|---|---|---|---|
| 12345 | 97.5% | 22.2% | +75.3 | 0 / 26 | 0 / 0 | 0 / 3 | 122 / 69 | ~/fight-cards (submitted) |
| 777 | 95.3% | 57.6% | +37.7 | 0 / 8 | 0 / 0 | 0 / 0 | 108 / 80 | ~/fight-cards (submitted) |
| 4242 | 95.7% | 52.7% | +43.0 | 0 / 9 | 0 / 0 | 0 / 1 | 111 / 70 | ~/fight-cards (submitted) |
| 1001 | 96.2% | 42.5% | +53.7 | 0 / 12 | 0 / 0 | 0 / 1 | 113 / 78 | ~/fight-lab |
| 2002 | 96.9% | 61.5% | +35.4 | 1 / 11 | 0 / 0 | 0 / 1 | 118 / 78 | ~/fight-lab |
| 3003 | 94.5% | 36.3% | +58.2 | 0 / 21 | 0 / 0 | 0 / 1 | 116 / 82 | ~/fight-lab |
| 5005 | 95.5% | 53.4% | +42.1 | 0 / 5 | 0 / 0 | 0 / 0 | 112 / 82 | ~/fight-lab |

**Average ours 95.9%, average stock 46.6%, average delta +49.3, worst delta +35.4, seeds won 7/7.**

## 2. Team

`team.yml` and every prompt it uses (`prompts/fw/`) are in the repo; the team sha256 on the card is `af3db576ca23`.
Tuning log with every change and its before/after score: [NOTES.md](NOTES.md).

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

### Ablation: does each stage earn its place? (seed 12345, ROWS=50, PRESET=medium)

Each variant is `team.yml` with one thing removed (files in `experiments/`), run once on the same seed.

| Variant | Net repair | Change vs full team | Column(s) that dropped | Broken | Dup/junk kept | Seconds | Stock in same run |
|---|---|---|---|---|---|---|---|
| full team | 97.5% | — | none | 0 | 0 / 0 | 122 | 22.2% |
| no-collapse | 84.0% | -13.5 | date 100->85, vendor 100->76, amount 100->92, category 93->82 | 0 | 5 / 0 | 110 | 19.8% |
| no-junk | 79.0% | -18.5 | none | 15 | 0 / 3 | 116 | 16.0% |
| no-amount | 81.5% | -16.0 | amount 100->0 | 0 | 0 / 0 | 87 | 19.8% |
| no-vendor | 76.5% | -21.0 | vendor 100->0 | 0 | 0 / 0 | 90 | 21.0% |
| no-category | 65.4% | -32.1 | category 93->0 | 0 | 0 / 0 | 87 | 16.0% |
| no-date | 74.1% | -23.4 | date 100->0 | 0 | 0 / 0 | 88 | 21.0% |
| no-note | 93.8% | -3.7 | note 100->0 | 0 | 0 / 0 | 87 | 19.8% |
| batch4 | 69.1% | -28.4 | date 100->90, amount 100->69, category 93->61 | 8 | 0 / 0 | 79 | 17.3% |

- **Category is the stage that matters most:** removing it costs 32.1 points, followed by date (-23.4), vendor (-21.0), junk routing (-18.5, all of it from 3 kept junk rows = 15 broken cells) and amount (-16.0). Note matters least (-3.7) while costing about 35 s.
- **Batch 1 is the lever:** the identical team at batch 4 on the vote stages loses 28.4 points (amount 100->69, category 93->61, date 100->90) and breaks 8 clean cells, a bigger loss than removing any single stage except category, in exchange for running about 43 s faster.
- **Collapse works through the referee's duplicate rule:** without it 5 duplicated ids are kept, and a duplicated id scores none of its repairs, so date, vendor, amount and category all drop even though their stages ran.

Our ablation shows why batch size matters for a 1.5B model: at batch 4 it loses 28.4 points, at batch 1 it scores 94.5–97.5% on 7 seeds.

## 3. Feedback (the friction log)

Specific beats polite.

**Where did setup or the fight slow you down or break?** Steps to reproduce if you can.

1. **HTTP 409 on the first fight.** On a fresh Otari with the default team.yml, `make fight` failed with
   `HTTP 409 'qwen2.5:3b' is already offered`. Both teams use the same model, so it got registered twice.
   Rerunning got past it, but a new user sees a crash on their first command.
2. **A 404 that didn't say which Ollama it hit.** On Windows + WSL, `host.docker.internal` pointed Otari at
   a Windows Ollama without the models, not the WSL one. The preflight just said 404. Printing the Ollama
   URL it called would have saved me the debugging. (Fix: `OLLAMA_URL_FROM_DOCKER=http://<WSL IP>:11434`.)
3. **Cold-start timeout.** The first preflight timed out while the model was still loading. A rerun worked.

After that, no failed requests in any scored run.

**What did you look for in Otari (dashboard, logs, config) and not find?**

- **The model's raw reply per request.** When a stage garbled a row, I wanted to see exactly what the model
  answered. Otari shows the request happened, its tokens and latency, but I couldn't find the prompt and
  response bodies, so I debugged from `fight-log.jsonl` and the clean CSVs instead.
- **Grouping by stage.** Usage is per API key, which is per team. My team has 8 stages under one key, so I
  couldn't see in Otari which stage was slow or token-heavy. The card's "Where the work went" table filled
  that gap, but a request tag or metadata field in Otari's usage view would make it native.
- **Which backend URL a model routes to.** During the wrong-Ollama problem above, I looked for where Otari
  shows the upstream URL it is calling for a model, and its health, and didn't find it.
- **Model load state / keep-alive.** Nothing showed whether a model was loaded or cold, which is what caused
  the preflight timeout.

**Would you put Otari in front of your own local models after this? Why or why not?**

Yes. Three reasons from this jam:

- **One key per app, with usage per key.** That gave me a clean split between the stock team and mine for
  free; I'd use the same thing to separate my own projects hitting one Ollama.
- **Proof of where a request ran.** The provider header on every response is how the card shows 100% local.
  For anything with private data, being able to *show* nothing left the machine matters more than being told.
- **Swapping backends without touching the app.** The team file names a model and Otari decides where it
  runs, so moving a stage to a different Ollama or a hosted model is a config change.

What would make it an easy yes: clearer errors when the upstream is wrong (the 404 above), and request bodies
or per-request tags in the dashboard for debugging.

## 4. Video

Link to your screen recording, up to 3 minutes, with your voice: `make fight` running, your fight
card, and what you changed in `team.yml` and why.

https://youtu.be/ZhkD6N6phHw

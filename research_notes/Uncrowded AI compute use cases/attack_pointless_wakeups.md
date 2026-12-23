# Attack on "Did anything that matters change?" (pointless agent wake-ups)

**Verdict: WOUNDED, badly. Do not lead with it.** The waste is real, even after a "skip if nothing changed" check. But a free code filter removes most of what a gate could save, shipping products already do "something changed, does it matter?", and several 2026 papers test close versions. What survives is a small measurement study, not a new product or method.

Reviewed 23 Dec 2026. [full] = paper text read at least through its main sections. [part] = relevant sections read. [tool] = page read through a summarising fetch tool. [search] = search summary only. [vendor] = seller's own claim. arXiv items are preprints.

## What is the closest prior work, and what does it leave open?

### Takeaway
No paper found measures the exact combination (office-type recurring jobs, real events, irrelevant changes, missed important events). But every ingredient has been published, and two groups (Microsoft Research and Meta) name the remaining piece as their own next step.

### Cited Findings
- **SentinelBench (Microsoft Research, June 2026) is the closest and was missing from the earlier notes.** 100 monitoring tasks in simulated email, chat, repo and finance apps. Its `wait_for` tool compares page text each second and, when something changed, asks an LLM whether the change meets the user's condition. That is this idea's gate. On 40-minute tasks it cost a median $0.48 against $4.65 for sleep-and-check, and completed 69 vs 56 of 100 tasks. Left open, in its own words: "realistic timing distributions" and "more subjective criteria (e.g., 'when any urgent bug reports come in')". [part] — [2606.05342](https://arxiv.org/abs/2606.05342)
- **WhatsApp/Meta WaOps (14 Dec 2026), also missing from the notes.** Agents investigated 10,408 distinct alerts in 30 days (about 350 a day). Engineers opened the pages of only about 19% of them. It already has rules, deduplication and storm control. "Triggering more selectively, such as skipping alerts that routinely clear on their own, is a direction for future work." [part] — [2612.21445](https://arxiv.org/abs/2612.21445)
- **HiMe (July 2026).** An agent turns a plain request into a cheap trigger, compared with running the same analysis every 5 minutes on wearable data. It saved 49x to 121x tokens. Recall changed from 0.57 to 0.43 and 0.58 to 0.52 on the two larger models, and rose on the two smaller ones. Limits: 47 artificially injected anomalies per model, numeric signals, and recall is conditional on the trigger having fired. [full] — [2607.21019](https://arxiv.org/abs/2607.21019)
- **2605.30152 (v2 Sept 2026).** A small graph model decides when a desktop assistant acts. Best of nine gates, yet its AUC (ranking quality, 0.5 = coin flip) is only 0.738 on "must act" and 0.639 on "must skip". The "21% fewer LLM calls" in our notes is the lower of two appendix results (25% and 21%). Leaves open: office jobs on a timer and cost of misses. [full main text] — [2605.30152](https://arxiv.org/abs/2605.30152)
- **SemMV (3 Dec 2026).** Saves LLM decisions about table rows and re-asks only for changed rows; 57% fewer calls. It never asks whether a changed row can be skipped by relevance to a multi-step job; every inserted or updated row costs a call. Less dangerous than the notes claimed. [most of paper] — [2612.05260](https://arxiv.org/abs/2612.05260)
- **Continuous Prompts / VectraFlow (Brown University).** Standing natural-language filters over live streams, including a news monitor that must "distinguish an earnings warning from routine commentary". Compares LLM, small decision-model and embedding versions; up to 9.5x throughput within 4% of baseline accuracy. This is "cheap relevance gate on a stream", without the downstream agent bill. [part] — [2512.03389](https://arxiv.org/abs/2512.03389); software release 15 Dec 2026 — [2612.25349](https://arxiv.org/abs/2612.25349)
- **Fast Models, Slow Evidence (Oct 2026).** Tests small decision models as gates before an LLM. Once the gate's own cost was counted, a claimed 23.9% saving became 4.3%. With thresholds chosen on held-out halves, the gate added at least one extra miss in 47% of splits. The authors advise against using it to skip generation on retrieval relevance. A direct warning for this idea. [part] — [2610.02267](https://arxiv.org/abs/2610.02267)
- **2609.34432 (production trace).** Confirms that 35.8% of tasks are agent-started and that groups repeating at most every 30 minutes hold 88.3% of recurring tasks. It says nothing on how many runs did nothing. Agent-started tasks are light: median 2 requests, 27.4k input tokens, 7.6 seconds. [full] — [2609.34432](https://arxiv.org/abs/2609.34432)
- **2612.25264.** Replaces polling for a message with a blocking wait. $1.33 per hour warm (measured), $11.97 uncached (derived). Every message addressed to the agent still wakes it; no relevance judgment. [most of paper] — [2612.25264](https://arxiv.org/abs/2612.25264)
- **2606.27009.** Not about wake-ups. It stops a writer/critic loop when drafts stop changing. [abstract and introduction] — [2606.27009](https://arxiv.org/abs/2606.27009)

**The three papers used to reject this area earlier**
- [2611.04100](https://arxiv.org/abs/2611.04100): partly relevant. Beyond the polling cost curve, it tests whether a small model matches an event to the right waiting task written in prose: 9 of 250 real wakes missed (3.6%), no false wakes; a keyword rule missed 52.8%. Boards were synthetic and "deliberately easy". So it does judge whether an event matters to a waiter, which its abstract undersells. [part]
- [2610.05334](https://arxiv.org/abs/2610.05334): does not support the rejection. Its "10% waste" is LLM calls aborted when a manager interrupts the agent, not wake-ups that found nothing. [part]
- [2604.05854](https://arxiv.org/abs/2604.05854): does not support the rejection. It checks whether a training process is still running. [part]

### Inferences
- The rejection was right in direction but rested on the wrong papers. SentinelBench, HiMe, Continuous Prompts and the shipping products below are the real reasons.
- It is alert triage plus a two-step cascade (cheap model first, expensive model second) under a new name. The only honest differences are: (1) the thing being skipped is a whole multi-step agent run, not one classification; (2) several changes are judged together per tick; (3) the job is stated in plain words with no labels. None is a new method.
- For triage-style jobs the gate must read the same new item the agent would read, so the gate can turn into the job itself.
- Microsoft and Meta are both positioned to close the remaining gap. It is not uncrowded.

### Gaps
- Security alert triage is very crowded. Only search summaries were seen for [2610.08406](https://arxiv.org/abs/2610.08406), [2611.33470](https://arxiv.org/abs/2611.33470) (reported to erase 31-44% of attack cases while removing about 90% of false alarms) and the survey [2605.08316](https://arxiv.org/abs/2605.08316).
- A paper titled "Adaptive alert prioritisation ... via learning to defer with human feedback" appeared in a search summary and was not opened.

## Do products already do it?

### Takeaway
Yes. The exact two-step (detect a change, then an AI decides if it matters) ships in at least three products. Rule filters are standard in the rest.

### Cited Findings
- **changedetection.io** (open source): "The AI evaluates every detected diff against your intent and silently suppresses everything irrelevant." [tool] — [README](https://github.com/dgtlmoon/changedetection.io)
- **Visualping**: "the AI classifies 83% of detected changes as not important", sampled across about 1.8 million active monitors, April 2026. No miss rate or validation given. [tool, vendor] — [Visualping](https://visualping.io/blog/how-visualping-cuts-false-positives)
- **Gumloop**: an agent writes a polling check in code; the agent runs only if the check passes; the check can call a "decision model" when a condition needs judgment. Default is every 5 minutes, and every poll is billed. [tool] — [docs](https://docs.gumloop.com/core-concepts/ai_trigger_creation.md)
- **Claude Code scheduled tasks**: GitHub triggers with filters by field, including labels, draft state and regex. [filter section read] — [docs](https://code.claude.com/docs/en/routines)
- **GitHub Agentic Workflows**: `skip-if-match`, plus a scripted `noop` before the engine starts. "The primary cost lever for most workflows is how often they run." No figure for runs that do nothing. [tool] — [docs](https://github.github.com/gh-aw/reference/cost-management/)
- **OpenClaw**: 30-minute default; skips only when the notes are empty. No relevance gate described on the page. [tool] — [docs](https://github.com/openclaw/openclaw/blob/main/docs/gateway/heartbeat.md)
- **n8n and Zapier**: filter steps before an AI step, per a review of the area that also says controlled studies of gating are absent. [tool] — [Zylos](https://zylos.ai/research/2026-12-01-script-gated-scheduled-agent-tasks/)

### Inferences
- What no product page showed is a tested miss rate. That is the only opening on the product side.

### Gaps
- OpenAI scheduled tasks were not verified; the search returned nothing usable.

## How much waste remains after an exact-change skip? (own test)

### Takeaway
A lot as a share, little as money. After the simple skip, 67-99% of remaining runs were still pointless. But filtering by event type (one line of code) removed 55-74% of that avoidable remainder, and running less often cut runs by a similar amount.

### Cited Findings
Data: public GitHub events from the [ClickHouse public copy](https://play.clickhouse.com/?user=play) of [GH Archive](https://www.gharchive.org/). No LLM was run.

**Test 1: 120 repositories, 3-16 March 2025, four simulated jobs.** 40 small (20-99 issue/PR events in two weeks), 40 medium (100-999), 40 large (1,000+), pseudo-randomly picked, at least 5 human participants each. "Changed" = any issue or PR event since the last tick. Relevance is my own rule per job.

Share of all ticks: no change / changed but irrelevant / relevant
| Job (relevant when...) | 5 min | 15 min | 30 min | 60 min |
|---|---|---|---|---|
| New issue opened by a human | 91.7 / 7.5 / 0.8% | 84.0 / 13.9 / 2.1% | 77.4 / 18.7 / 3.9% | 69.8 / 23.3 / 6.9% |
| New PR opened by a human | 91.7 / 7.0 / 1.3% | 84.0 / 12.6 / 3.4% | 77.4 / 16.8 / 5.8% | 69.8 / 20.6 / 9.6% |
| Comment from an outsider | 91.7 / 6.8 / 1.5% | 84.0 / 12.3 / 3.7% | 77.4 / 16.4 / 6.2% | 69.8 / 20.3 / 9.9% |
| Text contains a security word | 91.7 / 8.2 / 0.1% | 84.0 / 15.7 / 0.3% | 77.4 / 22.0 / 0.6% | 69.8 / 29.1 / 1.1% |

Pointless share of the runs left after the exact skip: 91/84/82/99% at 5 minutes, falling to 77/68/67/96% at 60 minutes (same job order).

Runs avoided compared with always running, four jobs pooled:
| Repo size, interval | Exact skip | + event-type filter | Perfect gate |
|---|---|---|---|
| Small, 5 / 30 / 60 min | 99.2 / 96.1 / 93.0% | 99.7 / 98.3 / 96.9% | 99.9 / 99.3 / 98.7% |
| Medium, 5 / 30 / 60 min | 96.7 / 87.3 / 80.2% | 98.9 / 94.8 / 91.2% | 99.6 / 98.2 / 96.7% |
| Large, 5 / 30 / 60 min | 79.3 / 48.9 / 36.1% | 91.7 / 73.4 / 62.5% | 97.8 / 90.1 / 83.9% |

**Test 2: relevance decided by humans later, not by my rule.** 12 very busy repositories, 17 March-13 April 2025. Relevant = a human opened an issue that maintainers labelled high priority, regression, security or release-blocking by mid-June. 475 of 5,807 human-opened issues qualified.
- 30-minute ticks: 12.7% no change, 84.7% changed but irrelevant, 2.6% relevant. Of the runs left after the exact skip, 97% were pointless.
- A code filter ("a human opened an issue") cut those runs by 72%, from 41.9 to 11.8 per repo per day, with no misses by construction (15 more high-priority issues were opened by bots and were left out of the test). A perfect gate would leave 1.2. So 89% of what remained was still irrelevant: this is the true space for a "does it matter?" judge.
- A basic word-count classifier trained on the prior 8 weeks, threshold set on training data, removed only 32% of the filtered issues and missed 35 of 475 important ones (7.4%; 95% interval 5.3-10.1%).
- Running every 60 instead of 5 minutes with only the exact skip cut runs 84% here (144.9 to 22.7 per repo per day) and 69% in Test 1 (23.9 to 7.3), at the price of up to an hour's delay.

**Money, illustrative.** Assumes 2 requests x 27.4k input tokens (the medians in [2609.34432](https://arxiv.org/abs/2609.34432)) and $2 per million input tokens (Sonnet 5 list rate in [2612.25264](https://arxiv.org/abs/2612.25264)), uncached, output ignored: $0.11 per run. For one 30-minute job on one very busy repo that is about $138 a month after the exact skip, $39 after the code filter, $26 with my basic classifier, $4 with a perfect gate. At 152k tokens per run (the Alea case below): $382, $108, $73, $11.

### Inferences
- The kill rule in fresh_openings.md (stop if under 20% of post-skip runs are no-ops) is NOT triggered. My reason to doubt the idea is different: free rules and slower schedules take most of the saving, and the rest is tens of dollars per busy job per month.
- The gate matters only for busy sources, jobs that need judgment, and expensive runs. That describes alert investigation, which is crowded.

### Gaps
- Test 1 is partly circular: relevance is itself a code rule, so a good enough rule scores perfectly. Only Test 2 avoids that.
- GH Archive lacks new commits on open PRs, label changes and CI status, so real "changed" ticks would be higher. March 2025 was used because later months look incomplete.
- Bots were identified by name pattern. Labels are noisy, vary by project, and some may be set at opening.
- Public repos are not company tickets, logs or inboxes. Ticks ran 24/7. Every run was assumed to cost the same.
- No small LLM was tested as the gate. It could do much better than word counts.
- Reproduce with `sim.py` and `urgent.py` in `/tmp/claude-0/s/131257169031/scratchpad/wk_scripts` (temporary folder; downloaded data was deleted).

## Who would pay, and is the cost real?

### Takeaway
The complaint is real but the evidence is a handful of single reports, and most of it concerns runs where nothing changed, which is already solved. Meta's alert numbers are the best evidence for the harder case.

### Cited Findings
- WhatsApp: about 81% of investigated alerts never had their page opened. The authors "accept this cost" because the answer must be ready early. — [2612.21445](https://arxiv.org/abs/2612.21445)
- Alea, one operator: 760 polling runs averaging about 152k tokens in 30 days, all silent. Fixed with a script that exits when nothing is new, i.e. the simple check. [tool] — [Alea](https://aleahq.com/transmissions/build-token-optimised-agent-harness-automations)
- Paperclip, one operator with 14 agents: about 90% of heartbeats idle, about 260 model calls a day removed. "Idle" meant no assigned issues, again the simple check. [tool] — [discussion 449](https://github.com/paperclipai/paperclip/discussions/449)
- OpenClaw issue: about 2M input tokens and $6 a day with zero activity. One user; cause never confirmed; closed as not planned. [tool] — [#64293](https://github.com/openclaw/openclaw/issues/64293)
- Hacker News: "the majority came from random claws running on cron." One unverified comment. [tool] — [HN](https://news.ycombinator.com/item?id=48755442)

### Inferences
- Likely payers are teams running agents on every alert. They already buy alert tools with noise reduction.
- WhatsApp's answer also cuts against the idea: a buyer may prefer waste to a late or missing answer.

### Gaps
- No buyer interview, price paid, or company-level bill for irrelevant-change runs was found.
- 19% opened does not mean 81% useless; the paper says engineers also respond from other tools.

## What is the best surviving version, and how do we kill it in week 1?

### Takeaway
A public scorecard: "How many important events do AI skip-gates miss?", scored on what humans later decided, always against free rules. Useful and doable, but modest.

### Cited Findings
- The two gaps it fills are stated by others: subjective criteria and realistic timing ([2606.05342](https://arxiv.org/abs/2606.05342)), and choosing triggers from what engineers act on ([2612.21445](https://arxiv.org/abs/2612.21445)).

### Inferences
- **Week-1 test:** reuse the 12-repo set above. Fix labels and time split first. Compare exact skip, code filter, slower schedule, word-count classifier, and one small open model reading the issue plus a one-sentence job description. Count the gate's own cost. Run the full agent twice on a sample to see how often it disagrees with itself.
- **Kill it if** the small model cannot remove at least 50% of the runs left after the code filter while missing at most 3% of important issues on held-out weeks. The word-count classifier to beat: 32% removed, 7.4% missed. These thresholds are my judgment.
- **Also kill it if** batching to hourly gets within 10 points of the gate's saving, or if the result holds on fewer than 8 of 12 repos.
- With 475 important issues, a 3% miss rate is about 14 misses, enough for a rough interval but not per-repo claims.

### Gaps
- No public dataset of company alerts with "did an engineer act?" labels was found. Without one, the strongest commercial version (alerts) cannot be tested solo.

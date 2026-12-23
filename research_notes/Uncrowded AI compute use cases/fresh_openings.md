# Fresh openings in efficient AI (Sept-Dec 2026)

Verdict up front: two candidates are good (A and B). The third (C) is real but weaker and is listed as a "watch", not a pick.
"Verified" below means the paper's own text was read (arXiv HTML/PDF). "Search-only" means only a search summary was seen. All arXiv items are preprints.
"No follow-up found" means web search plus about 30 arXiv API abstract queries on 23 Dec 2026. It is not proof that none exists.

## What changed in the last ~4 months that creates a new efficiency problem?

### Takeaway
Three shifts matter: (1) a large share of agent work now starts by itself on a timer; (2) open models that fit on one GPU are replaced every few months, while the scaffolding around them keeps growing; (3) GPU and memory costs rose while token prices moved around. Pricing changes alone give no open research question, because follow-ups already exist.

### Cited Findings

**Self-starting agents**
- Production trace, two weeks, 11.69M sampled requests, 948.4k sessions, a platform with over 10,000 GPUs serving open models such as GLM 5.2 and DeepSeek V4 Pro. "Agent-triggered tasks account for 35.8% of tasks". Recurring task groups with a median gap of at most 30 minutes hold 88.3% of recurring tasks. Verified — [2609.34432](https://arxiv.org/abs/2609.34432)
- Same paper, evidence against overselling: agent-triggered tasks are lighter (median input 27.4k vs 52.0k tokens; P90 5 vs 12 requests per task), and user-only sessions produce 61.0% of all requests. Verified — [2609.34432](https://arxiv.org/abs/2609.34432)
- Same paper: on weekday nights requests fall to 17.6% of the daytime level while GPU power stays at 80.0%. Verified — [2609.34432](https://arxiv.org/abs/2609.34432)
- Claude Code routines are now "scheduled tasks". They can run in an organization's self-hosted environment; the Claude Code cloud version is still in research preview — [Claude Code docs](https://code.claude.com/docs/en/routines)
- OpenClaw turned heartbeats into ordinary automation jobs, 30 minutes by default once enabled, with a skip only when the notes are empty — [OpenClaw docs](https://github.com/openclaw/openclaw/blob/main/docs/gateway/heartbeat.md)

**Fast replacement of open models**
- Same-size, Apache-2.0 releases that one person can test: Qwen3.5-27B (24 Feb 2026), Qwen3.6-27B (21 Apr), Qwen3.8-27B (5 Aug); Qwen3.5-35B-A3B (24 Feb), Qwen3.6-35B-A3B (15 Apr), Qwen4-35B-A3B (3 Dec). Dates are Hugging Face repo creation dates, read from its API — [Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B), [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- RSInfer: "new model families arrive every few weeks". Verified — [2612.05815](https://arxiv.org/abs/2612.05815)
- Forced hosted migrations: gemini-2.5-pro auto-routes to and bills as gemini-3.8-flash from 1 Dec; Sonnet 4.5 retired 30 Nov. Secondary tracker listing vendor sources — [Q4 changelog CSV](https://aibriefingnews.com/files/pricing-changelog-2026-q4.csv)

**Prices and APIs**
- OpenAI background completion windows of 2h and 8h, in public beta — [OpenAI docs](https://developers.openai.com/api/docs/guides/background). 30% and 40% below Standard, dated 17 Nov, per the [Q4 changelog CSV](https://aibriefingnews.com/files/pricing-changelog-2026-q4.csv)
- OpenAI 12-hour cache at 2.5x input write price (20 Oct); Gemini 4 Carbon from $2/$10 to $4/$20 (1 Dec); Gemini 4 cache writes at 1.25x from 12 Jan 2027 — [Q4 changelog CSV](https://aibriefingnews.com/files/pricing-changelog-2026-q4.csv)

**Hardware, energy, regulation (search-only, leads not facts)**
- Rental GPU prices reported rising over the prior three months — [Forbes, 4 Dec](https://www.forbes.com/sites/jonmarkman/2026/12/04/dont-call-it-a-gpu-glut-while-nvidia-rental-prices-are-rising/). DRAM prices reported up sharply in 2026 with more rises expected — [Seoul Economic Daily](https://en.sedaily.com/finance/2026/12/21/dram-prices-seen-surging-41-percent-on-hbm-long-term-deals)
- Texas SB 6 requires remote curtailment equipment for new loads above 75 MW; more rules pending — [804 Advisory](https://www.804advisory.com/blog/texas-and-the-data-center-surge-reforms-flexibility-and-open-questions). This is far above an ordinary enterprise server room.
- No adopted EU delegated act on AI energy measurement was found, and commentary says deployers have no energy reporting duty — [SomaAI](https://somaai.earth/ai-footprint/answers/eu-ai-act-reporting-ai-environmental-impact-deployers)

### Inferences
- Regulation is not a useful timing hook for a solo project now.
- Rising GPU rental prices strengthen the case for avoiding useless runs, but only where GPUs are actually full.

### Gaps
- Official vendor pages were not opened for every price. The CSV is a secondary source.
- The share of enterprise (not platform-wide) agent work that is scheduled is unknown.

## What do Sept-Dec 2026 papers say is unsolved?

### Takeaway
The clearest repeated admissions concern: signals about self-started work, whether scaffolding survives a model change, noise in accepting "improvements", and missing costs in reports.

### Cited Findings (all verified in the paper text unless marked)
- **Agent serving, 2609.34432**: "How can dynamic information from task initiation and workflow execution be selected and exposed to improve inference resource management and scheduling beyond request-level observations?" Also open: episode-based placement and adaptive KV retention. Traces: "We plan to release sanitized traces ... soon" — [link](https://arxiv.org/abs/2609.34432)
- **HEAR, 2610.06597**: no limitations section. States that benefits are "determined by the information and controls exposed by the serving stack" — [link](https://arxiv.org/abs/2610.06597)
- **A2Optimizer, 2611.36831**: keyword search of the text found no explicit limitations or future-work section — [link](https://arxiv.org/abs/2611.36831)
- **Assay, 2612.31832**: "Kept items are re-checked for correctness but not re-measured, so an item whose gain has turned into a loss stays"; "we do not correct the confidence level for multiplicity" — [link](https://arxiv.org/abs/2612.31832)
- **ShadowSched, 2612.14428**: leaves parts of cluster work and one positive early case to "a systematic study" in future — [link](https://arxiv.org/abs/2612.14428)
- **RSI of research agents, 2609.26457**: "a single noisy comparison can derail the outer loop's subsequent search"; "It is unclear which components drive performance and which, if any, are unused artifacts of earlier recursive self-improvement steps" — [link](https://arxiv.org/abs/2609.26457)
- **Aligning Autoresearch, 2610.38882**: future work is mostly about learned rubrics and online training, not compute efficiency — [link](https://arxiv.org/abs/2610.38882)
- **GUI agents survey, 2609.02309**: "the field still lacks honest efficiency accounting"; verifier, parser and orchestration costs "still lack a shared pricing framework" — [link](https://arxiv.org/abs/2609.02309)
- **Energy per goal, 2611.10315**: "Concurrent serving changes cache reuse and requires a separate evaluation". Only one goal at a time was measured. A warm cache removed 86% of uncached prompt tokens but only 8% of recovery energy — [link](https://arxiv.org/abs/2611.10315)
- **Stateless agents, 2610.07625**: "most configurations use a single run"; "cost estimates exclude the compute for running and evaluating experiments" — [link](https://arxiv.org/abs/2610.07625)
- **Harness transferability survey, 2612.33451 (20 Dec)**: "We found no Tier-1 study that followed a frozen harness through three successive releases of a frontier model family"; "None of the 21 coded studies estimates a complete budget response curve for the same transfer"; "No Tier-1 study directly measures whether permission checks, verification rules, and resource limits survive a change of model"; "Choosing which tools or middleware to retain requires component ablations on the receiving model" — [link](https://arxiv.org/abs/2612.33451)
- **RRSI, 2609.24972**: studies "frozen backbone models" and says broader validation is needed — [link](https://arxiv.org/abs/2609.24972)
- **agent-risk, 2610.16280**: "For the model release, replay settled none of 99 episodes" (old logs could not tell how a new model would behave) — [link](https://arxiv.org/abs/2610.16280)
- **RSI for token efficiency, 2612.22689 (14 Dec)**: only 3 of 15 method-benchmark pairs saved tokens at equal or better quality; break-even ranged from hundreds to tens of thousands of extra tasks — [link](https://arxiv.org/abs/2612.22689)
- **Proactive Memory, 2610.36967**: "Recipient benefit, interruption burden, end-to-end cost, and deployment safety require prospective measurements" — [link](https://arxiv.org/abs/2610.36967)
- **AgentTax, 2612.22614 (14 Dec)**: building a testbed with live agents on an emulated cluster "remains an open problem"; "leaving open how large the agent tax grows" on dev servers and CI runners — [link](https://arxiv.org/abs/2612.22614)

### Inferences
- "Frozen model" is a shared assumption across the self-improvement papers. It is false for companies running open models that change every few months.

### Gaps
- The full 2610.38882 text (300k+ characters) was searched by keyword, not read end to end.

## Which gaps are named by several groups but have no follow-up yet?

### Takeaway
A and B pass. Several tempting ideas fail because a follow-up already exists.

### Cited Findings

#### Candidate A: "Did anything that matters change?" for recurring agents
- **Problem:** a scheduled agent wakes, reads its whole context, and concludes there is nothing to do. The simple fix (skip if inputs are byte-identical) is now commonplace. The unsolved case is: something changed, but not in a way that alters the result.
- **Who named it:**
  - 2609.34432 (production scale of recurring work; open question 1 on initiation signals) — [link](https://arxiv.org/abs/2609.34432)
  - Zylos, 1 Dec 2026: no source it cites measures savings from gating schedules. Open questions include how much judgment a script can encode "before misses become invisible" and when a cheap LLM pre-filter beats a script — [link](https://zylos.ai/research/2026-12-01-script-gated-scheduled-agent-tasks/)
  - 2612.25264, 15 Dec 2026: a model polling every 30 s cost $1.33 per hour with a warm cache (measured) and $11.97 without (derived) — [link](https://arxiv.org/abs/2612.25264)
  - Field anecdote, one operator, Aug 2026: 760 polling runs, 115.8M tokens in 30 days, no user-visible output — [Alea](https://aleahq.com/transmissions/build-token-optimised-agent-harness-automations)
- **Closest work and what it leaves:**
  - Exact-change gates: [bb-change-gate](https://github.com/MarkLernReBar/bb-change-gate) (search-only) and GitHub's `skip-if-match` ("The cheapest run is the one that never starts the agent"), whose page gives no data on how many runs do nothing — [GitHub docs](https://github.github.com/gh-aw/reference/cost-management/). They cannot judge irrelevant changes.
  - 2605.30152: a small graph model decides when a personal assistant should speak, from desktop/mobile activity — [link](https://arxiv.org/abs/2605.30152). Not enterprise recurring jobs.
  - SemMV (3 Dec 2026): 57% fewer LLM calls for semantic filters over changing tables, recall/precision within about 1% — [link](https://arxiv.org/abs/2612.05260). Covers row filters, not multi-step agents with tools. This is the most dangerous neighbour.
  - Copula (1 Dec 2026): reuses identical steps across reruns. "requests for different inputs almost never coincide"; tools that depend on external state "belong in uncached nodes" — [link](https://arxiv.org/abs/2612.00629)
  - 2611.23570: skips another agent's message with a tested bound on answer change (search-only) — [link](https://arxiv.org/abs/2611.23570). Useful method to borrow, different problem.
- **Follow-up search:** no paper found that measures no-op share and missed-event rate for recurring agents.

#### Candidate B: "What can we delete?" when the open model is upgraded
- **Problem:** teams add prompts, checkers, tools and skills to patch a weak model. A new model arrives; the patches stay and cost tokens on every call, or break. Nobody knows cheaply which ones still help.
- **Who named it:**
  - 2612.33451 (no three-release study; safeguards untested) — [link](https://arxiv.org/abs/2612.33451)
  - 2609.26457 (unclear which parts are unused leftovers) — [link](https://arxiv.org/abs/2609.26457)
  - Anthropic, Mar 2026: harness components encode assumptions that "can quickly go stale as models improve"; it was hard to tell which were "load-bearing" — [link](https://www.anthropic.com/engineering/harness-design-long-running-apps)
  - 2610.16280 (old logs settled 0 of 99 episodes for a new model) — [link](https://arxiv.org/abs/2610.16280)
- **Cost evidence:**
  - Claude Code and Codex cost about 2x a bare harness with similar accuracy — [2611.12122](https://arxiv.org/abs/2611.12122)
  - Across 35 Qwen Code releases with the model fixed, later versions used nearly double the tokens with no significant quality gain — [2607.03691](https://arxiv.org/abs/2607.03691)
- **Closest work and what it leaves:**
  - SHarP (3 Oct 2026) already prunes harness modules one at a time and finds most harnesses redundant. It uses one model only (Qwen3.5-122B-A10B) — [link](https://arxiv.org/abs/2610.04178)
  - 2609.32459: a heavier harness's advantage shrinks from about 6 to 2.67 points from Qwen3-Max to Qwen3.7-Max, but heavier harnesses still help on open-ended repository tasks — [link](https://arxiv.org/abs/2609.32459)
  - MoMHa: cross-model transfer to 8 of 12 models; not upgrade-time removal — [link](https://arxiv.org/abs/2609.30967)
- **Left open:** per-component value across three successive open releases; whether a small probe predicts it; whether safety rules still fire.

#### Candidate C (watch only): agents overload shared internal systems
- 26-day trace of a university cluster: median Claude Code user polls the scheduler every 15 s vs 3.3 min for humans; agent file scans are 41x human; idle sessions hold 65% of agent DRAM; 34% of agent submissions repeat an earlier request exactly — [2612.22614](https://arxiv.org/abs/2612.22614)
- 2612.25264 independently attacks polling cost — [link](https://arxiv.org/abs/2612.25264)
- Weakness: essentially one group, one university cluster. The main fix (caching or push notifications) is ordinary engineering. The dataset of 2.05M tool calls is promised, not confirmed released.

#### Rejected after checking (follow-up already exists or poor fit)
- Using the new discounted completion windows for agents: already addressed by Conductor — [2612.27277](https://arxiv.org/abs/2612.27277)
- Statistical tests for false improvements: [REUSE 2609.33180](https://arxiv.org/abs/2609.33180), [Placebo Improvement 2612.02507](https://arxiv.org/abs/2612.02507)
- Cheaper search over harness edits: [HarnessWorld 2612.15249](https://arxiv.org/abs/2612.15249), [RRSI 2609.24972](https://arxiv.org/abs/2609.24972)
- Re-measuring AI-written engine speedups after upgrades (Assay's gap): no follow-up found, but it needs engine/kernel work and sits next to crowded auto-tuning. StackEvolve did "cross-version serving ports" by hand — [2612.16914](https://arxiv.org/abs/2612.16914)
- Recovery energy under concurrent load (2611.10315's gap): open, but the reported gain was 7.6% over always resuming, and it needs power measurement — [link](https://arxiv.org/abs/2611.10315)

### Inferences
- A is ranked first: simpler story, clearer buyer, an early kill test, and no direct paper found.
- B has stronger academic backing (a 20 Dec survey describes the missing study almost exactly), but that also invites fast competitors.

### Gaps
- An unpublished or differently worded follow-up could exist for either.

## Which could become a real product, and what is the cheapest first test?

### Takeaway
A could be a small gate placed in front of scheduled agents, with a stated miss rate. B could be an "upgrade audit" run each time a company swaps its open model. Both can be tested without GPU code.

### Cited Findings
- Practitioner guidance for B already exists: ablate each part on upgrade. Its stated downsides are recurring review work and dependence on eval quality — [designpattern.fyi](https://www.designpattern.fyi/patterns/scaffold_ablation_on_model_upgrade/)
- Main counter-evidence for B: a self-hosted harness was worth about +0.53 accuracy on Qwen3.6-35B-A3B and +0.49 on Qwen3.8-27B, so scaffolding value may barely decline — [2610.23480](https://arxiv.org/abs/2610.23480) (different model sizes, so not a clean trend)

### Inferences (experiment designs and costs are estimates, not sourced)
- **A, buyers:** platform teams running many scheduled agents (ticket triage, security/dependency checks, log digests, document drift).
- **A, first test (about 1 week):** build 8-10 recurring jobs from public data with timestamps (GitHub issues, commits, advisories). Replay history on a timer with one open model. Run every tick twice, so the model's own randomness is measured. Compare always-run, exact-change skip, cheap-model skip, and a learned skip with a tested miss bound. Report tokens saved and important events missed.
- **A, kill rule:** after the exact-change skip, if fewer than about 20% of remaining runs are no-ops, stop. The easy fix already won.
- **A, strongest argument against:** event triggers and hash checks may capture nearly all the savings. Recurring work is also lighter than user work, and on owned GPUs a skipped off-peak run frees capacity nobody needed. A missed security event can cost more than all the tokens saved.
- **B, buyers:** teams self-hosting open models with home-grown agents, and consultancies that migrate them.
- **B, first test (2-3 weeks):** one open agent, 6-8 removable parts, three same-size releases (Qwen3.5/3.6/3.8-27B), one public benchmark. Measure each part's score and token effect per release. Then test whether 10-20 tasks predict the full result. Include 2-3 safety rules and check that they still fire.
- **B, kill rule:** if the ranking of parts is the same on all three models, or run-to-run noise hides the differences, stop.
- **B, strongest argument against:** SHarP already does the pruning; the new part may look like "SHarP on three models". The audit may cost more than it saves for low-volume agents. Value may not decline at all.

### Gaps
- No buyer interviews or willingness-to-pay evidence for A or B.
- The no-op share outside one operator's anecdote is unknown. Measuring it is itself the first contribution.

# Hostile review: "Watch the work, then compile it" (A) and "Compiled AI goes stale" (B)

Reviewed 23 December 2026. **Verdicts: A is KILLED. B is WOUNDED: the general version is taken, and one narrow slice may survive.**

How sources were read: arXiv papers marked [full text] had their relevant sections read directly (limitations plus key results). [abstract] means only the abstract was read. [page summary] means a web page read through a summarising fetch tool. [search only] means it was seen only in search results, so treat it as weaker.

## 1. Closest prior work for A (watch, then compile)

### Takeaway
Every part of A exists, and one startup sells almost the whole pipeline: screen share to fixed code, with AI only at judgment points.

### Cited Findings
**The near-exact match**
- Caddi says it learns a workflow from a screen share and "turns what it learns into deterministic code that executes the workflow the same way every time", with AI "called only at the specific points where the task genuinely requires judgment" [page summary] — [Caddi, hybrid agents](https://www.trycaddi.com/blog/hybrid-agents)
- Caddi also has a "Discover" product that maps repetitive processes, and describes its approach as "Hybrid: code, with AI on judgment steps" [page summary] — [Caddi product page](https://www.trycaddi.com/product)

**Watching work**
- ECLAIR (May 2024) already proposed learning enterprise workflows with multimodal models, with 93% accuracy on a workflow-understanding task and 40% end-to-end completion. It names human-AI collaboration, validation and self-improvement as open [abstract] — [2405.03710](https://arxiv.org/abs/2405.03710)
- Work2Skill (Oct 2026) records screen, mouse, keyboard and accessibility data, turns them into skills, and released 350 human demonstrations [abstract + conclusion] — [2610.12984](https://arxiv.org/abs/2610.12984)
- OmegaUse-SOP (Sep 2026) turns expert demonstrations into editable procedures; tested with a power-sector client on five PVsyst tasks [abstract + introduction] — [2609.02149](https://arxiv.org/abs/2609.02149)
- ShowUI-Aloha (Jan 2026) turns in-the-wild desktop recordings into structured tasks an agent can execute [abstract] — [2601.07181](https://arxiv.org/abs/2601.07181)
- Activity Frames (Aug 2026) compiles passive screen capture with no model, and demonstrated a zero-token replay. That live replay was a single two-step routine [full text] — [2608.05784](https://arxiv.org/abs/2608.05784)

**A map built from recordings**
- Environment Maps (Mar 2026) merges screen recordings and execution traces into a structured graph of contexts, actions, workflows and domain definitions; 28.2% success on WebArena against 14.2% for the baseline [abstract] — [2603.23610](https://arxiv.org/abs/2603.23610)

**Compiling into cheap code**
- Compiled AI (Apr 2026): zero execution tokens on function calling, break-even at about 17 transactions [abstract + discussion] — [2604.05150](https://arxiv.org/abs/2604.05150)
- AutoRPA (May 2026): turns agent runs into RPA functions, cutting tokens 82-96% [abstract] — [2605.21082](https://arxiv.org/abs/2605.21082)
- TraceCompiler (Aug 2026): agent traces into mostly fixed workflows [full text] — [2608.02680](https://arxiv.org/abs/2608.02680)
- FlashScript (Oct 2026): code plus model calls only where judgment is needed; about 70x fewer input tokens [full text] — [2610.33876](https://arxiv.org/abs/2610.33876)
- ReTrace (Nov 2026): written procedure plus a few runs into a workflow; tested on 79 production procedures at 24% lower cost [full text] — [2611.14492](https://arxiv.org/abs/2611.14492)
- Compile, Then Page (Jul 2026): procedures compiled to executable pseudo-code; natural-language input was not evaluated [full text] — [2607.11346](https://arxiv.org/abs/2607.11346)
- ExecDroid (22 Dec 2026, one day before this review): compiles phone interaction trajectories to programs, with failure-driven recompilation [abstract] — [2612.36465](https://arxiv.org/abs/2612.36465)

### Inferences
- "Nobody has combined all of it in one paper" may be technically true, but it is an integration claim, not a research idea.
- The field moves monthly. A 2-4 week solo project on the general version would likely be overtaken.

### Gaps
- No single paper was found joining video, a business-object ontology and compiled code. Absence from these searches is not proof of absence.

## 2. Who sells this

### Takeaway
A is crowded from every side: OpenAI and Anthropic ship recording, process-mining incumbents ship the business map, and funded startups sell the full service.

### Cited Findings
**AI labs and big vendors**
- OpenAI: Record & Replay turns a workflow demonstrated on a Mac into a reusable skill. The output is a skill, not described as code [page summary] — [OpenAI docs](https://learn.chatgpt.com/docs/extend/record-and-replay). Shipped 18 June 2026 [search only] — [AlternativeTo](https://alternativeto.net/news/2026/6/codex-adds-record-and-replay-for-reusable-workflows-on-macos/)
- Anthropic: "Record a skill" in Claude Cowork, generally available 21 July 2026, Mac desktop, with optional narration; it can also update an existing skill [page summary] — [Claude changelog](https://claude.com/changelog/record-a-skill)
- Microsoft: retired its AI screen recorder. "Record with Copilot" is "deprecated and isn't available"; Microsoft points users to the standard recorder or computer use [page summary] — [Microsoft Learn](https://learn.microsoft.com/en-us/power-automate/desktop-flows/create-flow-using-ai-recorder)
- Google: Workspace has skills (saved instructions), but no record-and-replay feature was found [search only] — [Google Workspace help](https://support.google.com/workspace-studio/answer/18992393?hl=en)
- UiPath: Autopilot can build a runnable workflow from a process document or a task recording, as low-code or coded output. Video files are not listed [page summary] — [UiPath docs](https://docs.uipath.com/autopilot/other/latest/user-guide/build-rpa-workflows)
- Celonis: its Context Model "unifies operational data and business strategy, connecting systems, processes, documents, Task Mining, and simulation"; rolling out as of 15 December 2026 [page summary] — [Celonis community post](https://community.celonis.com/product-updates/celosphere-2026-highlights-apollo-context-model-and-more-6978)

**Startups**

| Company | Money | Traction | Source |
|---|---|---|---|
| Marble Cognition | $3.75M pre-seed, reported 2 Nov 2026 | EGYM, Mutares, Enam named. One unnamed customer: 90% less case-handling time (company-side claim) | [SiliconANGLE](https://siliconangle.com/2026/11/02/marble-cognition-raises-3-75m-for-its-ai-agent-workers-that-watch-and-learn-how-people-work/) [page summary] |
| Caddi | $5M seed, March 2025 | Law, wealth and accounting firms | [FinTech Global](https://fintech.global/2025/03/06/caddi-bags-5m-seed-funding-to-drive-ai-powered-workflow-automation-in-legal-and-financial-sectors/) [search only] |
| Mimica | $26.2M Series B, Sept 2025 | Enterprise task mining, pitched as training AI agents | [Financial IT](https://financialit.net/news/fundraising-news/mimica-raises-262m-make-ai-agents-actually-work-real-world) [search only] |
| Scribe | $75M Series C at $1.3B, Nov 2025 | Company cites 600,000 organisations | [Scribe](https://scribe.com/library/scribe-raises-series-c), [TechCrunch](https://techcrunch.com/2025/11/10/scribe-hits-1-3b-valuation-as-it-moves-to-show-where-ai-will-actually-pay-off) [search only] |

### Inferences
- The Marble article describes a workflow map, not an ontology or generated code. Caddi is therefore the closer match to A.

### Gaps
- No independent accuracy test was found for Marble or Caddi. Revenue figures were not found.
- Microsoft's reason for retiring its recorder was not stated. It should not be read as proof that the idea failed.

## 3. Closest prior work for B (compiled AI goes stale)

### Takeaway
Detection without an announcement, repair versus rebuild, and payback cost are all published, mostly in the last seven weeks. What they share is that the changed fact must be readable somewhere.

### Cited Findings
- **Biggest threat: "When Agent Skills Go Stale" (17 Nov 2026)** [full text] — [2611.22525](https://arxiv.org/abs/2611.22525)
  - Replays checks from past successful runs with no model calls and no description of the change, repairs only the affected part, and rebuilds if repair fails.
  - Accuracy improves by up to 67 points over using the stale version. On tax forms, rebuilding costs 1.24-2.28x the tokens of repair, and maintenance pays back after about 21-42 uses.
  - It uses real IRS form revisions, so "a new form" is already covered.
  - Stated limits: controlled changes that each alter one thing; four datasets; two models from one family. Replay also misses file-content changes outside what its checks record.
- **"When Nothing Announces the Change" (30 Nov 2026)** [abstract + limitations] — [2611.40585](https://arxiv.org/abs/2611.40585)
  - 787 tasks with silent changes. Each stored note carries live checks of the facts it depends on; it rejected 537 of 537 stale certificates.
  - Stated limits: a simulated environment, and live checks that read the changed fact through an API.
- **SkillGuard (May 2026)**: extracts environment contracts from skills and checks them; 100% precision and 76% recall on known drift. States that implicit or behavioural assumptions can be missed, and that long-term alert fatigue and human acceptance are unmeasured [abstract + limitations] — [2605.10990](https://arxiv.org/abs/2605.10990)
- **Certified Wrong (15 Dec 2026)**: a supplier weight limit changes and the agent's own checker keeps passing. Every value-losing run (8 of 8) had been cleared by its own checker. Passive alarms fired on all changes, but agents re-signed them without fixing the unit switch. Limits: synthetic supplier, one model family, at most two repeats per guard arm [full text] — [2612.23811](https://arxiv.org/abs/2612.23811)
- **PACE (Oct 2026)**: decides when to compile, including failed attempts and a drift hazard; payback is 2-16 uses [full text] — [2610.02932](https://arxiv.org/abs/2610.02932)
  - Only about 58%, 87% and 71% of test failures (three models) raised a detectable error. The rest silently reached a wrong state.
- **Context2Agent Bench (30 Nov 2026)**: a builder agent keeps a support agent current across six policy stages, over 668 tickets. Undocumented policy gaps caused severe failures in every model [abstract] — [2611.40555](https://arxiv.org/abs/2611.40555)
- **Repo2Skill-Evo (Aug 2026)**: six agents reach only 29.9-69.7% F1 at updating stale skills [abstract] — [2608.21964](https://arxiv.org/abs/2608.21964)
- **ExperienceCompiler (Dec 2026)**: replays every tool revision against the past runs behind it; incremental revision reproduced 47 of 47 linked instances against 30 for recompiling [abstract] — [2612.22033](https://arxiv.org/abs/2612.22033)
- **Cascade Lookups (Oct 2026)**: compiles SAP sales-order rules into lookup tables using real data, analyses drift, and suggests periodic rebuilds (for example quarterly). It is offline only and says drift-alert precision still has to be measured [full text of drift and discussion sections] — [2610.34258](https://arxiv.org/abs/2610.34258)

**Older theory that also covers B**
- Change detection with costly observations: [Data-Efficient Quickest Change Detection, 2012](https://arxiv.org/abs/1211.3729) [title only]
- Drift detection with few labels: [Adaptive Sampling under Label Scarcity, 2025](https://arxiv.org/abs/2511.02452) [abstract]
- Retrain, alert or roll back, each with a cost: [RAR, Nov 2026](https://arxiv.org/abs/2611.02251) [abstract]
- Concept drift in process mining already has a systematic review: [CONDA-PM, 2020](https://arxiv.org/abs/2009.05438) [title only]
- UiPath sells Healing Agent for screen changes: [UiPath docs](https://docs.uipath.com/agents/automation-cloud/latest/user-guide-ha/what-is-healing-agent) [search only]

### Inferences
- B as worded ("detect when to recompile, at the lowest cost") is no longer new.
- A deeper flaw: paying a stronger model to audit does not reveal an unannounced rule change if the new rule is written nowhere the model can read. It would confirm the old rule.

### Gaps
- PACE's cost model takes the drift rate as a given parameter. No source was found that measures how often real compiled workflows go stale.

## 4. What the papers list as unsolved

### Takeaway
Three gaps recur: artifact lifetime under drift, silent failures, and branches never seen in the examples.

### Cited Findings
- TraceCompiler: "We have no workflow versioning, invalidation, or contract monitoring... artifact lifetime under drift is unmeasured". One held-out case failed because its branch was never observed — [2608.02680](https://arxiv.org/abs/2608.02680)
- PACE: "Silent program failures and recovery from partially changed interfaces require further evaluation"; maintenance effort is excluded — [2610.02932](https://arxiv.org/abs/2610.02932)
- Compiled AI: does not characterise drift "over long deployment horizons"; targeted regeneration is future work — [2604.05150](https://arxiv.org/abs/2604.05150)
- ReTrace: "a change to an SOP or its tools may require rebuilding the workflow"; choosing traces that cover different branches is future work. Results on one procedure varied by up to 50 points across trace samples — [2611.14492](https://arxiv.org/abs/2611.14492)
- FlashScript: plans to test how caches and guards handle changing data — [2610.33876](https://arxiv.org/abs/2610.33876)
- Activity Frames: one user, one machine; screen capture is silent on intent; off-screen work appears only as gaps — [2608.05784](https://arxiv.org/abs/2608.05784)

### Inferences
- The first gap was partly closed in November by 2611.22525 and 2611.40585. A pitch citing only TraceCompiler would be out of date.

### Gaps
- Only the listed limitations were read. Follow-up work by the same authors was not checked.

## 5. Is there an uncovered slice?

### Takeaway
For B, one candidate: rule changes that no system can read, visible only through later human corrections that are few, late and biased. For A, only a small measurement question remains.

### Cited Findings
**A quick test run for this review (not published work)**
- Data: public SAP sales orders, January 2018 to December 2020, licence CC-BY-NC-SA — [SALT-KG dataset](https://huggingface.co/datasets/SAP/SALT-KG)
- Method: 500,908 orders. A lookup table (customer + order type + sales organisation -> most common value) was built on 2018, frozen, then scored on 268,364 later orders whose key existed in 2018.

| Field | Frozen, 2019 Q1 | Frozen, 2020 Q4 | Frozen, overall | Monthly rebuild | Copy the last order |
|---|---|---|---|---|---|
| Sales group | 86.4% | 60.0% | 70.8% | 92.7% | 97.7% |
| Payment terms | 90.9% | 81.0% | 86.1% | 96.3% | 97.9% |
| Shipping condition | 79.8% | 72.4% | 76.7% | 80.4% | 80.0% |
| Incoterms (header) | 89.0% | 79.6% | 86.0% | 89.7% | 90.2% |
| Sales office | 99.8% | 99.8% | 99.7% | 99.9% | 100.0% |

- Caveats: one SAP system, 2020 includes COVID, new customers excluded, and both adaptive baselines assume every correct answer is known immediately and for free.

**Related work on the candidate slices**
- Human overrides as a sign that a rule is outdated is already practitioner advice [search only] — [KoreaTechDesk](https://koreatechdesk.com/enterprise-ai-monitoring-human-overrides-business-process-drift)
- "How many recordings are enough?" has prior work: process mining already applies species-estimation statistics to log completeness [search only] — [extended abstract](https://dl.gi.de/items/890c173e-1b79-4e20-a11e-5151d5192e76), [SpeciAL4PM](https://ceur-ws.org/Vol-3758/paper-25.pdf)

### Inferences
- Staleness is real and large on real company data. But when correct answers are free, copying the last order beats or roughly ties a monthly rebuild. **No clever recompile detector is needed in that case.**
- The problem is interesting only when correct answers are scarce, late, or biased because staff accept whatever the system fills in.
- **Best surviving B:** "Which compiled rule went stale, when the only evidence is a few late, biased human corrections?" Measure wrong orders and cost per detected stale rule on SAP data, hiding most of the answers. It needs only a CPU and fits 2-4 weeks.
- **Kill test for week 1:** compare with copy-the-last-correction, a fixed monthly rebuild, and random spot checks at the same review budget. If a simple baseline is within about 1 point, stop.
- **Best surviving A:** drop the product. Ask "how many recordings before it is safe to compile?", tested on rare branches using public event logs. It is a modest, partly occupied question and unlikely to draw strong interest.

### Gaps
- The surviving B slice was checked with only a few searches. A dedicated novelty search is needed before committing.
- The SAP data has no record of human corrections, so scarce, late and biased corrections would have to be simulated. Reviewers will attack this.
- The non-commercial licence blocks direct product use of that data.
- No evidence was gathered that buyers would pay for this slice.

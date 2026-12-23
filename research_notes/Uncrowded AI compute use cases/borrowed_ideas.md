# Borrowed ideas: mature methods from other fields applied to AI compute cost and reliability

Searched 23 Dec 2026. Ranking: (1) "Is the next AI scan worth paying for?" = good. (2) "Audit the AI bill like an accountant" = good but with a real weakness. (3) no third idea passed; the nearest is listed as a maybe. "Not found" below means not found in the searches listed, not proof of absence. Search-only items (not opened) are marked.

## Q1. Which transfers are promising: method, AI problem, why better?

### Takeaway
Two survive. Best: use ecology's "unseen species" maths to forecast how many new, confirmed bugs the next AI agent run will find, and stop when the price is too high. Second: use accountants' dollar-weighted sampling to put an error bar on wasted AI spend.

### Cited Findings

**Candidate 1. Unseen-species forecast for repeated agent runs**
- Method: the chance that the next sample shows something new is about (things seen exactly once) / (number of samples). Software fuzzing already uses this as a stop signal — [STADS, 2018](https://arxiv.org/pdf/1803.02130), [Fuzzing Book](https://www.fuzzingbook.org/html/WhenToStopFuzzing.html)
- Problem is real and expensive. Anthropic: about a thousand runs, under $20,000 for the OpenBSD campaign, "several dozen more findings"; the winning run cost under $50 but "we can't know in advance which run will succeed". FFmpeg: several hundred runs, about $10,000 — [Anthropic](https://www.anthropic.com/research/mythos-preview)
- OpenAI: one October 2026 Linux campaign cost $1,213,430 in API credits; the post says a give-up rule for stalled exploit attempts would have saved significant cost — [OpenAI](https://openai.com/index/a-thousand-fewer-paths-to-root/)
- PROBE (26 Oct 2026; 2,457 bugs, 20 repos): one Muse Spark run has 15.9% recall, about $164 (mean of 5 runs); all five runs together reach 26.7%. Ten GPT-5.6 Luna runs give 7,472 distinct findings, and runs 6-10 still raised the total from 5,689 — [PROBE](https://arxiv.org/pdf/2610.35987)
- Snyk: 80 of 161 distinct unmatched findings appeared in only 1 of 5 identical runs, but 134 of 158 reference-matched findings appeared in all 5 — [Snyk VulnBench, June 2026](https://arxiv.org/pdf/2606.15762)

**Candidate 2. Dollar-weighted audit sampling of the AI bill**
- Method: auditors pick items with probability proportional to dollar value, then bound the total error; standard bounds are known to be conservative — [audit statistics paper](https://eprints.soton.ac.uk/444575/1/EL_Auditing.pdf) (search result, not fully read)
- Need: organizations "estimate" 26% of AI spend is wasted. This is a survey opinion (700 respondents, vendor-funded), not a measurement — [Harness, July 2026](https://www.prnewswire.com/news-releases/new-harness-report-reveals-enterprise-ai-spend-has-outgrown-the-systems-built-to-track-it-302837776.html)
- Replaying logs with another model is misleading for agents: only 3% of replayed states stayed valid, so real live re-runs are needed, and they cost money — [Replay Gap, Aug 2026](https://arxiv.org/pdf/2608.08239)

### Inferences
- PROBE arithmetic (mine): first Muse run = about 391 matched bugs for $164, or about $0.42 each. The next four add about 265 for about $656, or about $2.47 each: roughly 6 times the price. This assumes $164 is the per-run mean, as Table 3's caption says; it excludes checking and merging costs. "Matched" undercounts real bugs.
- Why counting raw findings fails: false or trivial findings look like new species forever, so the raw count says "keep going". Counting only confirmed findings is the fix to test.
- My toy simulation (synthetic data, invented parameters, not evidence about real agents): after 10 runs the forecast was 5.8 new real bugs, actual 5.2. The same formula on false findings forecast 343, actual 322. After 3 runs it was too high (26.1 vs 18.6).
- Same toy: the related "how many bugs are left in total" estimate (Chao) was badly low: about 40 against 169 hidden after 10 runs. So promise only a next-run forecast, never "you have found everything".
- Toy audit simulation (synthetic, skewed run costs, 60 audits): dollar-weighted error was 1.4 to 3.4 times smaller than uniform sampling at the same NUMBER of audits. At the same replay DOLLARS the advantage disappeared or reversed, because it selects expensive runs. Sampling by the square root of cost was slightly better or equal at mild and medium skew, and slightly worse at extreme skew. So the method pays when each check has a fixed cost (a human reviewer), not when the check is a full re-run.

### Gaps
- No public production dataset of agent-run costs was found; cost-concentration figures came from vendor blogs or one team's log.
- PROBE's paper text does not state that per-run findings are downloadable; probebench.com exposes only summary numbers in what was fetched. The first experiment may need fresh runs.

## Q2. Has it been done? Prior work by transfer

### Takeaway
Most obvious transfers were taken during 2026. The two candidates have close neighbours but no match found.

### Cited Findings

**Candidate 1, closest work**
- PROBE fits a stable-beta process (a species-type model) to repeated runs, and shows discovery looks unlimited, so false positives must pile up. It uses this to trade recall for precision by keeping findings repeated in n runs. No dollar-based stop rule or tested next-run forecast found in the text — [PROBE, Oct 2026](https://arxiv.org/pdf/2610.35987)
- A GitHub issue applies Good-Turing and Chao1 to 17 agent runs of one hacking exercise: next run about 1/15 likely to find something new. No cost or stop rule — [issue #8905, Oct 2026](https://github.com/AlexanderMattTurner/agent-glovebox/issues/8905)
- Rarefaction (a species-counting method) on repeated LLM brand queries; explicitly does not establish "a universal stopping rule" — [Sept 2026](https://arxiv.org/pdf/2609.05059)
- Reset-and-Discard studies diminishing returns when solving many known, checkable tasks, not finding an unknown number of bugs — [ReD, v1 Jan 2026](https://arxiv.org/pdf/2601.21522)
- Token-cost study of vulnerability agents: 200 traces; reduces cost within a run; abstract has no next-run forecast — [Oct 2026](https://arxiv.org/abs/2610.11602)
- Blog: capture-recapture for AI agent recall — [Towards Data Science](https://towardsdatascience.com/how-to-estimate-the-recall-of-ai-agents-with-capture-recapture/) (search result only)

**Candidate 2, closest work**
- Token-waste measurement: LLM judge marks removable text, checked by live removal; 41-46% of reasoning removed with performance largely kept. No dollar-weighted sampling or bound on dollars seen in abstract or keyword check — [Nov 2026](https://arxiv.org/abs/2611.07238)
- Three searches combining monetary/dollar-unit sampling with LLM or agent terms found no direct match.
- Counter-view: a vendor argues sampling misses the run that matters and everything should be scored — [Splunk](https://www.splunk.com/en_us/blog/artificial-intelligence/how-to-tell-if-your-tokens-are-paying-off.html) (search result only)

**Rejected because already done**

| Idea (field) | Prior work |
|---|---|
| Restart unlucky runs (search algorithms) | [ReD](https://arxiv.org/pdf/2601.21522), [restart monitors, Oct 2026](https://arxiv.org/pdf/2610.36544) |
| Where to place inspections (manufacturing) | [Critical Horizon, Feb 2026](https://arxiv.org/pdf/2602.09394), [Sherlock, Nov 2025](https://arxiv.org/pdf/2511.00330) |
| Sequential tests / early stopping of evals (clinical trials) | [AgentAssay, Mar 2026](https://arxiv.org/html/2603.02601v1), [EarlyEval, Sept 2026](https://arxiv.org/pdf/2609.02783) |
| Non-inferiority (clinical trials) | [stopping for agent loops, June 2026](https://arxiv.org/pdf/2606.27009), [LaunchDarkly guide](https://launchdarkly.com/docs/guides/experimentation/shipping-llm-changes.md) |
| Acceptance sampling (manufacturing) | [blog, July 2026](https://tianpan.co/blog/2026-07-02-acceptance-sampling-for-agent-output-manufacturing-qa): argued, not tested; but adaptive audit rates exist in [Dec 2026](https://arxiv.org/pdf/2612.06384) |
| Pooled testing (medicine) | [SIEVE, 7 Dec 2026](https://arxiv.org/abs/2612.10782): miss rate rises from 7.4% on one step to 55.7% on 32+, so pooling itself is risky |
| Rare errors get missed / batching bias (screening) | [Aug 2026](https://arxiv.org/pdf/2608.14737), [Judged in Company, Oct 2026](https://arxiv.org/pdf/2610.40241) |
| Fair split of shared cache cost (game theory) | [Shapley energy, Nov 2026](https://arxiv.org/pdf/2611.13802), [KV-cache billing, Sept 2026](https://arxiv.org/pdf/2609.24991) |
| When to stop searching (foraging) | [Aug 2026](https://arxiv.org/pdf/2608.08389), [July 2026](https://arxiv.org/pdf/2607.27083) |
| When to reset context (maintenance) | [net-savings trigger, Nov 2026](https://arxiv.org/pdf/2611.12122) |
| Which prompt sections matter (factorial design) | [ProCut](https://arxiv.org/pdf/2508.02053) already uses leave-one-out, Shapley and LASSO; 78% fewer tokens in production |

### Inferences
- Speed of crowding is itself a risk: SIEVE is two weeks old. Candidate 1 could be taken soon, since PROBE's authors already have the model and data.

### Gaps
- Demand response was not searched (judged crowded from general knowledge, unverified). Statistical process control, high-frequency trading, aviation near-miss reporting, query planning and call-centre queueing got no dedicated prior-work search; only related searches (abandoned generations, judge repeatability, forecasting) were run. No claim is made that they are open or closed.
- Several rejected items were judged from search summaries, not full papers.

## Q3. Which gives a surprising, easily explained result a company would pay for?

### Takeaway
Candidate 1. Pitch: "Your AI scanner always finds something new. We tell you when the next $100 stops buying real bugs."

### Cited Findings
- Buyers exist: frontier labs and Microsoft run repeated, costly scans — [Anthropic](https://www.anthropic.com/research/mythos-preview), [OpenAI](https://openai.com/index/a-thousand-fewer-paths-to-root/), [Hyenas/Microsoft, Dec 2026](https://arxiv.org/pdf/2612.04546)
- Hyenas shows checking is a real part of the bill: $1,279.8 of $4,718.0 went to validation — [Hyenas, Table 5](https://arxiv.org/pdf/2612.04546)

### Inferences
- **Experiment 1 (about 2 weeks).** Choose 5-8 small repos with known later-fixed bugs. Run one cheap agent 20 times each. Confirm findings by reproduction or known fix. From runs 1-5, forecast new confirmed bugs in runs 6-20. Compare with three simple rules: fixed run count, stop after two empty runs, and a fitted curve. Pass mark set in advance: forecast error clearly lower than the simple rules, and at least 25% spend saved while keeping 95% of confirmed bugs. Kill it if "stop after two empty runs" does as well. PROBE's cheapest full setting cost $8-15 per run over 20 repos, so generation should be tens to a few hundred dollars; merging and checking may cost more (PROBE's ten-run merge alone cost $1,007).
- **Strongest argument against 1.** Runs of the same model share blind spots. The forecast only covers what this model and prompt can find, and one missed critical bug may matter more than any saved spend. Also the maths is known, so novelty lies in the confirmed-only, per-dollar rule and the evidence.
- **Experiment 2 (about 2-3 weeks).** Generate 300-500 agent runs with full cost logs. Establish true waste by live re-runs with one fixed definition (for example, the run still passes without the step). Then test whether 60 sampled audits recover the true waste share, comparing uniform, dollar and square-root sampling at equal audit cost. Buyers: finance/FinOps teams and AI cost consultants.
- **Strongest argument against 2.** "Waste" has no agreed definition, and cheap automatic scoring of every run may make sampling unnecessary. The toy result also shows no benefit when audits are full re-runs.
- **Maybe 3, not recommended yet.** Insurance-style experience rating: blend one customer's short history with the group average to predict their AI cost on a flat-price plan. Two searches found no direct match, but it addresses pricing more than compute, needs private customer data, and the maths is standard.

### Gaps
- No buyer was interviewed and no willingness-to-pay evidence was found for either candidate.

# Attack on "When should you stop paying an AI to look for more?"

Checked 23 Dec 2026. **Verdict: KILLED as pitched.** A vendor already sells it, a 2018 study on real data found a simple rule did slightly better, and in my tests a fixed run count tuned on other repos was usually as good or better on real data. The AI bill is also the small part of the cost. A narrow research gap remains (see Q5). "Not found" means not found in my searches.

Labels: **REAL** = published per-run records. **REAL-DERIVED** = rebuilt from a published table. **SIMULATED** = invented data.

## Q1. What does PROBE do, is the gap real, and can its data be downloaded?

### Takeaway
The gap is real but narrow. PROBE models repeated findings but gives no dollar stop rule and no held-out forecast. Its data is not public yet. Another benchmark, HoF-Bench, does publish per-run data.

### Cited Findings
- PROBE (26 Oct 2026) fits a "stable-beta process" to how many findings appeared in exactly j of r runs: 5 Muse Spark runs and 10 GPT-5.6 Luna runs. It uses ALL deduplicated findings, "whether or not they match a historical bug" (Appendix E.2) — [PROBE](https://arxiv.org/pdf/2610.35987)
- It checks how well the model fits the same runs (p = 0.36 and 0.064). It does not predict later runs from earlier ones. Its "held-out" checks concern maintainer fix dates, the bug matcher and one overlap plot — [PROBE](https://arxiv.org/pdf/2610.35987)
- Its advice is to keep findings repeated in at least n runs, trading recall for precision. It concludes that new findings never run out, so false alarms must pile up — [PROBE](https://arxiv.org/pdf/2610.35987)
- An LLM panel judged 84% of findings that did NOT match a maintainer fix to be real bugs. "Unmatched" therefore does not mean "false alarm" — [PROBE](https://arxiv.org/pdf/2610.35987)
- Figure 8 gives real counts for reference bugs across 9 Luna runs: found by 0 runs 2,057; 1 run 108; 2: 59; 3: 35; 4: 35; 5: 27; 6: 26; 7: 21; 8: 30; all 9: 60 — [PROBE](https://arxiv.org/pdf/2610.35987)
- Data: the site says "Dataset forthcoming"; only a summary CSV is served — [probebench.com](https://probebench.com). The Hugging Face link in the PDF returned a 404 page.
- HoF-Bench publishes 7,600 pass records (95 known CVEs, 10 models, 2 settings, 4 passes), all 9,414 post-triage findings with judge verdicts, and per-pass cost — [paper](https://arxiv.org/pdf/2607.27030), [data](https://github.com/weareaisle/HoF-Bench)

### Inferences
- The earlier note was right about PROBE's gap, but wrong to suggest that a first experiment may need fresh runs.
- "Raw findings never dry up because of false alarms" is only partly supported. Many late findings may be real but unimportant.

### Gaps
- PROBE's per-repository, per-run matrix is not available.

## Q2. Has anyone already done it?

### Takeaway
Yes, in pieces, and one vendor sells nearly the whole pitch.

### Cited Findings
- **Cantina Apex (16 June 2026), closest.** From 1,610 production runs counting "validated" findings, it reports findings growing as compute^0.54 ("the next dollar still buys findings, but each one buys fewer"). The product "auto-detects saturation as it runs and stops once it has reached 95% of the estimated finding ceiling". 74% of long tests were still scaling at their budget; 24% had a clear ceiling — [Cantina](https://cantina.xyz/blog/ai-vs-human-security-audit-benchmark)
  - Left open: it fits curves within one run, "validated" means its own automated checker, data is private, and the post shows no held-out forecast error and no comparison with simple rules.
- **Crowdtesting, 2018.** Tested five capture-recapture variants and three simpler methods on 218 real tasks. Simplest rule ("Trend": stop after a set number of reports with no new bug) had median F1 0.607, 91.3% of bugs, 49.4% cost saved. Best capture-recapture variant: 0.579. The authors call Trend slightly better and more stable — [paper](https://arxiv.org/pdf/1805.03218)
  - Left open: human testers, not AI; no dollar value per bug.
- **Fuzzing (STADS, 2018).** Already frames cost-effectiveness as predicting discoveries from extra effort, and compares extrapolated with later observed coverage — [STADS](https://arxiv.org/pdf/1803.02130). A 2026 follow-up reportedly corrects for dependence between program elements (search summary only) — [slides](https://nimgnoeseel.github.io/assets/pdf/structrr-slides.pdf)
- **AI agent testing, Nov 2026.** Stops testing when the chance of an unseen failure type is small, valid even if checked after every test. Handles imperfect automatic labels; code released. It does not price the next discovery — [paper](https://arxiv.org/pdf/2611.15835)
- **AISLE.** On 50 CVEs, repeating the strongest model costs $41 to reach a reliability target; a mix of cheap models costs under $1 — [ICML 2026](https://icml.cc/virtual/2026/78010). So "switch model" can matter far more than "when to stop".
- HackerOne has applied removal-capture maths to AI vulnerability hunts, as an illustration — [HackerOne](https://www.hackerone.com/blog/ai-vulnerability-discovery-remediation-gap)
- A code-audit study found the eighth reading still adds 1.93 points, computed as a count of singletons (the same maths) — [paper](https://arxiv.org/pdf/2611.23250)

### Inferences
- Remaining novelty is one sentence: a public, held-out test of confirmed bugs per total dollar across repeated AI runs. That is a short paper or blog post, not a moat.

### Gaps
- Private methods at other vendors are unknown.

## Q3. Do the assumptions hold, and do simple rules do as well?

### Takeaway
The simple Good-Turing forecast runs too high. A better model forecasts well on large pools, but the decision it drives barely beats, or loses to, a tuned fixed count.

### Cited Findings
- Software inspection: estimators tend to underestimate defects, worst with fewer than four inspectors — [ISERN-97-22](https://ehealthinformation.ca/web/default/files/wp-files/isern-97-22.pdf)
- Repeated AI passes are more correlated than independent draws: models allowing for this fit better by over 100 ELPD (a predictive-fit score) — [HoF-Bench](https://arxiv.org/pdf/2607.27030)
- Capture-recapture on AI agent logs fails "silently" when records are lost in shared blocks or matched badly — [Dec 2026](https://arxiv.org/pdf/2611.41784)
- Counter-evidence against the crudest rule: in one practitioner's audit, stopping after ONE quiet round would have missed 12 of 29 high-priority findings; two quiet rounds caught them — [OpenAI forum](https://community.openai.com/t/when-to-stop-a-codex-audit-in-persistent-mode/1433621)

### Inferences

**Maths point.** Good-Turing (bugs seen once / runs) equals the average number of new bugs in the LAST run, averaged over all run orders. It is a smoothed "look at what the last run found", so it runs high while yield is falling.

**Test A, REAL (HoF-Bench).** Score = confirmed bugs minus price x runs, as % of the best fixed count chosen with hindsight for each case. "Price" = bugs a run must find to be worth it. Average runs in brackets.

| Rule | One model, max 8 runs, price 0.1 | price 0.5 | Ten-model mix, max 40 runs, price 0.1 | price 0.5 |
|---|---|---|---|---|
| Fixed count tuned on other repos | 98.1% (7.6) | 90.8% (2.8) | 97.8% (12.0) | 93.2% (3.9) |
| Good-Turing, min 3 runs | 96.0% (6.1) | 91.0% (4.1) | 93.8% (10.6) | 93.1% (4.9) |
| Always 5 runs | 94.7% | 85.5% | 89.4% | 93.2% |
| Stop after 2 empty runs | 94.4% (4.6) | 88.4% (4.6) | 88.1% (5.0) | 91.6% (5.0) |
| Stop after 4 empty runs | 97.7% (6.9) | 73.3% (6.9) | 95.3% (9.0) | 72.9% (9.0) |

- Forecast for runs 4-8, one model, one repo: actual average 1.17 new bugs. Good-Turing was 1.71 too high, average miss 2.26. Always guessing zero missed by 1.17; Chao by 1.10; the average ratio from other repos by 1.18.
- Fair reading: Good-Turing beats "stop after 2 empty" in most settings and needs no past data. It does not beat a count tuned on past repos in most settings.

**Test B, REAL-DERIVED (PROBE Figure 8, random run assignment, 40 draws).** New reference bugs in runs 6-9 after 5 runs: actual 59. Good-Turing +30 too high; Chao 9 too low; stable-beta average miss 7. After 3 runs (actual 111): +123, -51, and average miss 15. The forecast CAN work across about 2,457 bugs in 20 repos. Random assignment favours the model.

**Test C, SIMULATED (20-150 bugs per codebase, unequal detectability, max 40 runs).**
- Good-Turing vs tuned fixed count: 95.5% vs 93.3% at price 0.5, and 88.6% vs 83.0% at price 2 with independent runs. With shared blind spots in batches of 5: 95.1% vs 94.7%, and 87.9% vs 85.8%.
- If one false alarm per run passes checking, Good-Turing breaks: 65.5% vs 90.5% at price 1, because the "new confirmed" rate never falls below one. Imperfect checking matters more than correlation.

**REAL, leakage check (HoF-Bench).** New known CVEs per run, runs 1 to 8: 34.6, 8.7, 4.5, 3.0, 2.0, 1.8, 1.3, 1.2. New AI-triage-passed but unmatched findings: 75.9, 45.8, 31.8, 25.2, 20.3, 19.4, 16.1, 14.4 (my rough line-overlap grouping; some may be real).

### Gaps
- HoF-Bench gives scanners the right files, has 5-24 CVEs per repo, uses an LLM judge, and has 143 incomplete passes that I counted as misses. My 8-run sequences mix its two settings.
- No test on a full-repository, per-run public dataset was possible.
- Scripts and downloads (temporary): /tmp/claude-0/s/131257169031/scratchpad/stoprule_code and /tmp/claude-0/s/131257169031/scratchpad/stoprule_dl

## Q4. Who would pay?

### Takeaway
Big spend and repeated runs are real. I found no one asking to pay for a separate stop tool, and the expensive part is checking, not running.

### Cited Findings
- Anthropic: a thousand runs under $20,000 on OpenBSD; "we can't know in advance which run will succeed" — [Anthropic](https://www.anthropic.com/research/mythos-preview)
- OpenAI: $1,213,430 for one Linux campaign. Its "give-up condition" remark is about stalled exploit attempts inside a run, NOT repeated scans, so it does not support this pitch directly — [OpenAI](https://openai.com/index/a-thousand-fewer-paths-to-root/)
- Cloudflare: one run finds about half the bugs of multiple runs, re-runs keep finding new bugs, each extra pass costs roughly half the first, and it caps tasks per repo. It also runs its gap-filling agent "until it stops producing findings", a free simple rule — [Cloudflare](https://blog.cloudflare.com/build-your-own-vulnerability-harness)
- Contrast (a competitor to these scanners): a $315 scan produced about $128,000 of estimated triage labour, at $72/hour and 30 minutes per finding — [Contrast](https://www.contrastsecurity.com/security-influencers/the-hidden-cost-of-ai-security-scanners)
- Contrast: three identical Claude Security runs cost $250, $225 and $255; the third added 9 new candidates — [Contrast](https://www.contrastsecurity.com/security-influencers/mythos-5-the-determinism-problem)

### Inferences
- PROBE arithmetic: Luna's ninth run ($15) still finds about 12 new reference bugs, about $1.25 each. Extrapolating my fit, generation cost reaches about $12 per bug at run 100 and about $100 only near run 1,000 (far beyond the data, so only indicative). "The next $100 stops buying real bugs" is almost never true for cheap models if only the AI bill counts.
- Run 10 would add about 295 new raw findings. At Contrast's $36 each that is about $10,600 of human checking against $15 of AI cost.
- Buyers with this problem are scanner vendors and large security teams, who can build it.

### Gaps
- No buyer interviewed. No willingness-to-pay evidence found.

## Q5. Does the wider version survive, and what is the best remaining version?

### Takeaway
The wider version is worse: every named area is occupied. The best remnant is a small public study, not a product.

### Cited Findings
- Document review: stopping when the expected value of more screening no longer beats its cost — [June 2026](https://arxiv.org/pdf/2606.07071); stopping with Chao's estimator — [2024](https://arxiv.org/pdf/2404.01176)
- Research agents: marginal-value pruning — [Aug 2026](https://arxiv.org/pdf/2608.08389); a stop controller using information gain, search cost and an "all-dry" signal — [HepUKE](https://arxiv.org/pdf/2610.12862)
- Coding agents: stopping after the same patch passes twice saves 23%, but the study did not establish that quality is preserved — [Nov 2026](https://arxiv.org/pdf/2611.22901)
- Agent loops: stopping when drafts stop changing cuts tokens 38% — [June 2026](https://arxiv.org/pdf/2606.27009)

### Inferences
- **Best remaining version:** "Your next dollar: rerun, switch model, or check what you have?" Count human checking cost, and choose among the three.
- **Week-1 kill test (free, HoF-Bench):** hold out each repo. Compare that chooser with "rotate cheap models for a fixed number of passes tuned on the other repos", charging $36 per finding checked. Kill it unless it gives at least 10% more net value on held-out repos.
- **Expected result: it probably fails.** At low and middle prices in Test A the tuned fixed count was already within about 1-9% of the hindsight best, leaving little room. More room (11-16%) appears only when a run must find a whole bug to pay off.

### Gaps
- I did not run the three-way chooser. Data-quality checks and test generation got no dedicated search.

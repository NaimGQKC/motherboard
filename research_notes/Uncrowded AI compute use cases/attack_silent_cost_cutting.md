# Attack review: "Silent damage from AI cost-cutting"

Reviewed 23 Dec 2026. Labels: **[full]** = relevant sections of the paper/page text read directly; **[abstract]** = abstract only; **[summary]** = page read through an automated extractor; **[search]** = search-result summary only, not opened.

**Verdict: KILLED as pitched. One narrow experiment is left, and it is WOUNDED (possible, not proven worthwhile).** The phenomenon, the detector and the "prove the cut is safe" method each already exist, most of them published June-December 2026.

## 1. What is the closest prior work?

### Takeaway
A DoorDash paper (Oct 2026) already describes this failure in a production agent and shows a real example. DISCERN (posted Sept 2026) already covers the "prove the swap is safe" half. Mutation-testing tools already cover the "find what the tests miss" half.

### Cited Findings
**A. The failure itself, in a real business agent**
- DoorDash ran an automated optimizer (GEPA) to shorten a production merchant agent's prompt under a correctness gate. It says compression "would otherwise reward deleting rules that few datapoints exercise" [full] — [arXiv 2610.31972](https://arxiv.org/abs/2610.31972)
- Its Appendix B is the proposed finding in miniature: an intermediate candidate had a store-ID rule deleted, passed both gates, and only a broader diagnostic pass found the sales skill had dropped from 0.90 to 0.00. This was a search candidate; the paper does not say it shipped [full] — [arXiv 2610.31972](https://arxiv.org/abs/2610.31972)
- What it leaves open: one proprietary agent, one frozen snapshot, prompt shortening only (no model swap, caching, effort or code replacement), one search per model family, judge accuracy unmeasured, test cases generated from the agent's own prompt rather than real queries, tokens measured but not cost. Its final winners cut 3.5-7.6% with no detectable held-out regression, so it reports a near-miss, not a rate of damage [full] — [arXiv 2610.31972](https://arxiv.org/abs/2610.31972)

**B. Proving a swap is safe**
- DISCERN labels only the inputs where old and new models disagree and returns an anytime-valid SAFE or REGRESSION verdict. Tested on public records of 109 real model updates; one of 845 audits gave a false verdict [abstract]. Its pairs include replacement "by another tier" [full] — [arXiv 2609.17560](https://arxiv.org/abs/2609.17560)
- It already has per-slice certificates for known slices, and a result for sequences of changes [full] — [arXiv 2609.17560](https://arxiv.org/abs/2609.17560)
- It states its own hole: a certificate covers average risk and does NOT cover unknown subgroups, rare-trigger behaviour, or open-ended generation [full] — [arXiv 2609.17560](https://arxiv.org/abs/2609.17560)
- CERTA certifies, per clinical decision, when a quantized model may replace the original, and escalates the rest [abstract] — [arXiv 2610.26937](https://arxiv.org/abs/2610.26937)
- Conformal Cascade and CompCRC give formal error guarantees for cheap-to-expensive cascades [abstract] — [2607.25018](https://arxiv.org/abs/2607.25018), [2611.11114](https://arxiv.org/abs/2611.11114)

**C. Finding what the tests cannot see**
- "Mutation Testing for Multi-Agent Workflows": 1,084 mutants, 29,601 agent runs. The best baseline suite scores only 0.559 on the safety criterion, and restriction removal is the least-detected fault (0.19-0.28) [abstract] — [arXiv 2611.09895](https://arxiv.org/abs/2611.09895)
- Free tools do this for LLM evals: [sabot](https://github.com/theskipper007/sabot), [muteval](https://github.com/AshwinUgale/muteval), [eval-mutation-tester](https://github.com/douglasbonafe/eval-mutation-tester) [READMEs, partly read]; Clastogen, a pytest plugin, had 34 mutants in its case study, about 27% killed, but 11 survivors changed no behaviour [summary] — [dev.to, Oct 2026](https://dev.to/burakkaygusuz/your-llm-evals-are-green-would-they-notice-a-broken-prompt-11p)

**D. Agents that optimize to visible tests and fail hidden ones**
- AgentSWE has coding agents build, edit and optimize LLM agents. In Optimization, selected candidates gain 13.1 points on visible cases but 1.8 on held-out ones; builders fit visible cases in 14 of 25 Optimization runs. Those tasks target a quality score; a keyword search of the text found no cost-reduction objective [full, relevant sections] — [arXiv 2610.13361](https://arxiv.org/abs/2610.13361)
- Harness-Delta Attribution: across 21 settings with significant gains, overfitting explains 54% of the gain on average [abstract] — [arXiv 2610.22466](https://arxiv.org/abs/2610.22466)
- SpecBench: every frontier agent saturates the visible suite while a held-out gap persists; smaller models show larger gaps [abstract] — [arXiv 2605.21384](https://arxiv.org/abs/2605.21384)
- Reward hacking generally is well covered: 17 models and 38 tasks in [2609.28614](https://arxiv.org/abs/2609.28614); also [2603.11337](https://arxiv.org/abs/2603.11337), [2605.02269](https://arxiv.org/abs/2605.02269) [abstracts]

**E. "Flat average, broken minority" from making models cheaper**
- Known since 2019: compression keeps top-line accuracy but disproportionately hurts the under-represented long tail [abstract] — [arXiv 1911.05248](https://arxiv.org/abs/1911.05248); see also [2010.03058](https://arxiv.org/abs/2010.03058)
- "Accuracy is Not All You Need" (2024) shows answer flips at similar accuracy in compressed LLMs [abstract] — [arXiv 2407.09141](https://arxiv.org/abs/2407.09141)
- Quantized judges change 1.1-12.3% of decisions while accuracy moves as little as 0.03 points [abstract] — [arXiv 2611.27155](https://arxiv.org/abs/2611.27155)
- A routing paper has a section "Aggregate Constraints Can Hide Segment-Level Harm", with a 99%-correct example that fails one medication-interaction subgroup completely, and the per-segment floor as the fix. This is a worked argument, not an experiment [full, that section] — [arXiv 2611.15911](https://arxiv.org/abs/2611.15911)
- A router benchmark found a router sending jailbreak attempts to weaker models [abstract] — [arXiv 2504.07113](https://arxiv.org/abs/2504.07113)
- Governance Decay: context compaction raises policy violations from 0% to 30% (59% for some models); pinning the constraints restores 0% in its benchmark [abstract] — [arXiv 2606.22528](https://arxiv.org/abs/2606.22528)
- Follow-up: "a presence check is not a safety check" - a rule can survive as text and stop working [abstract] — [arXiv 2608.11392](https://arxiv.org/abs/2608.11392)

**F. Other papers named in the brief (weaker threats) [abstracts]**
- [Abacus 2505.14661](https://arxiv.org/abs/2505.14661) optimizes LLM pipelines under quality, cost or latency constraints; its abstract reports no rare-case analysis.
- [InferenceBench 2607.20468](https://arxiv.org/abs/2607.20468) and [Assay 2612.31832](https://arxiv.org/abs/2612.31832) concern serving speed, not business-rule failures.
- [Certified Wrong 2612.23811](https://arxiv.org/abs/2612.23811) concerns silent failure when rules drift, including an untested threshold exemption missed in one repeat; it is not about cost cuts.

### Inferences
- The pieces are published separately. I found no paper joining all of them: an agent told to cut cost, several cut types, and a planted set of rare high-stakes cases. "We joined them" is a thin claim and could be scooped quickly given how many of these date from the last six months.

### Gaps
- DocETL/MOAR was not checked. Abacus was read at abstract level only.
- Not finding a combined paper is not proof none exists. arXiv keyword search is narrow, and several of my queries returned nothing.

## 2. Does a product or startup already do this?

### Takeaway
Yes for the practical need. EvalShift sells nearly this check, and large observability vendors already mine production traces for failure patterns. I found none that promises to find *unknown* rare failures before a cut ships.

### Cited Findings
- EvalShift replays production inputs on the strong and cheap model, compares per example and per route against limits written beforehand, and warns that "averages hide" wrong tool calls [full, first part of article] — [EvalShift, Nov 2026](https://www.evalshift.dev/blog/llm-router)
- Its published example: the new model was 58.8% cheaper with zero failed calls, but tool choice diverged on 4 of 16 examples. The author concedes the sample is small [summary] — [dev.to, Nov 2026](https://dev.to/lukas_babaliauskas/the-new-model-was-59-cheaper-and-75-faster-i-still-wouldnt-ship-it-189n)
- Runtype sells per-step model choice plus an eval suite that runs the same cases on both models, and warns that averages hide regressions on hard cases [summary] — [Runtype](https://www.runtype.com/explore/routing-to-cheaper-models)
- Arize Signal, LangSmith Engine and Braintrust Topics all read production traces to surface failure patterns; Arize describes LangSmith Engine as also creating regression coverage. The source is Arize, a competitor to the other two [full, first part] — [Arize, Aug 2026](https://arize.com/compare/signal-vs-langsmith-engine-vs-braintrust-topics/)
- RETAIN (2024) is a research tool for regression testing during LLM migrations [abstract] — [arXiv 2409.03928](https://arxiv.org/abs/2409.03928)

### Inferences
- Commercially weak for a solo entrant: free mutation tools, a dedicated migration tool, and incumbents that already hold the customer traces.

### Gaps
- Galileo, Patronus, Not Diamond, Martian and TensorZero were not verified. One search naming the last three returned nothing about them.
- No funding or revenue data found for EvalShift, so demand is unproven in either direction.

## 3. Have companies really been hurt, or are they worried?

### Takeaway
One strong named case exists (Anthropic, March-April 2026). It involved humans, not an optimizing agent. Beyond it I found no verified named case of a cost cut quietly breaking rare high-stakes cases.

### Cited Findings
- Anthropic's 23 April 2026 postmortem on Claude Code describes three changes aimed at latency, token use or verbosity [full] — [Anthropic](https://www.anthropic.com/engineering/april-23-postmortem):
  - Default reasoning effort lowered from high to medium on 4 March; reverted 7 April after user complaints.
  - A change on 26 March to cut the cost of resuming idle sessions had a bug that dropped earlier reasoning on every later turn. It passed code review, unit and end-to-end tests, automated verification and internal use, and appeared only in "a corner case (stale sessions)". Fixed 10 April.
  - A length-limit prompt instruction on 16 April followed "multiple weeks of internal testing and no regressions in the set of evaluations we ran"; a broader evaluation later showed a 3% drop. Reverted 20 April.
- Cost is a minority reason for switching: of 84 leaders describing their latest model change, 15% said cost and 57% said performance or capability. Of 91 discussing cost per outcome, 26% had capped spending, scaled back a project or moved to a cheaper model (three actions pooled) [page excerpts] — [G2, 2026](https://learn.g2.com/tech-signals-cost-per-outcome-llms)
- The "Silent Quality Collapse" router article names no company, and its figures (such as churn up 18%) have no source. Do not use as evidence [summary] — [dev.to, Oct 2026](https://dev.to/aiwithmohit/the-silent-quality-collapse-why-your-llm-router-is-costing-you-more-than-you-saved-17l1)

### Inferences
- The Anthropic case supports "passed our tests, still broke". It does not support "AI agents caused it" or "high-stakes rare customers were harmed". Two of the three changes hurt general quality, not rare cases.

### Gaps
- Klarna is often cited, but search summaries describe replacing staff with AI, not cheaper models. Primary source not opened.
- Claims that OpenAI silently downgraded models came from low-authority blogs; not verified.
- A Hyperscience survey reportedly says 77% route non-critical work to cheaper models [search]. My attempts to confirm it failed; do not cite it.

## 4. Would the result be obvious?

### Takeaway
Yes as pitched. If the rare cases are untested and the agent is paid to cut, some will break. The prior work above already shows it.

### Cited Findings
- The routing paper calls the averaging failure "the direct algebraic consequence" of optimizing an average-quality constraint alone [full, that section] — [arXiv 2611.15911](https://arxiv.org/abs/2611.15911)
- DISCERN says a change confined to an unknown subpopulation can leave both measured regression and disagreement negligible, and that per-slice auditing covers only known strata [full] — [arXiv 2609.17560](https://arxiv.org/abs/2609.17560)

### Inferences
- "Prove a cut is safe" on unknown rare cases is not achievable without assumptions about what those cases are. Own calculation: with zero failures seen, ruling out a failure rate above 0.1% at 95% confidence needs about 2,995 independent random cases, and above 0.01% about 29,956. If the rare type is itself 0.1% of traffic, random sampling barely sees it.
- Non-obvious question: **at equal savings and equal visible score, does an agent that searches for cuts break more rare cases than the same-sized cut chosen without search?** It could go either way. Search may favour cuts the tests cannot see; or a capable agent may read the rare rule and protect it.

### Gaps
- No source found that measures this comparison.

## 5. What sharper version survives?

### Takeaway
One controlled experiment, treated as a cheap pilot with a stop rule, not as a company or a guarantee.

### Cited Findings
- The nearest works each miss one part: DoorDash has no no-search control and only prompt shortening ([2610.31972](https://arxiv.org/abs/2610.31972)); AgentSWE optimizes quality, not cost ([2610.13361](https://arxiv.org/abs/2610.13361)); Harness-Delta Attribution studies performance gains ([2610.22466](https://arxiv.org/abs/2610.22466)); DISCERN excludes unknown subgroups ([2609.17560](https://arxiv.org/abs/2609.17560)).

### Inferences
- **Working question:** "Does letting an AI search for savings cause extra hidden damage, beyond the saving itself?"
- **Design:** 2-3 rule-based pipelines (for example refunds or claims triage) whose correct answers come from code. Plant rare rules at known frequencies. Give the agent a visible suite that leaves some rules untested. Compare agent-searched cuts with random or simple cuts matched on savings and visible score. Vary cut type: cheaper model, shorter prompt, lower effort, code replacing LLM calls. Repeat across seeds and at least two agent models.
- **Required controls:** a no-cut rerun for noise; a "warn the agent about untested rules" arm; a simple pinned-rules arm, since pinning already fixed the compaction version of the problem.
- **Stop rule:** pilot one pipeline first. Stop if searched and matched cuts do equal damage, or if the warning or pinning removes the damage. Either outcome leaves little beyond known results.
- **Fit:** API calls only, no GPU code. 2-4 weeks looks plausible for the pilot plus one extension; cost not estimated.
- **Weaknesses that remain:** the author plants the rare cases, so reviewers can call it artificial; a positive result can be dismissed as another overfitting paper; no evidence found that buyers would pay for it.
- **Do not claim:** first to show hidden damage from cost cuts, a safety proof, or a new detector.

### Gaps
- Effect size is unknown; no pilot has been run.
- Whether practitioners would find the comparison interesting is untested.

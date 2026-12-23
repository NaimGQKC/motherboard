# Attack on "Spend an AI video budget across a whole project, not per clip"

**Verdict: KILLED as pitched. A narrower question survives, with small expected savings.**
The headline novelty ("nobody allocates a video budget across many prompts or shots") is false as of
Nov 2026. The trivial rule "one try per unfinished shot, go round again, stop after K tries" is
mathematically optimal unless you have extra information about which shots are hard. On the data I could
get, extra information adds roughly 3–12% over that rule.

Searches run 23 Dec 2026. Most sources are arXiv preprints. Scripts:
`/tmp/claude-0/s/131257169031/scratchpad/vb_scripts/` (temporary); downloads in
`/tmp/claude-0/s/131257169031/scratchpad/vb_dl/`.

## What is the closest prior work, and what exactly does it leave open?

### Takeaway
VidRouteBench (Nov 2026) already chooses model AND number of samples per prompt under a budget shared by a
group of prompts. AgentMV (May 2026) already solves a global budget across segments of one project.
ShotFix and GIVER already run stop-when-accepted retry loops per shot. The earlier notes missed all four.

### Cited Findings
**Directly on the idea**
- VidRouteBench: 16 model/setting arms, 64,109 clips, 121× cost range. "Routing over (arm, number of samples), budget shared by all 87 panel dev prompts"; also tested with the budget held within groups of 5, 10, 20 and 40 prompts. Gain over the prompt-blind baseline: +0.160 when choosing arm and sample count, +0.111 when choosing arm only, +0.049 for prompt-blind resampling, +0.793 for an oracle. In predicted win rate, +0.160 is only 54.0% vs 50%. — [arXiv 2611.28099](https://arxiv.org/pdf/2611.28099), [code and data](https://github.com/dayuwang401/VidRouteBench)
- Same paper, small projects: with 5-prompt budgets the smart policy loses to plain resampling 40% of the time; with 40 prompts, 13% — [arXiv 2611.28099](https://arxiv.org/pdf/2611.28099)
- Same paper, what it leaves open: it is not sequential. "Cascading needs a cheap per-sample verifier, which this domain lacks ... so we decide once, before generation." Its target is an automatic score with 68.7% pairwise accuracy, "not human judgement", and a human check is "pending" — [arXiv 2611.28099](https://arxiv.org/pdf/2611.28099)
- Same paper, on drafts: low-step drafts used to pick a seed did not pay. The drafted seed was the full-step winner 28–36% of the time vs 25% by chance — [arXiv 2611.28099](https://arxiv.org/pdf/2611.28099)
- AgentMV: allocates a whole music video's budget "under a global budget constraint" as a multiple-choice knapsack (choose one quality level per segment so total value is highest within budget), using segment importance, quality, cost and motif reuse. Average cost $2.19 vs $3.25 for AutoMV; it also beats uniform and heuristic allocation. The choice is made before generation, between two quality settings. — [arXiv 2605.10723](https://arxiv.org/pdf/2605.10723)
- A 2026 survey of video agents already states the idea in one line: "global allocation across segments [AgentMV] helps direct trials toward influential or difficult shots" — [arXiv 2610.40191](https://arxiv.org/pdf/2610.40191)

**Per-shot retry loops**
- ShotFix (Korea University, with one author at Runway; 10 Dec 2026): tree search over corrections (prompt, reference image, keyframe), stops when a clip passes all checks, cap 12 clips per shot. $13.11 per script vs $15.37 for best-of-12, with higher script alignment. The budget is per shot and is never moved between shots. — [arXiv 2612.16083](https://arxiv.org/pdf/2612.16083)
- ShotFix failure data (main run, 120 shots): 57 passed within the 3 initial clips; the other 63 used 9.5 clips on average; 33 of those finished, 28 ran out of budget, 2 ran out of ideas. In the ablation run, doubling the cap to 24 rescued 12 of 34 unfinished shots — [arXiv 2612.16083](https://arxiv.org/pdf/2612.16083)
- GIVER, "Cost-Aware Long Video Generation" (29 Nov 2026): verify-and-repair loop averaging 1.42 attempts per shot vs 3.00 for best-of-3 baselines (52.7% fewer). It says its paired comparison does not "determine how many attempts a shot needs" — [arXiv 2611.39307](https://arxiv.org/pdf/2611.39307)
- R3 Video Agent: revises shots within a bounded budget and replans the remaining story every three shots, which covers "cut or change the shot" — [arXiv 2612.21802](https://arxiv.org/pdf/2612.21802v1)

**The two papers named in the brief**
- Early Failure Detection: per-sample, with no cross-prompt allocation. Predicts the final score from early previews, then intervenes, on about 40% of samples by design. "Subtle failures such as fine-grained motion artifacts or compositional errors fall below the discriminative resolution" of its scorers. Failure threshold checked with 26 people and 30 samples — [arXiv 2603.14320](https://arxiv.org/html/2603.14320)
- Probe-Select: images only; five seeds per caption, pruned separately for each caption — [arXiv 2603.02829](https://arxiv.org/html/2603.02829)

**Best-of-N, search and seed prediction for video (crowded)**
- GEARS recycles weak candidates; compares itself with Video-T1, DLBS and EvoSearch — [arXiv 2608.29322](https://arxiv.org/pdf/2608.29322)
- PreviewDiff searches over intermediate previews with a critic, on images and video — [arXiv 2609.36199](https://arxiv.org/pdf/2609.36199)
- Two-step seed triage on Wan2.1: top-1 hit rate 0.065 vs 0.050 random, and the main gap's interval includes zero; notes "prompt difficulty dominates the absolute scale" — [arXiv 2612.34419](https://arxiv.org/html/2612.34419)

### Inferences
- From ShotFix's main run: 57×3 + 63×9.5 ≈ 770 clips in total. The 28 shots that hit the cap used 28×12 = 336, so about 44% of clips went to shots that never passed. This is the best evidence that hopeless shots matter. It is my arithmetic, not a claim in the paper, and it depends on their automatic judge.
- What remains open: a *sequential* policy across shots, judged by *human* acceptance, that compares retry vs rewrite vs switch vs cut per dollar. That is a gap between existing papers, not an empty field.

### Gaps
- AgentMV, R3, the survey, GEARS and PreviewDiff were read in targeted passages, not end to end.
- No paper found that uses the metric "cost per accepted second". Absence of search hits is weak evidence.

## Has budget allocation across unequal prompts been done for language or images? Is video an obvious port?

### Takeaway
Yes, thoroughly for language and partly for images. The video port has also been done in one-shot form.

### Cited Findings
- Learning How Hard to Think (ICLR 2025): predicts the benefit of extra samples per query and allocates a shared budget; up to 50% less compute on math and code, up to 10% on chat — [arXiv 2410.04707](https://arxiv.org/abs/2410.04707v1)
- Strategic Scaling of Test-Time Compute: a bandit (learn-while-spending) method across a set of queries that estimates difficulty on the fly and learns to "prioritize solvable instances, effectively reducing excessive computing on unsolvable queries". That is the "abandon hopeless shots" idea — [arXiv 2506.12721](https://arxiv.org/html/2506.12721v1)
- AdaBoN: explores each prompt briefly, then allocates the rest of the best-of-N budget across a batch of prompts — [arXiv 2505.12050](https://arxiv.org/pdf/2505.12050)
- CATImage: varies compute per image prompt to maximise average quality under a cost budget — [arXiv 2506.14753](https://arxiv.org/html/2506.14753v2)
- Bandit selection of generative models per prompt already exists — [arXiv 2410.13287](https://arxiv.org/pdf/2410.13287)

### Inferences
- A reviewer would call the original pitch "Strategic Scaling or AdaBoN applied to VidRouteBench". A port gains less in video: chat, the most subjective language task, saw only 10%.

### Gaps
- No image paper found that allocates the *number of seeds* across prompts.

## Do products already do this?

### Takeaway
Draft-then-final is shipping and captures most of the easy savings. No product was confirmed to manage a project-level retry budget.

### Cited Findings
- Seedance 2.5 Draft: a 480p preview gives an ID; the final reuses the draft's prompt, inputs, duration and audio setting; available in ComfyUI — [ComfyUI docs](https://docs.comfy.org/tutorials/partner-nodes/bytedance/seedance-2-5-draft.md)
- Price: draft $0.1065/s vs $0.5876/s at 1080p, with no discount on the final; break-even at about 1.22 takes. Figures come from a reseller's five-clip test and were not independently checked — [HackerNoon](https://hackernoon.com/ai-video-draft-mode-doesnt-make-renders-cheaper-it-makes-mistakes-cheaper)
- invideo publishes a stopping rule: switch models "after roughly 3 prompt variations and 2 seed variations" — [invideo](https://invideo.io/faq/when-should-you-switch-ai-video-models-if-a-shot-keeps/)
- invideo's agent flags problems but has the user approve each regeneration (vendor statement, seen in search results only) — [invideo](https://invideo.io/faq/can-ai-agents-automatically-detect-and-fix-errors-in/)
- Higgsfield and Luma agents are described as choosing models across a catalogue (Luma-authored comparison, seen in search results only) — [Luma](https://lumalabs.ai/news/runway-agent-vs-higgsfield-supercomputer)

### Inferences
- Arithmetic using the draft prices above and assuming the final always matches the draft: at a 25% accept rate, drafting cuts spend 57% (4.00 → 1.72 full-price clips). Rejected drafts are then only 32% of what is left, so a 10% better allocation saves about 3% of the bill.
- A cap plus a model switch is already folk practice.

### Gaps
- Not checked in first-party documentation: Runway, Google Flow, Kling, Luma, Higgsfield, LTX Studio. "No product does it" is therefore unproven.
- How often a Seedance final faithfully matches its draft was not found.

## Is there independent evidence on discard rates, retries and cost per usable second?

### Takeaway
Almost none. This is the most defensible opening: people quote numbers nobody has measured.

### Cited Findings
- A cost-per-finished-second reference uses 3 attempts per keeper as "an illustrative default" and says it found no citable, sample-sized published measurement as of 25 Aug 2026 — [Digital Applied](https://www.digitalapplied.com/blog/ai-video-cost-per-finished-second-reference)
- A named production team: Shy Kids' Patrick Cederberg estimated 300:1 for the Sora short "Air Head" (April 2024; an estimate, on an early model) — [TechCrunch](https://techcrunch.com/2024/04/27/creators-of-sora-powered-short-explain-ai-generated-videos-strengths-and-limitations)
- Vendor: 164 clips generated, 41 used, $950, three-minute episode — [invideo](https://invideo.io/faq/how-many-ai-video-generations-do-you-need-per-usable/)
- Academic pass rate, judged by a model rather than a person: in ShotFix, 57 of 120 shots had a passing clip among 3 tries — [arXiv 2612.16083](https://arxiv.org/pdf/2612.16083)

### Inferences
- Estimates run from about 3:1 to 300:1, which is too wide to size a market.

### Gaps
- No academic study of real creator retry logs, and no independent shot-by-shot log.
- Human-rated sets with several clips per prompt exist: LiFT-HRA (used below) and TC-Bench, which generated five videos per prompt per model and human-rated a sample of about 900 ([arXiv 2406.08656](https://arxiv.org/pdf/2406.08656)). Neither records real production accept/reject decisions.

## Can acceptance be judged automatically well enough?

### Takeaway
Good for choosing the better of two clips or checking simple script facts. Not shown to be reliable for a one-clip human "yes, use it".

### Cited Findings
- Favourable: Gemini 3.1 Pro matched the human majority on 92.0% of 600 pairs, but only 72% on procedural content — [arXiv 2609.24997](https://arxiv.org/pdf/2609.24997)
- Favourable: in GIVER's audit, 99.71% of accepted checks were confirmed by people and 89.58% of human-identified violations were caught; a separate reviewer found visible artifacts in 3 of 50 accepted videos — [arXiv 2611.39307](https://arxiv.org/pdf/2611.39307)
- Unfavourable: swapping the judge changes everything. On ShotFix's 120 shots, a Qwen evaluator passed 111 within the initial clips; with Gemini, 65 shots had no passing initial clip, so 55 passed — [arXiv 2612.16083](https://arxiv.org/pdf/2612.16083)
- Unfavourable: the best reward model averages 73.3% on controlled single-defect pairs vs 96.4% for people, and 60.8% vs 100% on reordered frames — [arXiv 2610.17234](https://arxiv.org/pdf/2610.17234)
- Unfavourable: VidRouteBench's human-calibrated score reaches 68.7% pairwise accuracy — [arXiv 2611.28099](https://arxiv.org/pdf/2611.28099)

### Inferences
- "Cost per accepted second" measured with an automatic judge mostly measures the judge. Human labels are needed, which limits a solo project's scale.

### Gaps
- No study found that reports agreement between automatic scores and a working editor's accept/reject decision.

## Would trivial rules do as well? When does allocation matter?

### Takeaway
"Go round the unfinished shots, one try each, stop at K tries" is hard to beat. Allocation matters only with (a) prior information on difficulty, (b) unequal shot cost or value, (c) a real alternative action, or (d) clips ordered in batches before anyone reviews them, and (d) still needs (a) or (b).

### Cited Findings
All results in this section are my own runs. Data: [LiFT-HRA](https://huggingface.co/datasets/CodeGoat24/LiFT-HRA) and [VidRouteBench](https://github.com/dayuwang401/VidRouteBench).

**The logic**
1. If the budget covers every shot, each shot is retried until accepted and success rates are fixed, then total cost is the sum of cost ÷ success rate. Order and allocation change nothing.
2. If the budget is short and shots look alike beforehand, each failure lowers the estimated chance of success, so the next try should go to the shot with the fewest failures. That is round-robin. An exact calculation over 12 small cases (4–6 shots, 6–14 tries) gave round-robin the same value as the optimal policy to four decimals in all 12. Finishing one shot before starting the next was worse in all 12 (e.g. 2.42 vs 1.27 accepted).
3. If every shot must be delivered and a fallback exists, the best policy without extra information is a fixed cap K. One tuned number is enough.

**Test 1: human labels (LiFT-HRA; 1,828 prompts × 3 seeds, 5,484 clips).** "Accepted" = no Bad rating on fidelity, semantics or motion; 29.2% accepted, close to the vendor "25%".
- Shots do differ: 51% of prompts had 0 of 3 accepted, 12% had 3 of 3. Chance of success was 58% after a success, 17% after one failure, 12% after two. Within-prompt correlation 0.41.
- Difficulty is partly predictable: prompt text alone gives AUC 0.71 (0.5 = coin flip); how badly the first try failed gives 0.63.
- Replay on the real labels, 20 shots, maximum 3 tries each, average number accepted:

| Total tries | Finish one shot first | Round-robin | Round-robin + text + grade | Gain over round-robin |
|---|---|---|---|---|
| 20 | 4.32 | 5.87 | 6.55 | +12% |
| 30 | 6.46 | 7.55 | 8.22 | +9% |
| 40 | 8.53 | 9.02 | 9.35 | +4% |

- Stricter bar (all three Good, 3.6% accepted): at 20 tries 0.70 → 1.07 (+53%), but that is about one accepted shot in 20. Easy bar (semantic Good, 84%): no gain at all.

**Test 2: SIMULATION from the fitted distribution (20 shots, same bar).** Knowing every shot's true success rate beats round-robin by 32% at 40 tries, 16% at 80 and 9% at 160. Realistic side information gives 10%, 2.5% and 0.5%.

**Test 3: SIMULATION, every shot must be delivered, fallback costs F tries.** Side information beats the best fixed cap by 9.7% (F=3), 10.7% (F=5), 5.6% (F=10), 2.6% (F=20). Perfect knowledge: 15–22%. invideo's "about 5 tries" is within 2% of the best cap at F=10 and F=20, but 19% worse at F=5.

**Test 4: VidRouteBench automatic scores (87 prompts, 7 arms, 5 seeds; "accepted" = above the median score of the most expensive model).**
- Repeating the same model stops working quickly. After Wan2.2-5B (20 steps) failed once, the same model passed 3% of the time and Wan2.1-1.3B (50 steps) 26%. Cost per accept was $0.77 vs $0.29.
- After Wan2.1-1.3B (25 steps) failed once, retrying it was cheaper per accept ($0.20) than switching up ($0.32 to $0.92). After two failures the two were close ($0.49 vs $0.57).
- To reach 50% of prompts, one model with retries matched the best fixed ladder ($0.129 each). To reach 70%, no single model with up to 5 tries succeeded; a three-model ladder did, at $0.587.

### Inferences
- Switching or rewriting is where value may exist, not spreading tries across shots. A simple fixed ladder may already capture it.
- The common mistake that costs most (finishing one shot before starting the next on a tight budget) needs advice, not research.

### Gaps
- LiFT limits: old-generation clips (the generating model is not stated in the passages I read), prompts rather than project shots, and labels partly cleaned using a trained model, which could inflate consistency. The replay is capped at 3 tries, and the policy's grade table used the same data (small optimistic bias).
- Test 4 uses an automatic score whose cross-prompt scale may reflect the scorer, not real difficulty, so its 0.6–0.85 within-prompt correlations may be too high. Ladders were chosen and scored on the same 87 prompts.
- No test covers rewriting a prompt between tries, which is what people really do.
- VidRouteBench's published table was not reproduced: the run of its repository script was blocked by the permission system, and I did not retry it. Its figures are quoted from the paper.

## Who would pay, and does it survive falling prices?

### Takeaway
Weak demand case. Savings are small, prices are falling faster, and the natural buyers can build the simple rule in a day.

### Cited Findings
- The cheapest official 720p-with-sound price fell 70% in about 13 months ($0.10 in Oct 2025 to $0.03 in Nov 2026); 1080p fell 47%. The top end has not collapsed: Seedance 2.5 is $0.569/s at 1080p, and the 720p range is 13× — [Revid price index](https://www.revid.ai/case-studies/ai-video-price-index) (vendor-published, based on archived price pages)
- Users complain about paying for unusable clips — [Adobe community thread](https://community.adobe.com/bug-reports-403/the-ai-generator-is-getting-many-of-my-requests-blatantly-wrong-yet-i-m-still-charged-credits-for-the-mistakes-sometimes-there-is-no-change-made-at-all-after-editing-prompts-and-i-m-still-getting-charged-credits-1640639) (title only)
- In ShotFix, generation is 89.3% of the $13.36 per script — [arXiv 2612.16083](https://arxiv.org/pdf/2612.16083)

### Inferences
- A 10% saving on a $950 episode is $95, less than the human review time. Only high-volume automated pipelines (ads, agent platforms) would care, and they have private logs a solo researcher lacks.
- Falling prices shift the scarce resource to human review minutes. "Accepted shots per reviewer-hour" would age better than cost per accepted second.

### Gaps
- No buyer statement asking for project-level budget allocation was found.

## What is the best surviving version, and what would kill it in week 1?

### Takeaway
"When should you stop retrying a shot? A human-labelled study of retry, rewrite, switch or cut." It is a measurement paper with a simple rule, not a new allocation algorithm.

### Cited Findings
- The specific holes it would fill are stated by the prior authors: VidRouteBench decides once and lacks human validation ([arXiv 2611.28099](https://arxiv.org/pdf/2611.28099)); GIVER does not establish how many attempts a shot needs ([arXiv 2611.39307](https://arxiv.org/pdf/2611.39307)); no sample-sized keeper rate is published ([Digital Applied](https://www.digitalapplied.com/blog/ai-video-cost-per-finished-second-reference)).

### Inferences
**Week-1 kill test**
- 40 shots from 3–4 real shot lists. For each: 6 plain retries on model A, 3 after a prompt rewrite, 3 on model B = 480 five-second clips = 2,400 s. At $0.05/s that is about $120.
- Two people independently mark accept/reject without seeing which arm made the clip.
- Compare against round-robin with a tuned cap AND a fixed retry → rewrite → switch ladder, tuned on half the shots and scored on the other half.
- **Kill if any of these hold:** (1) the two people agree poorly (kappa, agreement beyond chance, below 0.5); (2) after two failures, rewriting or switching does not at least double the success rate per dollar of retrying; (3) the learned policy saves less than 15% vs the best fixed ladder.
- My expectation, from the tests above, is that (3) fails. The project is worth doing only if the measurement alone (accept rates by attempt number, plus open labels) is an acceptable outcome.

### Gaps
- 40 shots gives wide error bars; it can kill the idea but not prove a 10% effect.

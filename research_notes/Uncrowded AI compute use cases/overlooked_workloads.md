# Overlooked AI Workloads: Heavy Use, Little Efficiency Research

Scope note: searches were run late December 2026. Where a figure comes from a vendor
blog or marketing FAQ it is labelled as such — several areas (AI video yield rates,
voice-agent call volumes, contact-centre QA) have **no independent measured data at all**,
which is itself a finding.

## Which workloads are growing fast in 2026, with numbers from primary sources?

### Takeaway
Three workloads have real volume and almost no efficiency literature: (a) retry-heavy
generative video production, where most compute is spent on clips that get thrown away;
(b) bulk re-computation of stored LLM/embedding outputs when a model, prompt or policy
version changes; (c) autonomous payer/provider phone calls, where most wall-clock time is
hold music. Growth evidence is strongest for (b) and (c) and weakest — in terms of
*primary* sources — for (a).

### Cited Findings

**Generative video volume**
- Grok Imagine reportedly generated 1.245 billion videos in January 2026, attributed to xAI — [vfuturemedia](https://vfuturemedia.com/ai/grok-imagine-1-0-generated-more-videos-than-sora-veo-and-others/) (aggregator, not an xAI primary page)
- "Since May, over 70 million videos have been generated using Veo 3", attributed to Sundar Pichai, Alphabet Q2 2025 earnings — [morphed.app roundup](https://morphed.app/stats/google-veo-statistics) (secondary citation of the earnings call; I could not reach an official Google page with a 2026 update)
- OpenAI's dedicated Sora consumer app was shut down roughly six months after launch (sources disagree: March vs April 2026) — [TechCrunch](https://www.techcrunch.com/2026/01/29/openais-sora-app-is-struggling-after-its-stellar-launch/); shutdown date conflict noted across aggregators
- EU AI Act transparency rules for generative video outputs reported to apply from 2 August 2026 — secondary source only; not verified against the regulation text

**Retry/waste rates in video production (all vendor-authored)**
- One documented 3-minute AI animated episode took 164 video generations, of which 41 made the final cut (~25% selection rate, ~3 generations per usable shot), ~$950 in credits ≈ $315 per finished minute — [invideo FAQ](https://invideo.io/faq/how-many-ai-video-generations-do-you-need-per-usable/)
- Realistic discard rate quoted as 70–80% of generated clips — [invideo FAQ](https://invideo.io/faq/what-is-a-realistic-clip-discard-rate-when-making-an-ai/)
- True cost per usable clip estimated at 3–4× the per-generation sticker price — [invideo FAQ](https://invideo.io/faq/what-is-the-true-cost-per-usable-ai-video-clip-when-you/)
- A pilot worked example reports 8 usable of 50 generated (16%, ~6.25 attempts per usable clip) — [DEV Community](https://dev.to/johrdan_blaack_0b818db70a/how-to-measure-whether-ai-video-is-production-ready-cost-per-usable-clip-427m)
- Same 10 seconds of AI video can cost $0.75 or $4 depending on model — [HackerNoon](https://hackernoon.com/the-same-10-seconds-of-ai-video-can-cost-$075-or-$4-track-which-model-is-burning-your-budget)

**Version-change recomputation**
- TwelveLabs: "Marengo 3.5 embeddings are not compatible with Marengo 3.0 embeddings. To move to Marengo 3.5, regenerate your embeddings with Marengo 3.5." — [TwelveLabs migration guide](https://docs.twelvelabs.io/docs/get-started/migration-guides/marengo-3-0-to-3-5)
- TwelveLabs also committed to *automatically* reindexing customer videos on the 2.7→3.0 deprecation, and its pricing page states re-indexing for new model releases is included in the monthly fee — [migration guide](https://docs.twelvelabs.io/docs/get-started/migration-guide), [pricing](https://twelvelabs.io/pricing). i.e. the vendor absorbs a full-library re-embed cost, which makes it their compute problem, not only the customer's.
- Third-party guide lists Marengo 3.0 at $2.50/hour of footage list price and warns "every model change is a re-index of the whole library" — [Mixpeek](https://mixpeek.com/guides/video-embedding-models.md) (possibly dated)
- Payer medical policies change monthly at code level; e.g. one plan added prior authorization for 29 additional CPT codes for Medicare Advantage from 1 September 2026, and flipped other CPTs from "requires prior authorization" to "not covered" — [BCBSRI medical policy updates](https://www.bcbsri.com/providers/update/medical-policy-updates-27)
- Insurers had to publish their first year of prior-authorization metrics (CY2025) by 31 March 2026; API/electronic prior-auth capability deadline is 1 January 2027 — [KFF](https://www.kff.org/medicare/issue-brief/prior-authorization-metrics-provide-new-insights-into-insurer-practices-but-gaps-remain/)

**Autonomous phone calls**
- SuperDial reports passing 10 million AI calls to insurers (Nov 2026), from >1 million at its June 2025 Series A — a ~10× rise in ~17 months — [The Next Web (contributed article)](https://thenextweb.com/news/superdial-10-million-ai-calls-insurers-agent-to-agent-rcm), [Fierce Healthcare on the Series A](https://www.fiercehealthcare.com/ai-and-machine-learning/voice-ai-company-superdial-picks-15m-series-automate-insurance-calls)
- Same source: ~4 minutes per call attempt where the payer uses voice automation, vs 17+ minutes when reaching a human representative; the 4 minutes includes hold time — company's own figures, no independent verification
- A vendor case study puts payer authorization-status hold time at 20–40 minutes per call while the actual status read-back takes under two minutes — [ASP RCM case study](https://asprcmsolutions.com/case-studies/voice-prior-auth-status-automation/) (vendor estimate)
- AMA 2025 survey, as cited by a vendor: physicians average 40 prior authorizations a week, consuming 13 hours of physician and staff time — [Retell](https://www.retellai.com/blog/prior-authorization-automation) (secondary citation of AMA)
- Commentary argues AI has called payers since 2019, so the novelty is hold-time removal rather than the capability, and that the widely-quoted $31B figure is a 2009 estimate — [ibl.ai](https://ibl.ai/blog/healthcare-voice-ai-agents-prior-authorization-on-premise.md) (single commentary, unverified)

**Contact-centre QA (adjacent, weaker evidence)**
- Manual QA samples 1–3% or 2–5% of calls depending on vendor; automated tools score every transcript against the same multi-question scorecard — [CloudTalk](https://www.cloudtalk.io/call-scoring/), [Aircall](https://aircall.io/blog/ai-quality-assurance-call-center/). No source gave per-question or per-token cost.

### Inferences
- The AI-video retry economics figures are all vendor-authored and mutually inconsistent (25–40% usable vs 70–80% discard vs 16%). The *consistency of the direction* across independent vendors is weak evidence that 2–6 generations per accepted clip is the real regime, but nobody has published a measured study. That absence is an opportunity (nobody has the number) and a risk (no benchmark to compare against).
- Vendor-absorbed re-indexing (TwelveLabs) means at least one video-understanding company is periodically paying for a full re-embed of every customer's library. That is a recurring, large, hidden compute bill with a direct buyer.
- The SuperDial 4-vs-17-minute split implies the AI's advantage is partly *tolerating* hold, i.e. the system is paying for a live speech stack during many minutes of hold music per call. At 10M calls that is a large amount of inference spent listening to nothing.

### Gaps
- No official Google/OpenAI 2026 primary page with current Veo/Sora generation totals; all totals are aggregator-cited.
- No independent (non-vendor) measurement of AI video accept rates, cost per accepted clip, or of payer hold-time distributions.
- No figure for total AI voice-agent calls to payers across the industry, nor for per-year count of payer coverage-policy changes.
- No disclosed platform data on moderation compute for AI-generated video; the only quantified material is a vendor explainer recommending tiered pipelines with <1% human review — [Forasoft](https://www.forasoft.com/learn/ai-for-video-engineering/articles-ai/ugc-moderation-100k-day-scale)

## What makes each one structurally different, so that generic optimizations miss?

### Takeaway
Each of the three has a shape that generic serving optimizations cannot see: video
production spends most compute on *outputs that will be discarded* (a portfolio/allocation
problem across a shot list, not a per-request latency problem); version-change recompute is
a *cache-invalidation* problem where the key is a model/prompt/policy version rather than
the input; payer calls spend most of their duration in a *semantically empty* channel.

### Cited Findings
- SemMV authors state the limitation of existing work plainly: existing optimizations "reduce the cost of an individual semantic query and reuse model decisions only for identical computations"; semantic caches are "unaware of predicate relations, query plans, and table versions", and "similarity caches have been reported to miss the quality targets on most rephrased queries" — [SemMV, arXiv 2612.05260](https://arxiv.org/pdf/2612.05260)
- SemMV's own framing of the cost model: "a refresh costs one model call for every changed row. A refresh pays off only if the result is reused before the table changes again" — [SemMV](https://arxiv.org/pdf/2612.05260)
- In video diffusion, failure signals appear early in denoising and can be read from decoded intermediate latents; latent→preview conversion plus inspection takes 39.2 ms against 4.3 s per denoising step for CogVideoX-5B — [Early Failure Detection and Intervention in Video Diffusion Models, arXiv 2603.14320](https://arxiv.org/abs/2603.14320), [NeurIPS 2026 poster](https://neurips.cc/virtual/2026/poster/151719)
- Clinical text is structurally redundant in a way generic context handling ignores: 54% of progress-note text duplicated from prior notes in the same admission; duplication estimates 33%–54.2%; in ophthalmology notes under a quarter of words changed between visits — [TRACE, arXiv 2604.16364](https://arxiv.org/pdf/2604.16364)
- Earlier clinical dedup methods "are limited to copied segments and may miss imported text from note templates; moreover, these studies do not evaluate downstream performance on LLM-based tasks" — [TRACE](https://arxiv.org/pdf/2604.16364)
- Polling/heartbeat agents have a distinctive cost curve: naive polling grows from 273 tokens at 10 minutes to 152,025 tokens at 24 hours; stateless polling reaches 11,881 at 24 hours — [The Agent Board, arXiv 2611.04100](https://arxiv.org/pdf/2611.04100)
- A heartbeat mechanism wasted ~10% of LLM calls in measured CORAL runs, vs none for steering messages — [AgentDiscover, arXiv 2610.05334](https://arxiv.org/pdf/2610.05334)
- Zero-cost monitoring (no API calls during a training wait) reported at 10–20× cost reduction vs conventional LLM polling — [Deep Researcher Agent, arXiv 2604.05854](https://arxiv.org/pdf/2604.05854)
- Speech generation is claimed to be ~90% of compute cost in voice agent calls, with the GibberLink data-over-sound switch claimed at 80% faster / 90% less compute — [Analytics India Magazine](https://analyticsindiamag.com/ai-features/gibberlink-lets-chatty-ai-agents-to-talk-to-each-other-80-faster); Wikipedia repeats "80% more efficient" — [Wikipedia](https://en.wikipedia.org/wiki/Gibberlink). **These are demo/press claims with no measurement behind them.**

### Inferences
- The video case inverts the usual objective. Standard serving work minimises cost *per completed generation*; production minimises cost *per accepted clip*, where acceptance is a human aesthetic judgement and attempts are i.i.d. draws from a per-prompt success distribution. Optimal play is then allocation across prompts (how many seeds for a hard shot vs an easy one, when to stop), which no listed crowded technique addresses, and which the early-failure paper also does not address — it improves one trajectory, it does not budget across many.
- The version-change case breaks every cache whose key is the input. Prefix caching, semantic caching and KV reuse all assume the function is fixed and the input varies; here the input is fixed (a million archived claims/notes/clips) and the *function* changed. SemMV confirms the field reuses decisions "only for identical computations".
- The hold-time case means the expensive part of the stack (streaming ASR + full-duplex LLM + TTS) runs during minutes where the information content is approximately zero. Generic optimizations keep the model fast; they do not question whether it should be running.

### Gaps
- SemMV's PDF body confirmed it handles insert/update/delete plus predicate subset/superset/exclusion relations, and that future work is "other semantic operators, such as semantic joins and semantic maps". I found **no statement that it handles a change of model or of prompt wording for the same predicate** — but I also cannot cite an explicit "we do not support this" sentence, so treat the gap as inferred from its problem statement rather than declared.
- No measured breakdown of where compute goes within a production voice-agent call (hold vs IVR vs conversation). The 90%-is-TTS claim is press material.

## How many papers and startups address efficiency for that exact workload?

### Takeaway
Searched hard against each candidate. Video retry *allocation* and black-box
version-change recompute both survive: adjacent work exists and is good, but it solves a
neighbouring problem. Several other candidates I tested were **not** empty and should be
dropped — clinical note bloat, agent polling, and LLM-judge budgeting all already have
strong 2026 papers.

### Cited Findings

**Video retry / early failure — adjacent work exists, allocation layer does not**
- Early Failure Detection and Intervention in Video Diffusion Models (KAIST/POSTECH, NeurIPS 2026): decodes intermediate latents each denoising step, flags likely-failing trajectories with off-the-shelf vision-language evaluators, intervenes only on those; reports VBench comparable to post-hoc regeneration at up to 2.64× lower time overhead; code released — [arXiv 2603.14320](https://arxiv.org/abs/2603.14320)
- Probe-Select: lightweight probes on denoiser features at 20% of sampling steps predict final quality so unpromising seeds can be pruned; median Spearman ≥0.7 across eight evaluators — but **text-to-image, not video** — [arXiv 2603.02829](https://arxiv.org/html/2603.02829)
- ForcingBooster: per-patch early termination in autoregressive video generation — a within-generation speedup, not a retry policy — [arXiv 2610.12625](https://arxiv.org/pdf/2610.12625)
- Region/frame-locality editing work exists and is fairly active: EditCtrl (Meta Reality Labs/CMU) scales computation with the edit region rather than the full video — [arXiv 2602.15031](https://arxiv.org/html/2602.15031v2); PipeFlow skips low-motion frames via SSIM/optical flow then interpolates — [arXiv 2512.24026](https://arxiv.org/pdf/2512.24026); SpotEdit and RegionE do the image case — [2512.22323](https://arxiv.org/html/2512.22323v1), [2510.25590](https://arxiv.org/pdf/2510.25590v1). **Conclusion: localized-edit recompute is NOT empty.**

**Version-change recompute — partially addressed, black-box case open**
- SemMV: materializes semantic-filter decisions as views, reuses across related predicates, refreshes under eager/lazy/history-based policies; 57% reduction in total LLM calls, 40% lower average query latency vs re-executing every query, recall/precision within 1% of re-execution; ten workload traces over three domains; code at github — [arXiv 2612.05260](https://arxiv.org/pdf/2612.05260)
- "No Universal Signal Predicts Sample-Level LLM Regression under [version update]": five same-family update pairs (Qwen2.5→3, Llama-3→3.1, Mistral v0.2→v0.3, Qwen2→2.5, Gemma 1.1→2), six benchmarks. Finding: no signal wins across tasks; new-model confidence is strongest on MCQ (AUROC ~0.65–0.85) but weak on code (0.42 on HumanEval for Gemma 1.1→2, where likelihood drift gained +0.21–0.23). Under a 10% fallback budget, results were mixed — only one of three pairs gave a clear net gain (+1.8pp). Signals were selected retrospectively; **requires white-box logits**; open-weight models only — [alphaXiv summary of arXiv 2608.13607](https://www.alphaxiv.org/abs/2608.13607.md)
- "Which Archived Results Survive a Rule Change? A Case Study in Revalidating Decisions": tracks explicit policy dependencies so only affected decisions re-run; reports 45 stages across all conditions vs 96 for full rebuild — [arXiv 2611.26666](https://arxiv.org/pdf/2611.26666)
- Drift-Adapter: learnable map from new query embeddings into the legacy space so the old index keeps working; recovers 95–99% of full re-embedding recall at >100× less recompute; tested on MTEB text and a 1M-item CLIP image upgrade — **no video** — [arXiv 2509.23471](https://arxiv.org/abs/2509.23471), EMNLP 2025
- MKP-Adapter: multi-modal backward-compatible adapter, trains only the adapter — does not explicitly cover video — [arXiv 2609.16875](https://arxiv.org/pdf/2609.16875)
- Verint: reproducible framework for migrating a production RAG system off a deprecated model, noting model and prompt are coupled and must be evaluated together — [arXiv 2604.27082](https://arxiv.org/html/2604.27082v1)
- Multi-LLM code generation paper recommends re-running a new model version only on problems the old version failed, with annual full re-profiling — [arXiv 2510.01379](https://arxiv.org/pdf/2510.01379)
- Content Recycling in Deep Research Agent Inference — reuse of generated content across servings — [arXiv 2612.09298](https://arxiv.org/pdf/2612.09298)

**Candidates I tested and found already crowded — recommend dropping**
- *Clinical note bloat*: TRACE removes templated and copy-pasted text before the LLM; 47.3% of chart text removed across four cohorts / 5.3 million notes with preserved performance on extraction and outcome prediction — [arXiv 2604.16364](https://arxiv.org/pdf/2604.16364). Also: temporal note redundancy removal for multimodal RL in medicine — [arXiv 2608.14157](https://arxiv.org/pdf/2608.14157). Long-context vs RAG for EHR already studied — [arXiv 2508.14817](https://arxiv.org/html/2508.14817v1).
- *Always-on / polling agents*: The Agent Board quantifies polling cost curves and reports ~165× and ~13× savings vs naive and stateless polling — [arXiv 2611.04100](https://arxiv.org/pdf/2611.04100); AgentDiscover measures heartbeat waste — [arXiv 2610.05334](https://arxiv.org/pdf/2610.05334); Deep Researcher Agent reports 10–20× — [arXiv 2604.05854](https://arxiv.org/pdf/2604.05854); plus "How Do AI Agents Waste Your Money?" — [arXiv 2611.07238](https://arxiv.org/pdf/2611.07238).
- *Cost of judging AI*: SEAL cuts pairwise judging to ~11.89 calls per task vs 28.00 for full pairwise, 1.00 Spearman agreement in one setting — [arXiv 2605.30104](https://arxiv.org/pdf/2605.30104); LLM-as-Judge on a Budget frames budget allocation across pairs as a multi-armed bandit, AISTATS 2026 — [arXiv 2602.15481](https://arxiv.org/html/2602.15481v1); PP-Rank does adaptive sampling for ranking inference — [arXiv 2611.13186](https://arxiv.org/pdf/2611.13186).

**Genuinely thin**
- GibberLink (agent-to-agent voice): MIT-licensed hackathon project built on ggwave data-over-sound, by Boris Starkov and Anton Pidkuiko at an ElevenLabs hackathon; press coverage only, **no peer-reviewed paper found** — [TechCrunch](https://techcrunch.com/2025/03/05/gibberlink-lets-ai-agents-call-each-other-in-robo-language), [Wikipedia](https://en.wikipedia.org/wiki/Gibberlink), [ElevenLabs blog](https://elevenlabs.io/blog/what-happens-when-two-ai-voice-assistants-have-a-conversation)
- Contact-centre QA scoring cost: no academic or measured source found on running N scorecard questions per transcript; all material is vendor pricing. Vendor-cited stats (70–90% scorecard processing time reduction, 8–12× compliance detection) carry no linked study.
- Moderation compute for AI-generated video: no platform-disclosed figures found.

### Inferences
- The strongest remaining white space in video is **not** "detect a failing generation" (done, NeurIPS 2026) nor "recompute only the edited region" (done, several papers) but **budget allocation across a shot list under a human accept bar** — how many seeds to spend on each of M shots given a fixed budget, using an early-exit predictor as the per-attempt signal. The early-failure paper optimises one trajectory; Probe-Select prunes seeds for one prompt on images. Nothing found treats the shot list as a portfolio.
- For version change, the open piece is the **black-box, bulk-archive** case: SemMV fixes the model and varies the data; the negative-flips paper varies the model but needs logits, uses 7–9B open weights, and picks signals retrospectively. Enterprises facing a deprecation have an API-only model and millions of stored rows. Nobody has shown you can rank archived rows by flip risk using only text features and cheap proxy outputs.
- Video embedding re-indexing is the version-change case with the worst cost ratio: Drift-Adapter's result (95–99% recall recovery, >100× recompute saving) is demonstrated on text and still-image CLIP. Video clips cost far more per item to re-embed, and TwelveLabs documents an incompatible version boundary plus a vendor-absorbed re-index bill. No source tests adapters on video embeddings.

### Gaps
- I could not find a single paper on "cost per accepted clip" or retry-budget allocation in generative video. Absence of search results is weak evidence of absence; a targeted arXiv listing crawl would firm this up.
- Unknown whether commercial video tools already do internal seed-pruning (unpublished). Several products advertise "waste reduction" but publish no method.

## Which would an enterprise pay for?

### Takeaway
Ranked by willingness to pay: version-change recompute (hard dollar line item, named buyers,
deadline-driven), video retry allocation (direct cost-per-deliverable, large and noisy market),
voice hold-time (biggest unit savings but hardest for a solo researcher to test).

### Cited Findings
- A video-understanding vendor contractually absorbs full-library re-indexing on model releases — "re-indexing for new model releases is included in your monthly fee" — [TwelveLabs pricing](https://twelvelabs.io/pricing). This is an enterprise paying for recompute today.
- Payer-side policy churn creates recurring re-adjudication: 29 additional CPT codes added to prior auth for Medicare Advantage from 1 Sep 2026 at a single plan — [BCBSRI](https://www.bcbsri.com/providers/update/medical-policy-updates-27); UnitedHealthcare targeting a 30% cut in prior auth for applicable services by year end, Cigna reporting ~15% medical prior-auth volume reduction (self-reported) — [Becker's Payer](https://www.beckerspayer.com/payer/5-prior-authorization-updates-for-2026/)
- Healthcare administrative simplification savings estimated at up to $265B annually — McKinsey 2021 estimate, cited in a vendor-contributed article — [The Next Web](https://thenextweb.com/news/superdial-10-million-ai-calls-insurers-agent-to-agent-rcm). Dated and not specific to compute.
- Video cost per accepted clip worked example including review labour: ($6 + $5) ÷ 1 = $11 per accepted clip — [Magic Hour](https://magichour.ai/blog/cost-per-accepted-ai-video)
- Deloitte 2026 TMT prediction on gen-AI video disruption exists as a primary analyst source but the snippet surfaced no compute figures — [Deloitte](https://www.deloitte.com/us/en/insights/industry/technology/technology-media-and-telecom-predictions/2026/gen-ai-video-disruption.html)

### Inferences
- Version-change recompute has the cleanest enterprise story: the trigger is a dated deprecation notice, the cost is a one-off six- or seven-figure batch job, the buyer is identifiable (anyone with a materialized LLM-derived column or a vector index), and the ask — "only recompute the 8% of rows that would change" — is legible to a finance team. The 1 Jan 2027 payer API deadline and the Marengo 3.0→3.5 incompatibility are two live instances.
- Video retry allocation sells to studios and ad-production teams on a metric they already track (cost per accepted clip), but buyers are fragmented and the model APIs they use do not expose intermediate latents — which constrains the method to open-weight self-hosted pipelines unless the signal can be built from cheap full generations at low resolution.
- The voice hold-time saving is probably the largest per unit (minutes of a full speech stack per call, ~10M calls at one vendor), but a solo researcher cannot easily get payer-call audio, and the defensible version requires either phone infrastructure or a convincing simulator. Rank third on feasibility, not on value.

### Gaps
- No pricing data on what any enterprise currently pays for a model-migration recompute, so the dollar size of candidate #2 is inferred from re-index rates ($2.50/hour of footage, possibly dated) rather than measured.
- No measured acceptance-rate data from a real production video team; all accept-rate figures are vendor-authored.

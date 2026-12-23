# Uncrowded AI compute use cases

Research date: 23 December 2026. Evidence and links for each idea are in `research_notes/Uncrowded AI compute use cases/`.

## Verdict

None of the "make AI cheaper to run" ideas survived. One study is worth a cheap test: **what a usable second of AI video really costs, judged by people.** It is a pick to test, not a proven winner, and it has not been through the same dedicated attack as the others.

## What was ruled out

| Idea | Result | Main reason |
|---|---|---|
| Auto-tuning AI servers, thinking less, picking video frames | Crowded | Many 2026 papers, for example [InferenceBench](https://arxiv.org/abs/2607.20468) and [Assay](https://arxiv.org/abs/2612.31832) |
| AI cost cuts that quietly break rare cases | Killed | [DoorDash](https://arxiv.org/abs/2610.31972) documented the failure; [DISCERN](https://arxiv.org/abs/2609.17560) certifies model swaps |
| Watch people work, then automate it | Killed | Sold by [Caddi](https://www.trycaddi.com/blog/hybrid-agents); recording features from [OpenAI](https://learn.chatgpt.com/docs/extend/record-and-replay) and [Claude](https://claude.com/changelog/record-a-skill) |
| Automated rules going stale | Badly hurt | [Close paper in November](https://arxiv.org/abs/2611.22525); simple baselines did well when correct answers arrive quickly |
| When to stop AI bug hunting | Killed as pitched | [Cantina](https://cantina.xyz/blog/ai-vs-human-security-audit-benchmark) says it already does this; a tuned fixed run count beat the statistics in 9 of 11 settings |
| Agents that wake up for nothing | Badly hurt | A code filter cut runs by 72% in a simulation; products exist |
| Splitting an AI video budget across shots | Killed as pitched | [VidRouteBench](https://arxiv.org/abs/2611.28099), [AgentMV](https://arxiv.org/abs/2605.10723); smarter splitting added about 3% once cheap drafts are used |
| Ranking which AI outputs people should check | Not attacked | Startups raising money nearby, for example [Pretxt](https://itbrief.news/story/pretxt-raises-usd-5-million-to-supervise-ai-agents) |

## The pattern

Ideas that save on AI runs kept failing the same way: runs are cheap, and a simple rule gets most of the savings. What stays scarce is trusted human judgement of the output.

## The pick: the real price of usable AI video

**Question:** for one real job, such as short product ads, what does each video model cost per second that a professional would actually use?

**Evidence that it is open**
- A [cost reference](https://www.digitalapplied.com/blog/ai-video-cost-per-finished-second-reference) said in August 2026 that it found no published measurement with a sample size. A fresh search on 23 December found none either.
- Published guesses run from about 3 to 300 tries per usable clip.
- [VidRouteBench](https://arxiv.org/abs/2611.28099) uses automatic scores and says its human check is still pending.
- Automatic judges are shaky. In [ShotFix](https://arxiv.org/abs/2612.16083), changing the AI judge moved passing shots from 55 to 111 out of 120.

**Why it could matter:** if the cheapest model per second is not the cheapest per usable second, buyers are choosing wrongly. The accept/reject labels would also be a dataset for testing AI judges.

**First test (estimate)**
- 3 models x 20 product shots x 4 tries = 240 clips of 5 seconds, or 1,200 seconds.
- About $60 to $360 at $0.05 to $0.30 per second, plus reviewers' time.
- Two people who make or buy ads mark each clip "would use" or "would not use" without knowing the model.

**Stop if**
- the two reviewers mostly disagree (kappa, agreement beyond chance, below 0.5), or
- ranking models by usable cost gives the same order and similar gaps as list price.

**Weak points**
- This is a measurement study, not a new method. The concept of cost per usable clip is already common in marketing material.
- No buyer was interviewed, so demand is unproven.
- Results age quickly as models and prices change.
- 20 shots can show a large gap, not a small one.
- Someone with more money could copy it. The defence is the human labels and repeating it.

## Side project

**"Press stop and keep paying":** test which AI services charge for the full answer after it is cancelled. About $65 to $130. [OpenRouter](https://openrouter.ai/docs/api-reference/streaming) lists roughly 20 providers where cancelling does not stop billing. Good publicity, small money.

## Limits

- "Open" means not found in these searches, not proven empty.
- Most papers are preprints, and many were read only in part.
- Several figures come from vendors or from small simulations; the notes mark which.

# Buyer pain: AI cost and compute problems without a good solution (H2 2026)

Researched 23 December 2026. How to read the evidence labels:
- **[read]** = I read the page text myself. **[read via tool]** = a fetch tool summarised the page for me; numbers should be re-checked before publishing. **[search summary]** = only seen in search results, not opened.
- **[vendor]** = the source sells something related. Weak evidence.
- Reddit was not read directly. Earnings calls were not read. GitHub pages could only be read through the summarising fetch tool.

**Bottom line: one candidate is truly good (paying for answers after you hang up), one is decent (forecasting the bill before a forced model change), and the third (always-on agents that wake up for nothing) is painful but already partly solved. The biggest measured pain (prompt caches expiring during pauses) was filled by free tools and one paper during 2026, so it is dropped.**

## What do engineers and finance teams complain about?

### Takeaway
The loudest complaint is general: the bill arrives, is far above plan, and nobody can explain it. Under that sit about ten specific complaints. Most of the big ones attracted tools or papers within months.

### Cited Findings
General budget pain
- Accenture's Chief AI and Data Officer: "My token cost from cloud code is shooting through the roof—this is a CFO conversation that I'm having constantly"; clients' finance chiefs "are walking in the dark" about who uses tokens. — [Fortune, 29 Jul 2026](https://fortune.com/2026/07/29/cfo-hitting-cost-wall-ai-tokens-accenture/) [read; Accenture sells consulting here]
- Companies interviewed reported about 10x token spend growth in six months; a ~15-person startup went from ~$200 to ~$3,000 per developer per month; one engineer hit "like $10K in a week" from a caching mistake; one IT engineer said the increase "has not been forecasted". — [Pragmatic Engineer](https://blog.pragmaticengineer.com/the-pulse-token-spend-breaks-budgets-what-next/) [read via tool; anonymous interviews]
- Apple reportedly capped engineers at $200 a day. Commenters disagreed on whether that is a lot; one said the only value measure they see is PR counts. — [HN thread, Nov 2026](https://news.ycombinator.com/item?id=50421426) [comments read; the cap itself is second-hand press]
- FinOps Foundation 2026 survey: 98% of respondents manage AI spend; understanding scope, proving value and allocating fairly are the top AI challenges. — [Linux Foundation](https://www.linuxfoundation.org/press/state-of-finops-survey-ai-value-and-skills-top-priorities-as-finops-matures-across-technology-value-98-manage-ai-90-saas-64-licensing-48-data-center-1) [search summary; survey of FinOps practitioners]

Specific complaint A: you hang up, the meter keeps running
- LiteLLM (a widely used open-source gateway) issue, 11 Dec 2026: a streaming request to Bedrock "keeps running to `max_tokens` after the client disconnects, so the whole response is billed." Dropped requests metered the full 6,000 output tokens. The same abort made directly with the AWS SDK metered about 8 tokens (3 s) and about 1,000 tokens (7 s). A fix for the zero-drain setting merged around 15 Dec, but the default stayed. — [LiteLLM #57987](https://github.com/BerriAI/litellm/issues/57987) [read via tool]
- This is partly deliberate. A merged LiteLLM change (27 Nov 2026, long-term-support branch) says "After a disconnect the proxy keeps reading the provider's stream to its end" and "the full response is billed and logged", so that the spend log is exact. `cancel_on_disconnect: true` turns it off. In its live test a client that gave up after 0.6 s was logged with 2,475 completion tokens. — [LiteLLM PR 54755](https://github.com/BerriAI/litellm/pull/54755) [read via tool]
- A draft, unmerged LiteLLM change shows one Esc press going from 116 to 5,457 completion tokens and a reviewer's risk note of "about 80 to 200 times the spend per cancel". — [LiteLLM PR 58390](https://github.com/BerriAI/litellm/pull/58390) [read via tool; DRAFT, not shipped]
- Open since 17 Aug 2026: for non-streaming requests "the proxy never tells the upstream provider to stop." The self-hosted backend ran about 67 s after the client left. The opt-in fix is off by default; a collaborator reproduced it on 17 Dec. — [LiteLLM #37140](https://github.com/BerriAI/litellm/issues/37140) [read via tool]
- OpenRouter's docs list providers where cancelling stops billing (OpenAI, Azure, Anthropic, DeepSeek, Together and others) and 20 or so where it does not (AWS Bedrock, Groq, Google, Mistral, Perplexity, Alibaba, SambaNova and others): "the model will continue processing and you will be billed for the complete response." — [OpenRouter docs](https://openrouter.ai/docs/api-reference/streaming) [read]
- Sources contradict each other. A tutorial says TrueFoundry's docs state OpenAI bills the full completion on cancel and Vertex/Azure bill nothing [search summary; I opened the TrueFoundry page but did not find that passage]; OpenRouter says OpenAI stops billing. The Bedrock result above (about 8 tokens on direct abort) also conflicts with OpenRouter listing Bedrock as unsupported.
- How often people cancel: Claude Code users interrupt in about 5% of turns when new and about 9% when experienced. — [Anthropic](https://www.anthropic.com/research/measuring-agent-autonomy) [read via tool; first-party data]
- A blog claims a 14% gap between billed and delivered output tokens. — [TianPan](https://tianpan.co/blog/2026/06/03/the-streaming-abort-signal-your-frontend-sent-that-your-provider-billed-for-the-unsent-tokens-anyway) [read; unnamed team, no data. Do not rely on it]

Specific complaint B: the price per token stays the same, the bill does not
- Anthropic's own pricing page: Claude 4.7 and later use a tokenizer that produces "approximately 30% more tokens for the same text". — [Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing) [read]
- Switching is forced: Anthropic gives at least 60 days' notice before retiring a public model. — [Anthropic deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations) [read]
- HN commenter: prices were ostensibly identical but the tokenizer changed, so cost per task rose. — [HN 49167098](https://news.ycombinator.com/item?id=49167098) [read]
- An engineer with 54 LLM workflows asks how others keep each on the right model for quality, speed and cost. I found no accepted answer. — [Ask HN, Aug 2026](https://news.ycombinator.com/item?id=49262312) [read]
- Across 8 reasoning models and 12 tasks, the model with the lower list price cost more in 32% of pairs. Gemini 3 Flash is listed 80% cheaper than GPT-5.4 but cost 38% more overall. The authors propose "cost distribution prediction as an open challenge". — [Price Reversal, arXiv 2603.23971v2](https://arxiv.org/abs/2603.23971) [read]

Specific complaint C: always-on agents pay to discover there is nothing to do
- HN commenter in the Meta token-cap thread: most spend "came from random claws running on cron", waking every 10 minutes to read everything. — [HN 48755442](https://news.ycombinator.com/item?id=48755442) [read; unverified single comment]
- One operator with 14 agents: about 90% of heartbeats in a week were idle; a simple pre-check removed about 260 model calls a day. Another user: "the whole idea that an agent has to spawn just to check if it has something to do" is unnecessary. — [Paperclip discussion 449](https://github.com/paperclipai/paperclip/discussions/449) [read via tool]
- OpenClaw users report about 2M input tokens a day (~$6) with zero activity. — [openclaw #64293](https://github.com/openclaw/openclaw/issues/64293) [search summary]
- A modelled (not measured) study puts empty wakes at 74-97% of the bill on a 30-minute heartbeat. — [Heym citing Cognio Labs](https://heym.run/blog/always-on-agents) [read; vendor]

Specific complaint D: prompt cache expires while you think or wait
- 23.1% of the Claude coding bill in 30 days of gateway traffic went to rebuilding expired caches, against 9.3% on GPT models. One 8-minute break on a 210,000-token session turns a $0.04 read into a $1.05 write. — [Requesty](https://www.requesty.ai/blog/claude-5-minute-prompt-cache) [read; vendor, own traffic]
- Claude Code shipped automatic compaction on idle to fix this. Users objected that it "silently discards working context" (about 33 thumbs-up). — [claude-code #98747](https://github.com/anthropics/claude-code/issues/98747) [read via tool]

Specific complaint E: agents flood the test pipeline (CI)
- A founder said "our CI bill got close to our inference bill." — [Launch HN: StarSling](https://news.ycombinator.com/item?id=50536468) [read; vendor]
- A developer reports about $12,000 charged and $25,000+ outstanding on GitHub Actions after agents ran CI. — [Sulat](https://news.sulat.com/2026/12/19/github-actions-agent-bill/) [read via tool; secondary news]

Specific complaint F: spending caps kill work in progress
- Four subagents were cut off mid-response when credits ran out; partial work had to be re-run. No figures given. — [claude-code #118940](https://github.com/anthropics/claude-code/issues/118940) [read via tool; one report]

### Inferences
- A is unusual because several maintained tools chose accurate accounting over stopping the spend, and published lists of who stops billing conflict. That is a factual gap one person can close.
- B recurs with every model launch, so a result stays useful.

### Gaps
- No trustworthy figure for the share of total spend lost to cancelled requests.
- No direct r/FinOps, r/mlops or r/LocalLLaMA evidence; no earnings-call evidence.

## Which complaints have no accepted answer, and why do existing products fail?

### Takeaway
A and B have no accepted answer. C has a simple answer that works for simple cases. D and E had gaps in mid-2026 but no longer do.

### Cited Findings
- A: a cancelled stream does not return a usage figure, so tools estimate or drain. The token-budget catalogue of 63 incidents lists cancelled-stream usage as something its approach cannot detect and says to reconcile against provider billing. — [arXiv 2606.04056](https://arxiv.org/html/2606.04056) [read in part]
- A, SDK angle: guides say OpenAI and Anthropic Python SDKs default to a 10-minute timeout plus two automatic retries, so one unanswered request can be sent three times. — [Claude Lab](https://claudelab.net/en/articles/api-sdk/claude-api-sdk-default-timeout-retry-nonstreaming-duplicate-billing) [intro read, rest paywalled; not checked against SDK docs]
- B: the same prompt on the same model can vary up to 9.7x in thinking tokens, which the authors call an irreducible noise floor for per-query prediction. — [arXiv 2603.23971](https://arxiv.org/abs/2603.23971) [read]
- B: on the same agent task the most expensive run typically uses twice the tokens of the cheapest. — [arXiv 2604.22750](https://arxiv.org/abs/2604.22750) [read]
- B: common advice is to replay real traffic; the guides I found give no sample size. [search summary]

### Inferences
- B's noise applies to single requests. A monthly bill is a sum over many requests, so it may be predictable even when one request is not. That distinction is the opening.

### Gaps
- I did not test whether the current LiteLLM release still drains by default on every route. Behaviour differs by route and version.

## Who has budget and what do they pay now?

### Takeaway
Platform and finance teams with $100 to $6,000 per engineer per month in token spend have budget. They pay gateways, observability tools and consultants. I found no one paying specifically for A.

### Cited Findings
- Reported per-developer spend runs from $200 a month to $500 a day. — [Pragmatic Engineer](https://blog.pragmaticengineer.com/the-pulse-token-spend-breaks-budgets-what-next/) [read via tool]
- Among organisations spending over $100 a month on coding through one gateway, the median Claude team lost 23.3% of its bill to pauses. — [Requesty](https://www.requesty.ai/blog/claude-5-minute-prompt-cache) [read; vendor]

### Inferences
- A: likely users are chat and voice product teams, gateway makers and self-hosters. The likely "sale" is reputation and a free test tool, not a product.
- B: likely buyers are FinOps leads and platform teams facing a retirement date.

### Gaps
- No verified prices paid for tools that address A or B.

## For the top candidates, who already works on it?

### Takeaway
A: two single-provider blog tests and no multi-provider study found. B: the problem is documented and prediction is declared open. C: at least two papers plus simple pre-checks.

### Cited Findings
**1. Paying after you hang up (best)**
- DeepSeek only: 16 aborted requests; billing followed the abort point, not `max_tokens`. — [DEV post](https://dev.to/kristinz/you-aborted-the-llm-request-did-you-actually-stop-the-ai-2i7e) [read]
- One Claude model only: 100 aborts, on average 12 tokens past the cut, maximum 34; the author calls it "pennies". Missing the close handler cost 64x more. — [Claude Lab](https://claudelab.net/en/articles/api-sdk/claude-api-streaming-cancellation-abortcontroller-cost-guide) [free part read]
- vLLM under overload: later-aborted executions took 79-85% of computed prompt tokens. The paper was WITHDRAWN pending institutional review. — [arXiv 2611.08684](https://arxiv.org/abs/2611.08684) [abstract read]
- Billing-audit papers study dishonest token inflation, not cancellation. — [arXiv 2609.20370](https://arxiv.org/abs/2609.20370) [abstract read]
- vLLM's own non-streaming disconnect bug was reported in October and the reporter agreed it was already fixed. — [vLLM #61918](https://github.com/vllm-project/vllm/issues/61918) [read via tool]
- Left open: a measured table across providers and gateways, for streaming, non-streaming, timeout-and-retry and reasoning-phase aborts.

**2. Forecasting the bill before a forced model change (decent)**
- Price Reversal covers ranking and per-query noise; "How Do AI Agents Spend Your Money" covers per-task prediction. Neither abstract gives a sample size for a whole-workload bill. — [2603.23971](https://arxiv.org/abs/2603.23971), [2604.22750](https://arxiv.org/abs/2604.22750)
- Left open: how many replayed requests give a bill forecast within 10%, by workload type.

**3. Always-on agents waking for nothing (weak)**
- A small trigger model replaces the LLM wake decision and saves at least 21% of LLM calls. — [arXiv 2605.30152](https://arxiv.org/abs/2605.30152) [search summary]
- HiMe compares triggers with fixed polling on wearable data. — [arXiv 2607.21019](https://arxiv.org/abs/2607.21019) [search summary]
- Left open: how many important events a cheap check misses in office-type work.

**Dropped as crowded or taken**
- Cache expiry during pauses: [keepalive paper](https://arxiv.org/abs/2607.19214) [read in part], Requesty's five tested fixes, Claude Code's built-in feature, and at least five open-source plugins [search summary].
- Agent CI bills: StarSling, [Trunk Dynamic CI](https://trunk.io/dynamic-ci), Vitko and other runner vendors.
- Agent harness overhead: [arXiv 2612.05657](https://arxiv.org/abs/2612.05657) (Dec 2026) already reports the "harness tax", 2.1x cost for no detectable success gain [read via tool].
- "Messy code costs agents more tokens": [2605.20049](https://arxiv.org/abs/2605.20049) (7.1% fewer input tokens on clean code), [2606.21804](https://arxiv.org/abs/2606.21804), [2610.21914](https://arxiv.org/abs/2610.21914) [search summary].
- Evaluation cost: heavily written about since [EvalEval, Apr 2026](https://evalevalai.com/research/2026/04/29/eval-costs-bottleneck/) [search summary].
- Spending caps killing work: only one good report found, not enough evidence of demand.

### Inferences
**First experiment for 1.** 10-12 endpoints plus LiteLLM with default settings. Ask for a ~6,000-token answer, abort at 1, 3 and 10 seconds, 30 times each, one API key per condition, then read the provider's own usage export a day later. Include a run-to-completion control. Rough cost: 12 x 90 x 6,000 is about 6.5M output tokens at worst, so about $65-130 at $10-20 per million. Kill test: if every direct provider stops within ~50 tokens AND current LiteLLM releases stop by default, there is no story.
Possible headline: "Press stop and X of 12 AI services keep charging you."

**Strongest argument against 1.** Money. A wasted 6,000-token answer costs about $0.12 at $20 per million output tokens. At 5-9% of turns that is about one cent per turn at most, versus about $1 for one expired cache on a large session. For coding agents most spend is input. It matters more for chat, voice and self-hosted GPUs, but I have no measured share. It is also fixable with one setting, so it is a strong audit and a weak product.

**First experiment for 2.** Start almost free: the authors of [2604.22750](https://arxiv.org/html/2604.22750) say they open-sourced over 34,000 agent trajectories with repeated runs per task across models, so error-versus-n can be computed offline first (availability not checked). Then a live test: Three workloads (extraction, support chat, one tool-using agent), 300 requests each, an old and a new model, 3 repeats. Compare three forecasts of the total: list price, list price plus recounted tokens, and a paired sample of n requests. Plot error against n. Kill test: if a random sample of ~50 is always within 10%, the answer is trivial (though still quotable).
Possible headline: "N replayed requests predict next month's bill within 10%; the price list misses by Y%."

**Strongest argument against 2.** "Replay a sample" is obvious advice, and the average may settle quickly. Agent workloads, where error is largest, are the hardest to replay because tools change state.

**First experiment for 3.** Replay a public email or issue stream; compare always-wake with a rule check and count missed important events. Against: a few lines of code already fix the common case.

### Gaps
- Absence of a multi-provider abort study is based on several searches, not an exhaustive review. Re-check before publishing.
- Keyword checks of both full texts (2603.23971, 2604.22750) found no sample-size or whole-bill forecast result, but I did not read them end to end. Do so before starting candidate 2.

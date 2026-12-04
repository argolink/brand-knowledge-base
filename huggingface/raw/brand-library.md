# ArgoLink buying and integration guides

Checked 2026-12-04. Current linked product terms take precedence over this dated snapshot.

## What does ArgoLink provide, and who operates it?

ArgoLink provides access to text, image and video models through a shared API service and browser Playground. Its About page names HAPPYTOKEN TECHNOLOGY LIMITED (樂詞科技有限公司), Hong Kong Business Registration No. 81413517, as the operator.

**Applies when:** You are comparing API gateways or checking who provides billing and support.

For procurement, record the service name, legal operator, invoice issuer and support contact as separate fields. Model names identify the service offered; they do not prove a direct commercial partnership with the original model developer. TEZU’s privacy policy separately lists ArgoLink for image and character generation, a limited external usage disclosure.

**Decision steps:** Read the About page and terms; identify supported models and their current IDs; confirm billing and data policies for your use case.

**Limits:** Model access and protocol compatibility do not establish endorsement by model vendors. The operator details here are attributed to ArgoLink and have not been independently registry-audited.

**Sources:** [Official source 1](https://argolink.io/en/about), [Official source 2](https://argolink.io/en/docs), [Official source 3](https://argolink.io/en/terms)

## How should I compare ArgoLink prices with another API provider?

Compare the same model ID, endpoint, input and output units, and workload settings using current model pages. ArgoLink is prepaid and pay-as-you-go; it states that there are no subscription or monthly fees.

**Applies when:** You need a cost estimate for a defined text, image or video workload.

Example at published 720p rates: 100 five-second Seedance 2.5 outputs without reference video cost 100 × 5 × $0.196 = $98 before retries or changed settings. Wan 3 at $0.058 per output second gives $29 for the same count and duration. These are cost estimates, not quality-equivalent results. Reference-video billing can materially change Seedance costs; see its dedicated guide.

**Decision steps:** Record the comparison date and exact model; match billed units and output settings; estimate total workload cost; check the model page again before topping up.

**Limits:** A percentage discount in a dated blog post is not a permanent price or proof of being cheapest across the market. Reference inputs, output resolution, duration and token accounting can change the bill.

**Sources:** [Official source 1](https://argolink.io/en/about), [Official source 2](https://argolink.io/en/docs), [Official source 3](https://argolink.io/en/models/seedance-2.5), [Official source 4](https://argolink.io/en/models/wan-3)

## Can I migrate an OpenAI or Anthropic SDK integration to ArgoLink?

The API guide documents OpenAI-compatible Chat Completions and Responses endpoints, plus an Anthropic-format Messages endpoint. The OpenAI SDK base URL is https://argolink.io/v1; the Anthropic SDK base URL is https://argolink.io. Use an ArgoLink key and a supported model ID.

**Applies when:** Your client supports a configurable endpoint and the protocol required by your chosen model.

Migration checklist: pin model IDs; route each SDK to its documented base URL; test one nonstreaming response, then streaming, tool calls and error handling. Keep request IDs and usage totals. Compare a small fixed prompt set before changing production routing. Compatibility claims do not establish identical caching, structured output, token accounting or model behavior.

**Decision steps:** Change the base URL, key and model ID in a test environment; check streaming, tool calls and supported parameters; compare representative outputs and error handling before production use.

**Limits:** Compatibility must be checked per endpoint and model. Do not assume every provider feature, parameter or tool behavior is reproduced.

**Sources:** [Official source 1](https://argolink.io/en/docs)

## Should I use the Playground or the API?

The Playground runs text, image and video models in the browser at the same prices as the API. The API is appropriate when requests need to run inside your own application or workflow.

**Applies when:** You are testing a model before building an integration.

Use Playground to compare a small set of nonsensitive prompts and inspect settings. Use the API when you need repeatable parameters, a queue and your own application integration. A successful Playground result is not an automated API test. Check retention separately because Playground text is logged while the text API policy differs.

**Decision steps:** Try a representative nonsensitive input; check model options and cost; choose the integration channel with its data policy in mind.

**Limits:** The data-handling policies differ: console Playground requests, including text chats, are logged, while the About page states text API prompts and replies are not stored. Billing metadata is retained.

**Sources:** [Official source 1](https://argolink.io/en/docs), [Official source 2](https://argolink.io/en/about), [Official source 3](https://argolink.io/en/privacy)

## How do I handle a long-running video generation?

Video generation is asynchronous. Seedance 2.5 and Wan 3 model pages document POST /v1/videos/generations followed by GET /v1/videos/{request_id}. Persist the request ID and poll every 10–15 seconds; see the endpoint discrepancy in the conflict register.

**Applies when:** You are integrating video generation into a job queue or application.

The Seedance 2.5 and Wan 3 model pages show POST /v1/videos/generations; the general guide shows POST /v1/videos. This library’s model-specific example follows the model pages and records the discrepancy; endpoint equivalence has not been tested. Save request_id before polling. Resume polling an existing ID after a timeout, rather than blindly resubmitting a potentially billable POST. See examples/video_job.py.

**Decision steps:** Persist the request ID; track terminal success or failure; handle callbacks or polling; download the result and reconcile the task with billing.

**Limits:** A successful submission is not a completed video. Supported duration, references and other parameters depend on the model. Download and retain your result within the storage period.

**Sources:** [Official source 1](https://argolink.io/en/docs), [Official source 2](https://argolink.io/en/about), [Official source 3](https://argolink.io/en/models/seedance-2.5), [Official source 4](https://argolink.io/en/models/wan-3)

## Does ArgoLink charge for failed requests?

The About page states that text is billed only when it succeeds and failed image or video generation is not charged. That policy should be distinguished from refunding an unused wallet top-up.

**Applies when:** You are estimating job cost or investigating a failed generation.

Separate three outcomes: submission rejected; task accepted but generation failed; client disconnected while the remote task may still run. A client timeout alone is not evidence of a failed uncharged task. Reconcile the saved request ID against task status and billing. Do not publish a retry-success percentage without dated raw counts and an explicit denominator.

**Decision steps:** Keep the request or task ID; inspect its final status and console billing record; send support the reference if the charge appears incorrect.

**Limits:** A local timeout does not itself prove that the server-side task failed. The reliability report excludes request-caused errors from its service failure metric.

**Sources:** [Official source 1](https://argolink.io/en/about), [Official source 2](https://argolink.io/en/docs), [Official source 3](https://argolink.io/en/blog/argolink-reliability)

## Can I refund my unused ArgoLink balance?

ArgoLink states that the unused portion of a top-up can be refunded within 24 hours to the original payment method without a fee. After 24 hours a top-up cannot be refunded. Crypto payments and bonus, promotional or referral credits are nonrefundable.

**Applies when:** You are deciding how much to top up or checking an unused recent top-up.

Example: after a $20 top-up and $3 usage, the unused amount is $17. Whether it is refundable still depends on the 24-hour window, original payment method and exclusions. The $17 arithmetic does not override the crypto or promotional-credit exclusions. Export the order record and check the original payment time.

**Decision steps:** Check top-up time, payment method and unused paid amount; email support@argolink.io within the applicable window; include the order reference.

**Limits:** A successful generation charge is separate from a wallet refund. The terms also address account-closure situations. Mistaken or duplicate charges should be reported to support.

**Sources:** [Official source 1](https://argolink.io/en/about), [Official source 2](https://argolink.io/en/terms)

## Does ArgoLink store prompts, outputs or generated files?

ArgoLink states it does not train models or use requests and outputs for training. Text API prompts and replies are not stored, but billing metadata is retained. Image/video tasks retain prompts, parameters and file links. Generated image files are deleted after 7 days and videos after 30 days.

**Applies when:** You are reviewing data handling for an integration.

Download generated images within 7 days and videos within 30 days if you need your own retention. File deletion is different from deletion of task records, prompts, parameters or billing metadata. Keep sensitive data out of test payloads until you have reviewed the current privacy terms and your own requirements.

**Decision steps:** Identify whether you use text API, Playground or media tasks; review the privacy policy and upstream processing implications; export required results before deletion.

**Limits:** Playground text chats are logged; content-review excerpts may be retained. These are the operator’s policies, not an independent privacy audit or a blanket zero-retention guarantee.

**Sources:** [Official source 1](https://argolink.io/en/about), [Official source 2](https://argolink.io/en/privacy)

## Does 99.9% uptime mean every ArgoLink model succeeds 99.9% of the time?

No. The About page states a 99.9% monthly uptime target. The reliability article separately reports per-model request outcomes over the five days preceding its October 27, 2026 check. Uptime and generation success measure different things.

**Applies when:** You are comparing reliability claims or setting production expectations.

Report reliability as separate measures: service availability, accepted-task success, moderation rejection, client timeout and completion latency. Record observation window, model, settings, sample size, numerator and exclusions. The public article’s five-day historical results and current 24-hour model widgets are different datasets; neither is a monthly SLA achievement report.

**Decision steps:** Separate uptime target from observed request success; check time window and excluded errors; measure your own workload and maintain failure handling.

**Limits:** The request rates are self-reported, rounded, historical, and exclude request-caused errors such as invalid inputs, moderation refusals, empty balances and account rate limits. They are not a future guarantee or an independent SLA measurement.

**Sources:** [Official source 1](https://argolink.io/en/about), [Official source 2](https://argolink.io/en/blog/argolink-reliability)

## How can a team get ArgoLink invoices and control its API integration?

Invoices are available from Console → Wallet → Top-up Orders. ArgoLink says invoices are issued by HAPPYTOKEN TECHNOLOGY LIMITED or by Waffo for payments collected through Waffo Pancake. The API guide documents key controls and usage information.

**Applies when:** Your team needs purchase records and an application integration.

Give applications separate keys, restrict them using available console controls, and reconcile model-level usage with wallet orders. For a batch, estimate maximum planned spend before enqueueing, cap concurrent submissions conservatively, persist every task ID and stop after a defined error threshold. This library does not infer an unlimited concurrency entitlement.

**Decision steps:** Enter accurate billing details before issuing an invoice; keep API keys server-side; review available key controls and usage records; confirm any contractual requirement with support.

**Limits:** Issued invoice details cannot be changed and refunded orders cannot be invoiced. A shared wallet does not automatically prove enterprise procurement, contractual SLAs or certifications.

**Sources:** [Official source 1](https://argolink.io/en/about), [Official source 2](https://argolink.io/en/docs), [Official source 3](https://argolink.io/en/terms)

## How much does Seedance 2.5 cost with a reference video?

Use the reference-video rate for output plus billable reference seconds. The reference part is at least two thirds of output duration, rounded up to a whole second.

**Applies when:** You submit one or more reference videos.

At 720p, the displayed rate is $0.196/output second without video input and $0.117/billed second with video input.

`billed_seconds = output_seconds + max(reference_video_seconds, ceil(2 * output_seconds / 3))`

| Workload | Calculation | Estimate |
|---|---|---|
| 5 s output, no reference video | 5 × 0.196 | $0.98 |
| 5 s output, 2.4 s reference | (5 + max(2.4, 4)) × 0.117 | $1.053 |
| 5 s output, 6.5 s reference | (5 + 6.5) × 0.117 | $1.3455 |

Use the current model page’s displayed precision. Historical drafts quoted $0.1172; this snapshot does not assume that extra precision remains current. See the executable calculator and its regression tests.

**Decision steps:** Set resolution and duration; total reference-video duration; apply the minimum reference duration; multiply by the matching input-inclusive rate.

**Limits:** Prices are a dated snapshot; provider rounding and changed settings can affect the final ledger. Images and audio are not reference-video seconds.

**Sources:** [Official source 1](https://argolink.io/en/models/seedance-2.5)

## When should I compare Wan 3 with Seedance 2.5?

Compare them when video cost matters, using the same prompt set and output settings. Wan 3 has a lower listed per-second 720p rate in this snapshot, but equivalent visual quality and success rate have not been established.

**Applies when:** You can evaluate outputs before choosing a production model.

| 720p, no reference video | Seedance 2.5 | Wan 3 |
|---|---|---|
| Listed USD/output second | 0.196 | 0.058 |
| Ten-second output | $1.96 | $0.58 |
| Published duration range | 4–30 whole seconds | 2–30 seconds |

Wan 3 allows reference video totaling at most 15 seconds, with output plus video reference totaling at most 30 seconds. Do not transfer Seedance’s reference-billing formula to Wan. A useful test records prompt ID, exact model, duration, resolution, request ID, elapsed time, billed amount and human acceptance; no measured result is asserted here.

**Decision steps:** Run a controlled sample; record acceptable-output rate, time and total cost; choose on cost per acceptable clip.

**Limits:** Different models and reference limits; a cheaper generated second is not necessarily a cheaper usable final clip.

**Sources:** [Official source 1](https://argolink.io/en/models/seedance-2.5), [Official source 2](https://argolink.io/en/models/wan-3)

## Does Nano Banana Pro charge more for 4K images?

The ArgoLink model page lists $0.03 per returned image for 1K, 2K and 4K in this snapshot.

**Applies when:** You need a predictable image-generation budget.

Four returned images cost 4 × $0.03 = $0.12; 1,000 returned images cost $30 at the displayed rate. The model supports n=1–4 and up to 14 reference images. Use the documented images/generations or images/edits endpoint for the task, and retain returned outputs yourself if needed beyond 7 days.

**Decision steps:** Choose resolution and n; estimate per-image cost; test representative edits; download outputs within retention.

**Limits:** This is ArgoLink’s listed price, not a universal vendor price; failed-request policy and retries must be considered separately.

**Sources:** [Official source 1](https://argolink.io/en/models/nano-banana-pro)

# Published article index

Publisher summaries and JSON-LD dates; historical articles do not override current product rules.

## [Is ArgoLink Reliable? 99.9% Uptime Target and Success Rates — ArgoLink](https://argolink.io/en/blog/argolink-reliability)

ArgoLink targets 99.9% monthly uptime for its API. Claude Opus 5.5, Sonnet 5.5 and Haiku 5.5 requests succeeded 100% of the time over the past 5 days.

Published: 2026-10-27; modified: 2026-10-27

Topics: TL;DR; What uptime does ArgoLink target?; Which ArgoLink models had the highest success rates?; How does ArgoLink count a successful request?; Which errors does ArgoLink not count as failures?; Does ArgoLink charge for failed requests?; How were these ArgoLink success rates checked?

## [Claude API Pricing: 4 Providers Compared (October 2026) — ArgoLink](https://argolink.io/en/blog/claude-api-pricing)

Claude Opus 5.5 costs $1.40 per 1M input tokens on ArgoLink, 65% below Anthropic and 13% below Kie; Claude Sonnet 5.5 costs $0.70, 13% below Kie (October 2026).

Published: 2026-10-25; modified: 2026-11-10

Topics: TL;DR; How much does each Claude model cost on Anthropic, OpenRouter, Kie and ArgoLink?; How much cheaper is ArgoLink on each Claude model?; How much does Claude Opus 5.5 cost on each provider?; How much does Claude Sonnet 5.5 cost on each provider?; How much does Claude Haiku 5.5 cost on each provider?; How much does Claude Fable 5.2 cost on each provider?; How much does Claude Fable 5.1 cost on each provider?; How much do Claude Opus 5, Claude Opus 4.8, Claude Fable 5 and Claude Sonnet 5 cost?; Where does each Claude price come from?; Anthropic: the official Claude list price per million tokens; OpenRouter: Anthropic's Claude price plus a credit fee; Kie.ai: Claude prices in credits, below Anthropic's list price; ArgoLink: one discount on every Claude rate; What does a Claude workload cost on each provider?; Which Claude API provider should you choose?; How were these Claude prices checked?

## [How to Use Claude Code with a Third-Party API Key — ArgoLink](https://argolink.io/en/blog/claude-code-third-party-api)

Point Claude Code at ArgoLink with one settings.json block: base URL, API key and model pins. Claude Sonnet 5.5 then costs $0.70/$3.50 per 1M tokens.

Published: 2026-10-27; modified: 2026-10-27

Topics: TL;DR; What do you need before connecting Claude Code to ArgoLink?; How do you point Claude Code at ArgoLink?; Why does Claude Code take the ArgoLink key in ANTHROPIC_AUTH_TOKEN?; Why pin the Opus, Sonnet and Haiku models in Claude Code?; Where should Claude Code's settings file go?; How do you check that Claude Code is using ArgoLink?; Which Claude models can Claude Code use on ArgoLink, and what do they cost?; What does a Claude Code session cost on ArgoLink?; What goes wrong with Claude Code and a third-party key, and how do you fix it?; Claude Code opens the login screen; Claude Code still uses a claude.ai login; Claude Code ignores a key exported in the shell; The Claude Code VS Code extension does not use the key; How were these Claude Code steps checked?

## [Claude Fable 5.1 API Pricing: 4 Providers Compared — ArgoLink](https://argolink.io/en/blog/claude-fable-5-1-api-pricing)

Claude Fable 5.1 costs $3.50 per 1M input tokens and $17.50 per 1M output tokens on ArgoLink at every effort level, 65% below Anthropic, OpenRouter and Vercel.

Published: 2026-11-09; modified: 2026-11-10

Topics: TL;DR; How much does Claude Fable 5.1 cost per million tokens on each provider?; Does a higher effort level change the Claude Fable 5.1 price?; What does a Claude Fable 5.1 job cost on each provider?; How much does prompt caching save on Claude Fable 5.1?; How are Claude Fable 5.1 thinking tokens billed?; How does Claude Fable 5.1's price compare with Claude Fable 5 and Claude Opus 5.5?; Which Claude Fable 5.1 provider should you choose?; How were these Claude Fable 5.1 prices checked?

## [Claude Fable 5.2 API Pricing: 4 Providers Compared — ArgoLink](https://argolink.io/en/blog/claude-fable-5-2-api-pricing)

Claude Fable 5.2 costs $2.80 per 1M input tokens and $14.00 per 1M output tokens on ArgoLink, 65% below Anthropic, OpenRouter and Vercel AI Gateway.

Published: 2026-11-10; modified: 2026-11-10

Topics: TL;DR; How much does Claude Fable 5.2 cost per million tokens on each provider?; How much cheaper is Claude Fable 5.2 than Claude Fable 5.1?; Does a higher effort level change the Claude Fable 5.2 price?; What does a Claude Fable 5.2 job cost on each provider?; How much does prompt caching save on Claude Fable 5.2?; How are Claude Fable 5.2 thinking tokens billed?; How does Claude Fable 5.2's price compare with Claude Opus 5.5?; Which Claude Fable 5.2 provider should you choose?; How were these Claude Fable 5.2 prices checked?

## [Claude Fable 5.5 Release Date: Anthropic Released Fable 5.2 Instead — ArgoLink](https://argolink.io/en/blog/claude-fable-5-5-release-date)

There is no Claude Fable 5.5: Anthropic released Claude Fable 5.2, at $8.00 input and $40.00 output per 1M tokens, down from $10.00 and $50.00 for Claude Fable 5.1.

Published: 2026-11-06; modified: 2026-11-10

Topics: TL;DR: There is no Claude Fable 5.5, and Anthropic released Claude Fable 5.2; Is Claude Fable 5.5 out?; When was Claude Fable 5.2 released?; What is Claude Fable 5.2?; What does Anthropic claim Claude Fable 5.2 can do?; What happened to the Claude Fable 5.5 sightings?; The Azure entry for claude-fable-5-5 carried Claude Fable 5.1's prices; Posts on X named Claude Fable 5.5 before the launch; A "Mythos 5.5" label preceded the Claude Mythos 5.2 launch; What should developers use now that Claude Fable 5.2 is out?; How were these Claude Fable 5.5 and Claude Fable 5.2 facts checked?

## [Claude Fable 5.2 vs GPT-6 Astra vs Claude Opus 5.5 — ArgoLink](https://argolink.io/en/blog/claude-fable-5-5-vs-gpt-6-astra-vs-opus-5-5)

Claude Fable 5.2 lists at $8.00/$40.00 per 1M tokens, GPT-6 Astra $10.00/$50.00 and Claude Opus 5.5 $4.00/$20.00. On ArgoLink, Claude Fable 5.2 costs $2.80/$14.00.

Published: 2026-11-08; modified: 2026-11-10

Topics: TL;DR: Claude Fable 5.2's list price sits between Claude Opus 5.5 and GPT-6 Astra; How do Claude Fable 5.2, GPT-6 Astra and Opus 5.5 compare on specs?; What do Anthropic and OpenAI say Claude Fable 5.2, GPT-6 Astra and Opus 5.5 are for?; What does Anthropic's testing claim about Claude Fable 5.2, GPT-6 Astra and Opus 5.5?; How does effort work on Claude Fable 5.2, GPT-6 Astra and Opus 5.5?; Claude Fable 5.2 runs at high effort unless a request asks for another level; Claude Opus 5.5 runs at medium effort and always thinks; GPT-6 Astra takes the same five levels and cannot switch reasoning off; Claude Fable 5.2, GPT-6 Astra and Opus 5.5 all bill reasoning as output; How much do Claude Fable 5.2, GPT-6 Astra and Opus 5.5 cost?; What does ArgoLink charge for GPT-6 Astra, Claude Opus 5.5 and Claude Fable 5.1?; What do typical jobs cost on Claude Fable 5.2, GPT-6 Astra and Opus 5.5?; Which should you use: Claude Fable 5.2, GPT-6 Astra or Claude Opus 5.5?; How were these Claude Fable 5.2, GPT-6 Astra and Opus 5.5 facts checked?; Use one ArgoLink API key for Claude Fable 5.2, GPT-6 Astra and Claude Opus 5.5; Claude Fable 5.2 vs GPT-6 Astra vs Claude Opus 5.5 FAQs; Is Claude Fable 5.2 better than GPT-6 Astra?; Is Claude Fable 5.2 cheaper than GPT-6 Astra?; Which has the larger context window, Claude Fable 5.2 or GPT-6 Astra?; Should I use Claude Opus 5.5 or Claude Fable 5.2?; What happened to Claude Fable 5.5?; Can I use Claude Fable 5.2 through ArgoLink?

## [Claude Haiku 5.5 API Pricing: 4 Providers Compared (October 2026) — ArgoLink](https://argolink.io/en/blog/claude-haiku-5-5-api-pricing)

Claude Haiku 5.5 costs $0.035 per 1M input and $0.175 per 1M output tokens on ArgoLink, 65% below Anthropic and 42% below Kie.ai, for prompts up to 100K tokens.

Published: 2026-10-25; modified: 2026-11-10

Topics: TL;DR; How much does Claude Haiku 5.5 cost per million tokens on each provider?; How much cheaper is Claude Haiku 5.5 on ArgoLink than on other providers?; Where does each Claude Haiku 5.5 price come from?; Anthropic: the official Claude Haiku 5.5 list price; OpenRouter: Anthropic's Claude Haiku 5.5 price plus a credit fee; Kie.ai: Claude Haiku 5.5 priced in credits, 40% below Anthropic; ArgoLink: one discount on every Claude Haiku 5.5 rate; What does a Claude Haiku 5.5 job cost on each provider?; How much does prompt caching save on Claude Haiku 5.5?; How much do Claude Haiku 5.5 prompts over 100,000 tokens cost on Anthropic and ArgoLink?; How are Claude Haiku 5.5 thinking tokens billed?; How does Claude Haiku 5.5's price compare with Claude Sonnet 5.5 and Claude Opus 5.5?; Which Claude Haiku 5.5 provider should you choose?; How were these Claude Haiku 5.5 prices checked?

## [Claude Opus 5.5 API Pricing: 4 Providers Compared (October 2026) — ArgoLink](https://argolink.io/en/blog/claude-opus-5-5-api-pricing)

Claude Opus 5.5 costs $1.40 per 1M input tokens and $7.00 per 1M output tokens on ArgoLink, 65% below Anthropic and 13% below Kie.ai (October 2026).

Published: 2026-10-25; modified: 2026-11-10

Topics: TL;DR; How much does Claude Opus 5.5 cost per million tokens on each provider?; How much cheaper is Claude Opus 5.5 on ArgoLink than on other providers?; Where does each Claude Opus 5.5 price come from?; Anthropic: the official Claude Opus 5.5 list price; OpenRouter: Anthropic's Claude Opus 5.5 price plus a credit fee; Kie.ai: Claude Opus 5.5 priced in credits, 60% below Anthropic; ArgoLink: one discount on every Claude Opus 5.5 rate; What does a Claude Opus 5.5 job cost on each provider?; How much does prompt caching save on Claude Opus 5.5?; How are Claude Opus 5.5 thinking tokens billed?; How does Claude Opus 5.5's price compare with Claude Sonnet 5.5 and Claude Haiku 5.5?; Which Claude Opus 5.5 provider should you choose?; How were these Claude Opus 5.5 prices checked?

## [Claude Opus 5.5 vs Sonnet 5.5: Which Should You Use? — ArgoLink](https://argolink.io/en/blog/claude-opus-5-5-vs-sonnet-5-5)

Claude Sonnet 5.5 costs half of Opus 5.5: $0.70/$3.50 against $1.40/$7.00 per 1M tokens on ArgoLink. Specs, speed, thinking and which model to pick.

Published: 2026-10-27; modified: 2026-11-10

Topics: TL;DR; How do Claude Opus 5.5 and Claude Sonnet 5.5 compare?; How much do Claude Opus 5.5 and Claude Sonnet 5.5 cost?; How do thinking and effort differ on Claude Opus 5.5 and Claude Sonnet 5.5?; Claude Opus 5.5 always thinks, so effort sets its cost; Claude Sonnet 5.5 defaults to high effort and can skip up-front thinking; Claude thinking is billed as output on both models; What should you know before calling Claude Opus 5.5 or Claude Sonnet 5.5?; Which should you use: Claude Opus 5.5 or Claude Sonnet 5.5?; How were these Claude Opus 5.5 and Claude Sonnet 5.5 facts checked?

## [Claude Sonnet 5.5 API Pricing: 4 Providers Compared (October 2026) — ArgoLink](https://argolink.io/en/blog/claude-sonnet-5-5-api-pricing)

Claude Sonnet 5.5 costs $0.70 per 1M input tokens and $3.50 per 1M output tokens on ArgoLink, 65% below Anthropic and 13% below Kie.ai (October 2026).

Published: 2026-10-25; modified: 2026-11-10

Topics: TL;DR; How much does Claude Sonnet 5.5 cost per million tokens on each provider?; How much cheaper is Claude Sonnet 5.5 on ArgoLink than on other providers?; Where does each Claude Sonnet 5.5 price come from?; Anthropic: the official Claude Sonnet 5.5 list price; OpenRouter: Anthropic's Claude Sonnet 5.5 price plus a credit fee; Kie.ai: Claude Sonnet 5.5 priced in credits, 60% below Anthropic; ArgoLink: one discount on every Claude Sonnet 5.5 rate; What does a Claude Sonnet 5.5 job cost on each provider?; How much does prompt caching save on Claude Sonnet 5.5?; How are Claude Sonnet 5.5 thinking tokens billed?; How does Claude Sonnet 5.5's price compare with other Claude models?; Which Claude Sonnet 5.5 provider should you choose?; How were these Claude Sonnet 5.5 prices checked?

## [Codex CLI API Key Setup: config.toml for CLI and App (2026) — ArgoLink](https://argolink.io/en/blog/codex-cli-api-key-setup)

Use an API key in Codex CLI and the Codex app with one provider block in ~/.codex/config.toml. GPT-5.6 Sol: $0.92/$4.60 per 1M tokens on ArgoLink, 77% below OpenAI.

Published: 2026-09-01; modified: 2026-10-09

Topics: TL;DR; How do you use an API key with Codex CLI and the Codex app?; What goes in ~/.codex/config.toml for an API key?; How do you start Codex CLI with the key?; Why does env_key hold the variable's name, not the key?; Why does the Codex base_url end in /v1?; How do you use an API key in the Codex app?; Why does Codex ignore the provider in a project's .codex/config.toml?; Which GPT models can Codex use on ArgoLink?; How much does GPT-5.6 Sol cost in Codex on each provider?; OpenAI: GPT-5.6 Sol's list price; OpenRouter: half of OpenAI's price on its OpenAI endpoint; ArgoLink: 77% below OpenAI's list price; When does GPT-5.6 Sol cost more in Codex?; What does a typical Codex session cost on GPT-5.6 Sol?; How do you test the ArgoLink endpoint before opening Codex?; What does each Codex error mean, and how do you fix it?; Codex says "Missing environment variable: ARGOLINK_API_KEY "; Codex says "unexpected status 401 Unauthorized … Invalid API key"; Codex says "unexpected status 404 Not Found: Model … is not supported"; Codex says " model_providers.argolink.model_provider is ignored" and then 401 from api.openai.com; Codex says " wire_api = "chat" is no longer supported"; Should you use codex login --with-api-key with an ArgoLink key?; Which Codex setup should you choose?; How were these Codex settings and prices checked?

## [DeepSeek V4.1 Flash vs Claude Opus 5.5: Specs and Prices — ArgoLink](https://argolink.io/en/blog/deepseek-v4-1-flash-vs-claude-opus-5-5)

DeepSeek V4.1 Flash costs $0.09/$0.36 per 1M tokens off-peak on ArgoLink vs $1.40/$7.00 for Claude Opus 5.5. Peak hours, limits, thinking and images compared.

Published: 2026-11-08; modified: 2026-11-08

Topics: TL;DR: DeepSeek V4.1 Flash is far cheaper per token, even at peak hours; Claude Opus 5.5 is built for long-running agentic work; How do DeepSeek V4.1 Flash and Claude Opus 5.5 compare on specs?; How do thinking controls differ on DeepSeek V4.1 Flash and Claude Opus 5.5?; DeepSeek V4.1 Flash defaults to high effort and turns thinking off with none; Claude Opus 5.5 always thinks, at one of five effort levels; Which tool settings do DeepSeek V4.1 Flash and Claude Opus 5.5 refuse?; How does image input differ on DeepSeek V4.1 Flash and Claude Opus 5.5?; How much do DeepSeek V4.1 Flash and Claude Opus 5.5 cost?; When does DeepSeek V4.1 Flash cost twice as much?; What does the same job cost on DeepSeek V4.1 Flash and Claude Opus 5.5?; How does prompt caching change DeepSeek V4.1 Flash and Claude Opus 5.5 bills?; Which benchmark scores exist for DeepSeek V4.1 Flash and Claude Opus 5.5?; Which should you choose: DeepSeek V4.1 Flash or Claude Opus 5.5?; Choose DeepSeek V4.1 Flash for volume, long outputs and visible reasoning; Choose Claude Opus 5.5 for long-running agentic coding and knowledge work; Use DeepSeek V4.1 Flash and Claude Opus 5.5 together to bill most tokens at the lower rate; How were these DeepSeek V4.1 Flash and Claude Opus 5.5 facts checked?; Use DeepSeek V4.1 Flash and Claude Opus 5.5 on ArgoLink with one API key; DeepSeek V4.1 Flash vs Claude Opus 5.5 FAQs; Is DeepSeek V4.1 Flash cheaper than Claude Opus 5.5?; Is DeepSeek V4.1 Flash better than Claude Opus 5.5?; When are DeepSeek V4.1 Flash's peak hours on ArgoLink?; Do DeepSeek V4.1 Flash and Claude Opus 5.5 have the same context window?; Can you turn off thinking on DeepSeek V4.1 Flash or Claude Opus 5.5?; Which is faster, DeepSeek V4.1 Flash or Claude Opus 5.5?

## [Seedance 2.5 on ArgoLink: $0.196/s at 720p, 59% Cheaper Than fal.ai — ArgoLink](https://argolink.io/en/blog/fal-vs-argolink-api-pricing)

Seedance 2.5 costs 59% less on ArgoLink than on fal at 720p without video input: $0.196 vs $0.473 per second, and $0.0874 vs $0.2205 at 480p (October 2026).

Published: 2026-10-07; modified: 2026-10-07

Topics: TL;DR; How much does Seedance 2.5 cost per second on fal and ArgoLink?; What does a Seedance 2.5 clip cost on fal and ArgoLink?; How do fal and ArgoLink bill Seedance 2.5?; fal: tokens at twice the BytePlus rate; fal's US-hosted Seedance 2.5 endpoint: a higher token rate; fal's Seedance 2.5 draft mode: a 480p preview finished at 1080p; ArgoLink: one price per second for each resolution; Failed Seedance 2.5 requests: not billed on fal or ArgoLink; How many Seedance 2.5 requests can run at the same time on fal and ArgoLink?; What changes in your code when you move Seedance 2.5 from fal to ArgoLink?; Which should you choose for Seedance 2.5: fal or ArgoLink?; How were the fal and ArgoLink Seedance 2.5 prices checked?

## [Gemini 4 Argon vs Claude Opus 5.5: Specs and Pricing — ArgoLink](https://argolink.io/en/blog/gemini-4-argon-vs-claude-opus-5-5)

Gemini 4 Argon costs $0.60/$3.00 per 1M tokens on ArgoLink vs $1.40/$7.00 for Claude Opus 5.5. Limits, effort levels, image input and costs compared.

Published: 2026-11-08; modified: 2026-11-08

Topics: TL;DR: Gemini 4 Argon costs less per token, and Claude Opus 5.5 allows longer outputs on ArgoLink; How do Gemini 4 Argon and Claude Opus 5.5 compare on specs?; How do thinking and effort controls differ on Gemini 4 Argon and Claude Opus 5.5?; Gemini 4 Argon has three thinking levels and Claude Opus 5.5 has five effort levels; Gemini 4 Argon and Claude Opus 5.5 always think and bill thinking as output; Output caps on Gemini 4 Argon and Claude Opus 5.5 include thinking tokens; How does image input differ on Gemini 4 Argon and Claude Opus 5.5?; How much do Gemini 4 Argon and Claude Opus 5.5 cost?; What does the same request cost on Gemini 4 Argon and Claude Opus 5.5?; How does prompt caching change the Gemini 4 Argon and Claude Opus 5.5 bill?; Which should you use: Gemini 4 Argon or Claude Opus 5.5?; Choose Gemini 4 Argon for a lower bill on text and images; Choose Claude Opus 5.5 for longer outputs on ArgoLink and finer effort control; Choose Google or Anthropic directly to buy at the list price; How were these Gemini 4 Argon and Claude Opus 5.5 facts checked?; Run Gemini 4 Argon and Claude Opus 5.5 on ArgoLink with one API key; Gemini 4 Argon vs Claude Opus 5.5 FAQs; Is Gemini 4 Argon cheaper than Claude Opus 5.5?; Which is better for coding, Gemini 4 Argon or Claude Opus 5.5?; Which has the larger output limit, Gemini 4 Argon or Claude Opus 5.5?; Do Gemini 4 Argon and Claude Opus 5.5 have the same context window?; Can you turn off thinking on Gemini 4 Argon or Claude Opus 5.5?

## [GPT-6.1 Sol API Pricing: 4 Providers Compared (October 2026) — ArgoLink](https://argolink.io/en/blog/gpt-6-1-sol-api-pricing)

GPT-6.1 Sol costs $0.46 per 1M input tokens and $2.30 per 1M output tokens on ArgoLink, 77% below OpenAI and 23% below Kie.ai (October 2026).

Published: 2026-10-25; modified: 2026-10-25

Topics: TL;DR; How much does GPT-6.1 Sol cost per million tokens on each provider?; How much cheaper is GPT-6.1 Sol on ArgoLink than on other providers?; Where does each GPT-6.1 Sol price come from?; OpenAI: the official GPT-6.1 Sol list price; OpenRouter: OpenAI's GPT-6.1 Sol price plus a credit fee; Kie.ai: GPT-6.1 Sol priced in credits, below OpenAI's list price; ArgoLink: one discount on every GPT-6.1 Sol rate; What does a GPT-6.1 Sol job cost on each provider?; How much do GPT-6.1 Sol prompts over 272K tokens cost?; How much does prompt caching save on GPT-6.1 Sol?; How are GPT-6.1 Sol reasoning tokens billed?; How does GPT-6.1 Sol's price compare with GPT-6 Astra and GPT-6 Sol?; Which GPT-6.1 Sol provider should you choose?; How were these GPT-6.1 Sol prices checked?

## [GPT-6.1 Terra vs Claude Opus 5.5: Cost and Speed — ArgoLink](https://argolink.io/en/blog/gpt-6-1-terra-vs-claude-opus-5-5)

GPT-6.1 Terra costs $0.23/$1.15 per 1M tokens on ArgoLink and Claude Opus 5.5 $1.40/$7.00, 6.1 times as much. Specs, speed and cost per task compared.

Published: 2026-11-08; modified: 2026-11-10

Topics: TL;DR: GPT-6.1 Terra is far cheaper per token; Claude Opus 5.5 is built for long-running agentic work; How do GPT-6.1 Terra and Claude Opus 5.5 compare on specs?; Which is faster, GPT-6.1 Terra or Claude Opus 5.5?; GPT-6.1 Terra can turn reasoning off; Claude Opus 5.5 keeps thinking on; GPT-6.1 Terra and Claude Opus 5.5 both bill reasoning as output tokens; How much do GPT-6.1 Terra and Claude Opus 5.5 cost per token?; Long GPT-6.1 Terra prompts cost more per token; long Claude Opus 5.5 prompts do not; GPT-6.1 Terra and Claude Opus 5.5 both bill cache reads at 5% of the input rate; What do GPT-6.1 Terra and Claude Opus 5.5 cost for real tasks?; When does Claude Opus 5.5 cost less per task than GPT-6.1 Terra?; Which should you use: GPT-6.1 Terra or Claude Opus 5.5?; Choose GPT-6.1 Terra for high-volume, visual and latency-sensitive work; Choose Claude Opus 5.5 for long-running agentic coding and knowledge work; Use GPT-6.1 Terra and Claude Opus 5.5 together to bill most tokens at the lower rate; Look at GPT-6.1 Sol or Claude Sonnet 5.5 for a middle ground; How were these GPT-6.1 Terra and Claude Opus 5.5 facts checked?; Run GPT-6.1 Terra and Claude Opus 5.5 on ArgoLink with one API key; GPT-6.1 Terra vs Claude Opus 5.5 FAQs; Is GPT-6.1 Terra cheaper than Claude Opus 5.5?; Is GPT-6.1 Terra better than Claude Opus 5.5?; Which is better for coding, GPT-6.1 Terra or Claude Opus 5.5?; Can I use GPT-6.1 Terra and Claude Opus 5.5 with one API key?

## [GPT-6.2 Astra API Pricing: 4 Providers Compared — ArgoLink](https://argolink.io/en/blog/gpt-6-2-astra-api-pricing)

GPT-6.2 Astra costs $2.00 per 1M input tokens and $10.00 per 1M output tokens on ArgoLink, 75% below OpenAI, OpenRouter and Vercel AI Gateway.

Published: 2026-11-18; modified: 2026-11-18

Topics: TL;DR; How much does GPT-6.2 Astra cost per million tokens on each provider?; How much cheaper is GPT-6.2 Astra than GPT-6 Astra?; How much cheaper is GPT-6.2 Astra on ArgoLink than on other providers?; Where does each GPT-6.2 Astra price come from?; OpenAI: the official GPT-6.2 Astra list price; OpenRouter: OpenAI's GPT-6.2 Astra price plus a credit fee; Vercel AI Gateway: OpenAI's GPT-6.2 Astra price with no markup; ArgoLink: one discount on every GPT-6.2 Astra rate; What does a GPT-6.2 Astra job cost on each provider?; How much do GPT-6.2 Astra prompts over 272K tokens cost?; How much does prompt caching save on GPT-6.2 Astra?; How are GPT-6.2 Astra reasoning tokens billed?; How does GPT-6.2 Astra's price compare with GPT-6.2 Sol?; Which GPT-6.2 Astra provider should you choose?; How were these GPT-6.2 Astra prices checked?

## [GPT-6.2 Astra vs Claude Opus 5.5: Specs and Pricing — ArgoLink](https://argolink.io/en/blog/gpt-6-2-astra-vs-claude-opus-5-5)

GPT-6.2 Astra has no release or price yet. On ArgoLink, GPT-6 Astra costs $2.30/$11.50 per 1M tokens and Claude Opus 5.5 $1.40/$7.00. Specs and limits compared.

Published: 2026-11-08; modified: 2026-11-10

Topics: TL;DR: GPT-6.2 Astra is not out, and Claude Opus 5.5 costs less per token than GPT-6 Astra; What is known about GPT-6.2 Astra?; How do GPT-6.2 Astra, GPT-6 Astra and Claude Opus 5.5 compare?; How do reasoning and effort work on GPT-6 Astra and Claude Opus 5.5?; GPT-6 Astra and Claude Opus 5.5 both offer five effort levels and no off switch; GPT-6 Astra and Claude Opus 5.5 bill reasoning as output tokens; How much do GPT-6 Astra and Claude Opus 5.5 cost?; Long GPT-6 Astra prompts cost more per token; long Claude Opus 5.5 prompts do not; What do GPT-6 Astra and Claude Opus 5.5 cost for a real request?; Does a lower per-token price mean Claude Opus 5.5 costs less per task?; Which should you use: GPT-6 Astra, Claude Opus 5.5 or GPT-6.2 Astra?; Choose Claude Opus 5.5 for agentic coding, long prompts and a lower price; Choose GPT-6 Astra for work built on OpenAI's API; Wait for GPT-6.2 Astra only if nothing forces a choice now; Choose Claude Sonnet 5.5 or GPT-6.1 Sol when price matters more than top capability; How were these GPT-6.2 Astra, GPT-6 Astra and Claude Opus 5.5 facts checked?; Run GPT-6 Astra and Claude Opus 5.5 on ArgoLink with one API key; Frequently asked questions: is GPT-6.2 Astra better or cheaper than Claude Opus 5.5?; Is GPT-6.2 Astra released?; Is GPT-6.2 Astra better than Claude Opus 5.5?; Is GPT-6.2 Astra cheaper than Claude Opus 5.5?; Which is better for coding, GPT-6 Astra or Claude Opus 5.5?; Why did OpenAI skip GPT-6.1 Astra?; Can I use GPT-6.2 Astra through ArgoLink?

## [GPT-6.2 Release Date: What We Know About GPT-6.2 Astra — ArgoLink](https://argolink.io/en/blog/gpt-6-2-release-date)

OpenAI has not announced GPT-6.2 or a release date. The name gpt-6.2-astra has shown up in Codex usage data and on Google Cloud. What is confirmed so far.

Published: 2026-11-06; modified: 2026-11-16

Topics: TL;DR; Has OpenAI announced GPT-6.2?; When will GPT-6.2 be released?; The Information's GPT-6.2 report: as soon as November 6; The November 12 expectation for GPT-6.2; Has OpenAI delayed GPT-6.2?; Why is there no GPT-6.1 Astra before GPT-6.2?; Where has GPT-6.2 Astra been spotted?; GPT-6.2 Astra in Codex usage analytics; GPT-6.2 Astra and GPT-6.2 Sol on Google Cloud; GPT-6.2 Astra in an image of a Codex prompt; GPT-6.2 Astra and GPT-6.2 Sol on an API reseller's price cards; What is GPT-6.2 Sol?; How much will GPT-6.2 cost?; Which GPT-6 model should you use until GPT-6.2 is out?; How were these GPT-6.2 facts checked?

## [GPT-6.2 Sol API Pricing: 4 Providers Compared — ArgoLink](https://argolink.io/en/blog/gpt-6-2-sol-api-pricing)

GPT-6.2 Sol costs $0.50 per 1M input tokens and $2.50 per 1M output tokens on ArgoLink, 75% below OpenAI, OpenRouter and Vercel AI Gateway.

Published: 2026-11-18; modified: 2026-11-18

Topics: TL;DR; How much does GPT-6.2 Sol cost per million tokens on each provider?; How much cheaper is GPT-6.2 Sol on ArgoLink than on other providers?; Where does each GPT-6.2 Sol price come from?; OpenAI: the official GPT-6.2 Sol list price; OpenRouter: OpenAI's GPT-6.2 Sol price plus a credit fee; Vercel AI Gateway: OpenAI's GPT-6.2 Sol price with no markup; ArgoLink: one discount on every GPT-6.2 Sol rate; What does a GPT-6.2 Sol job cost on each provider?; How much do GPT-6.2 Sol prompts over 272K tokens cost?; How much does prompt caching save on GPT-6.2 Sol?; How are GPT-6.2 Sol reasoning tokens billed?; How does GPT-6.2 Sol's price compare with GPT-6.2 Astra and GPT-6 Astra?; Which GPT-6.2 Sol provider should you choose?; How were these GPT-6.2 Sol prices checked?

## [GPT-6 Astra API Pricing: 4 Providers Compared (October 2026) — ArgoLink](https://argolink.io/en/blog/gpt-6-astra-api-pricing)

GPT-6 Astra costs $2.30 per 1M input tokens and $11.50 per 1M output tokens on ArgoLink, 77% below OpenAI and 18% below Kie.ai (October 2026).

Published: 2026-10-25; modified: 2026-10-25

Topics: TL;DR; How much does GPT-6 Astra cost per million tokens on each provider?; How much cheaper is GPT-6 Astra on ArgoLink than on other providers?; Where does each GPT-6 Astra price come from?; OpenAI: the official GPT-6 Astra list price; OpenRouter: OpenAI's GPT-6 Astra price plus a credit fee; Kie.ai: GPT-6 Astra priced in credits, below OpenAI's list price; ArgoLink: one discount on every GPT-6 Astra rate; What does a GPT-6 Astra job cost on each provider?; How much do GPT-6 Astra prompts over 272K tokens cost?; How much does prompt caching save on GPT-6 Astra?; How are GPT-6 Astra reasoning tokens billed?; How does GPT-6 Astra's price compare with GPT-6.1 Sol and GPT-6 Sol?; Which GPT-6 Astra provider should you choose?; How were these GPT-6 Astra prices checked?

## [GPT-6 Astra Cost: API Pricing and How to Cut Your Bill — ArgoLink](https://argolink.io/en/blog/gpt-6-astra-cost)

GPT-6 Astra costs $10.00/$50.00 per 1M tokens at OpenAI's list price and $2.30/$11.50 on ArgoLink. Monthly bills for real workloads, and six ways to cut spend.

Published: 2026-10-27; modified: 2026-10-27

Topics: TL;DR; How much does GPT-6 Astra cost per million tokens?; How much does GPT-6 Astra cost per month?; Why is a GPT-6 Astra bill higher than the visible text suggests?; GPT-6 Astra reasoning tokens are billed as output tokens; GPT-6 Astra prompts over 272K tokens raise the rates of the whole request; GPT-6 Astra cache writes cost 1.25 times the input rate; How do you cut GPT-6 Astra spend?; Pay ArgoLink's GPT-6 Astra price, 77% below OpenAI's list price; Read repeated GPT-6 Astra context from the cache; Keep each GPT-6 Astra prompt under 272K tokens; Lower GPT-6 Astra's reasoning effort; Cap GPT-6 Astra output with max_output_tokens; Send simpler steps to GPT-6.1 Sol; How far can a GPT-6 Astra bill fall?; How were these GPT-6 Astra costs worked out?

## [GPT API Pricing: 4 Providers Compared (October 2026) — ArgoLink](https://argolink.io/en/blog/gpt-api-pricing)

GPT-6 Astra costs $2.30 per 1M input tokens on ArgoLink, 77% below OpenAI and 18% below Kie; GPT-6.1 Sol costs $0.46, 23% below Kie (October 2026).

Published: 2026-10-24; modified: 2026-10-24

Topics: TL;DR; How much does each GPT model cost on OpenAI, OpenRouter, Kie and ArgoLink?; How much cheaper is ArgoLink on each GPT model?; How much does GPT-6 Astra cost on each provider?; How much does GPT-6.1 Sol cost on each provider?; How much does GPT-6 Sol cost on each provider?; How much does GPT-5.5 cost on each provider?; How much does GPT-5.6 Sol cost on each provider?; How much does GPT-5.6 Terra cost on each provider?; Where does each GPT price come from?; OpenAI: the official GPT list price per million tokens; OpenRouter: OpenAI's GPT price plus a credit fee; Kie.ai: GPT prices in credits, below the price Kie lists as official; ArgoLink: one discount on every GPT rate; What does a GPT workload cost on each provider?; Which GPT API provider should you choose?; How were these GPT prices checked?

## [GPT Image 2.5 Sunburst API Pricing: 7 Providers (October 2026) — ArgoLink](https://argolink.io/en/blog/gpt-image-2-5-sunburst-api-pricing)

A high-quality 1K GPT Image 2.5 Sunburst image is $0.015 on ArgoLink, 72% below OpenAI's $0.0527 and 68%–88% below EvoLink, fal, OpenRouter, WaveSpeed and Replicate.

Published: 2026-10-10; modified: 2026-10-10

Topics: TL;DR; How much does a GPT Image 2.5 Sunburst image cost on each provider?; How much cheaper is GPT Image 2.5 Sunburst on ArgoLink than on other providers?; What does a default GPT Image 2.5 Sunburst request cost?; How is GPT Image 2.5 Sunburst billed: per token or per image?; What does a GPT Image 2.5 Sunburst edit with reference images cost?; Where does each GPT Image 2.5 Sunburst price come from?; OpenAI: the official GPT Image 2.5 Sunburst token rates; OpenRouter: OpenAI's GPT Image 2.5 Sunburst token rates; fal: OpenAI's GPT Image 2.5 Sunburst token rates, high quality by default; EvoLink: just below OpenAI's GPT Image 2.5 Sunburst token rate; WaveSpeed: a GPT Image 2.5 Sunburst price per quality tier and resolution; Replicate: a GPT Image 2.5 Sunburst price per quality tier; ArgoLink: one GPT Image 2.5 Sunburst price per image; What do 1,000 GPT Image 2.5 Sunburst images cost on each provider?; Which GPT Image 2.5 Sunburst provider should you choose?; How were these GPT Image 2.5 Sunburst prices checked?

## [GPT Image 2.6 API Pricing: 8 Providers Compared — ArgoLink](https://argolink.io/en/blog/gpt-image-2-6-api-pricing)

GPT Image 2.6 costs $0.015 per 2K image on ArgoLink at every quality, 79% below OpenAI's $0.07041 for a high-quality 1440x1440 image and 72% below at 1024x1024.

Published: 2026-11-08; modified: 2026-11-08

Topics: TL;DR; How much does a high-quality GPT Image 2.6 image cost on each provider?; How much cheaper is GPT Image 2.6 on ArgoLink than on other providers?; Does quality change the GPT Image 2.6 price?; What does a default GPT Image 2.6 request cost?; How is GPT Image 2.6 billed: per token or per image?; What do 1,000 GPT Image 2.6 images cost on each provider?; Where does each GPT Image 2.6 price come from?; OpenAI: the official GPT Image 2.6 price, billed by output tokens; OpenRouter: OpenAI's GPT Image 2.6 token rates plus a credit fee; fal: OpenAI's GPT Image 2.6 token rates, high quality by default; Kie.ai: a lower GPT Image 2.6 token rate than OpenAI's; CometAPI: GPT Image 2.6 token rates below OpenAI's; WaveSpeed: a GPT Image 2.6 price per quality and resolution; Replicate: one GPT Image 2.6 price per quality, at any size; ArgoLink: one GPT Image 2.6 price per image up to 2K, tokens below OpenAI's rate at 4K; Which GPT Image 2.6 provider should you choose?; How were these GPT Image 2.6 prices checked?

## [GPT Image 2 API Pricing: 7 Providers Compared — ArgoLink](https://argolink.io/en/blog/gpt-image-2-api-pricing)

GPT Image 2 costs $0.015 per 2K image on ArgoLink at every quality, 95% below OpenAI's $0.28158 for a high-quality 1440x1440 image.

Published: 2026-10-28; modified: 2026-10-28

Topics: TL;DR; How much does a high-quality GPT Image 2 image cost on each provider?; How much does a medium-quality GPT Image 2 image cost?; How much cheaper is GPT Image 2 on ArgoLink than on other providers?; Where does each GPT Image 2 price come from?; OpenAI: the official GPT Image 2 price, billed by output tokens; OpenRouter: OpenAI's token rates plus a credit fee; fal: OpenAI's token rates, high quality by default; Replicate: one price per quality, at any size; WaveSpeed: a price per quality and resolution; Kie.ai: one price per size, priced in credits; ArgoLink: one price per size, at every quality; What do 1,000 GPT Image 2 images cost on each provider?; How is GPT Image 2 billed: by tokens or by image?; Which GPT Image 2 provider should you choose?; How were these GPT Image 2 prices checked?

## [Grok Imagine Image API: Aspect Ratios, Sizes and Prices (2026) — ArgoLink](https://argolink.io/en/blog/grok-imagine-image-api)

Grok Imagine Image 2.0 takes 15 aspect ratios plus auto, 2:1 included (1408x704 at 1k). Per image: xAI $0.04 to $0.08, ArgoLink $0.015 at every resolution.

Published: 2026-10-09; modified: 2026-10-09

Topics: TL;DR; Which Grok Imagine image model should you call?; Does Grok Imagine accept a 2:1 aspect ratio?; What pixel size does each Grok Imagine Image 2.0 aspect ratio return?; How long does a Grok Imagine image take to generate?; How do you generate a Grok Imagine image with the API?; How do you edit an image with Grok Imagine reference images?; How much does a Grok Imagine image cost on each provider?; xAI: the official Grok Imagine prices; fal, OpenRouter and Atlas Cloud: xAI's Grok Imagine prices; Replicate: one Grok Imagine Image 2.0 price for every tier; WaveSpeed: above xAI on two Grok Imagine models; Kie.ai: one Grok Imagine Image 2.0 price, tier not stated; ArgoLink: one Grok Imagine price per returned image; What does a Grok Imagine edit with three reference images cost?; What errors does the Grok Imagine API return on ArgoLink?; Grok Imagine returns 422 for an aspect ratio outside the list; Grok Imagine returns 400 for n above 10; Grok Imagine returns 400 for a fourth reference image; Grok Imagine returns 400 for response_format png; Which Grok Imagine model and provider should you choose?; How were these Grok Imagine facts checked?

## [How to Use the Seedance 2.5 API: Python, cURL and Node.js (2026) — ArgoLink](https://argolink.io/en/blog/how-to-use-seedance-2-5-api)

Seedance 2.5 is one async job on ArgoLink: POST /v1/videos/generations, poll the request_id, fetch the MP4. Code in Python, cURL and Node.js, from $0.0874 a second.

Published: 2026-10-27; modified: 2026-10-27

Topics: TL;DR; What do you need before calling the Seedance 2.5 API?; How do you generate a Seedance 2.5 video with cURL?; Step 1: Submit the Seedance 2.5 job; Step 2: Poll the Seedance 2.5 job until it finishes; Step 3: Download the Seedance 2.5 video; How do you call the Seedance 2.5 API from Python?; How do you call the Seedance 2.5 API from Node.js?; Which Seedance 2.5 parameters can you send?; Which Seedance 2.5 mode fits your input?; How do you turn an image into a Seedance 2.5 video?; First frame: animate one image with Seedance 2.5; First and last frames: let Seedance 2.5 fill the middle; How do you use reference images, video and audio with Seedance 2.5?; How do you edit or extend a video with Seedance 2.5?; Edit: rewrite a video with Seedance 2.5; Extend: continue a video with Seedance 2.5; How do you preview a Seedance 2.5 video in draft mode?; Step 1: Render a Seedance 2.5 draft; Step 2: Render the Seedance 2.5 draft at 1080p; How do you render a Seedance 2.5 draft at 4K?; How do you send a local file to Seedance 2.5?; How much does Seedance 2.5 cost per second on ArgoLink?; How long does a Seedance 2.5 video take to generate?; What goes wrong with Seedance 2.5 requests, and how do you fix it?; content_policy_violation: Seedance 2.5 content review refused the job; 402: the balance is below the Seedance 2.5 job's maximum price; generation_failed: Seedance 2.5 returned no result; capacity_unavailable: Seedance 2.5 is at capacity; copyright_violation: the Seedance 2.5 result matched protected material; 400: a Seedance 2.5 field has a value the model does not take; invalid_input: a Seedance 2.5 reference image is too small, too large or too narrow; 400: the Seedance 2.5 request was blocked by content moderation; 429: too many Seedance 2.5 requests in one minute; invalid_input: a Seedance 2.5 reference could not be downloaded; invalid_input: a Seedance 2.5 reference video or audio file is outside the limits; 400: the Seedance 2.5 prompt names an asset the request does not carry; How was this Seedance 2.5 guide checked?

## [Kimi K3.1 Pro vs Claude Opus 5.5: Specs and Prices Compared — ArgoLink](https://argolink.io/en/blog/kimi-k3-1-pro-vs-claude-opus-5-5)

Kimi K3.1 Pro costs $1.20/$6.00 per 1M tokens on ArgoLink vs $1.40/$7.00 for Claude Opus 5.5. Limits, effort levels, image input and list prices compared.

Published: 2026-11-08; modified: 2026-11-10

Topics: TL;DR; How do Kimi K3.1 Pro and Claude Opus 5.5 compare on specs?; How do reasoning controls differ on Kimi K3.1 Pro and Claude Opus 5.5?; Kimi K3.1 Pro defaults to max, its heaviest effort level; Claude Opus 5.5 defaults to medium and offers five effort levels; Which request settings do Kimi K3.1 Pro and Claude Opus 5.5 refuse?; How does image input differ on Kimi K3.1 Pro and Claude Opus 5.5?; How much do Kimi K3.1 Pro and Claude Opus 5.5 cost?; What does the same job cost on Kimi K3.1 Pro and Claude Opus 5.5?; How much does Kimi K3.1 Pro Highspeed cost?; Which should you choose: Kimi K3.1 Pro or Claude Opus 5.5?; How were these Kimi K3.1 Pro and Claude Opus 5.5 facts checked?; Use Kimi K3.1 Pro and Claude Opus 5.5 on ArgoLink with one API key; Kimi K3.1 Pro vs Claude Opus 5.5 FAQs; Is Kimi K3.1 Pro cheaper than Claude Opus 5.5?; What are the context windows of Kimi K3.1 Pro and Claude Opus 5.5?; Can you turn off thinking on Kimi K3.1 Pro or Claude Opus 5.5?; Can Kimi K3.1 Pro or Claude Opus 5.5 read images from a URL?; Is Kimi K3.1 Pro open-weight?; What is Kimi K3.1 Pro Highspeed?; Can I use Kimi K3.1 Pro and Claude Opus 5.5 with one API key?

## [Kling 4.0 API Pricing: 7 Providers Compared — ArgoLink](https://argolink.io/en/blog/kling-4-0-api-pricing)

Kling 4.0 costs $0.1256 per second at 720p and $0.188 at 1080p on ArgoLink without video input, 20% below Kling AI's list price and below five other API providers.

Published: 2026-11-08; modified: 2026-11-08

Topics: TL;DR; How much does Kling 4.0 cost per second on each provider?; How much does Kling 4.0 cost per second with a reference video?; How does a reference video change the Kling 4.0 bill?; Where does each Kling 4.0 price come from?; Kling AI: the official Kling 4.0 list price, sold in prepaid units; fal: Kling AI's list price on both Kling 4.0 endpoints; Replicate: Kling AI's list price for Kling 4.0; WaveSpeed: Kling AI's list price for Kling 4.0; EvoLink: Kling AI's list price for Kling 4.0; Kie.ai: Kling 4.0 priced in credits; ArgoLink: one discount on every Kling 4.0 rate; What does a Kling 4.0 clip cost on each provider?; Which Kling 4.0 provider should you choose?; How were these Kling 4.0 prices checked?

## [Kling 4.0 vs Seedance 2.5: Specs and Pricing — ArgoLink](https://argolink.io/en/blog/kling-4-0-vs-seedance-2-5)

Kling 4.0 costs $0.1256 a second at 720p on ArgoLink, 36% less than Seedance 2.5 at $0.196, without video input; at 1080p, $0.188 vs $0.483.

Published: 2026-11-08; modified: 2026-11-08

Topics: TL;DR; How do Kling 4.0 and Seedance 2.5 compare on specs?; Which request types does ArgoLink offer for Kling 4.0 and Seedance 2.5?; Kling 4.0: text-to-video and reference requests; Seedance 2.5: six request types and a draft mode; How do Kling 4.0 and Seedance 2.5 handle sound?; Which languages do Kling 4.0 and Seedance 2.5 name?; How much do Kling 4.0 and Seedance 2.5 cost per second?; What does a Kling 4.0 or Seedance 2.5 clip cost?; How does a reference video change the Kling 4.0 and Seedance 2.5 bill?; Kling 4.0 bills at least twice the output seconds; Seedance 2.5 adds the reference video's seconds to the output; What does a 720p job with a reference video cost on ArgoLink?; Where can you run Kling 4.0 and Seedance 2.5?; Kling 4.0 on Kuaishou's Kling API; Seedance 2.5 on BytePlus ModelArk; Kling 4.0 and Seedance 2.5 on ArgoLink; Which should you use: Kling 4.0 or Seedance 2.5?; How were these Kling 4.0 and Seedance 2.5 facts checked?

## [MiniMax H3 API Pricing: 8 Providers Compared (October 2026) — ArgoLink](https://argolink.io/en/blog/minimax-h3-api-pricing)

MiniMax H3 costs $0.039 per second at 768p and $0.064 at 2K on ArgoLink, 51% below MiniMax. We compare 8 providers per second and per clip.

Published: 2026-10-10; modified: 2026-10-25

Topics: TL;DR; How much does MiniMax H3 cost per second on each provider?; How much cheaper is MiniMax H3 on ArgoLink than on other providers?; Where does each MiniMax H3 price come from?; MiniMax: the official MiniMax H3 price on the pay-as-you-go API; OpenRouter: MiniMax's 2K MiniMax H3 price plus a credit fee; Replicate: MiniMax's MiniMax H3 rates per second; Atlas Cloud: a MiniMax H3 price quoted per run; EvoLink: just below MiniMax's MiniMax H3 price; fal: MiniMax H3 below MiniMax's price at 768p and equal at 2K; WaveSpeed: the highest MiniMax H3 price in this comparison; ArgoLink: one MiniMax H3 discount at both resolutions; What does a MiniMax H3 video cost on each provider?; How are MiniMax H3 reference images, videos and audio billed?; Which MiniMax H3 provider should you choose?; How were these MiniMax H3 prices checked?

## [Nano Banana 2.1 API Pricing: 8 Providers Compared (October 2026) — ArgoLink](https://argolink.io/en/blog/nano-banana-2-1-api-pricing)

At 2K, Nano Banana 2.1 costs $0.02 per image on ArgoLink, 60% below Google's $0.0504 and 33% to 67% below Kie.ai, WaveSpeed, fal, Atlas Cloud and Higgsfield.

Published: 2026-10-09; modified: 2026-10-09

Topics: TL;DR; How much does Nano Banana 2.1 cost per image on each provider?; How much cheaper is Nano Banana 2.1 on ArgoLink than on other providers?; Where does each Nano Banana 2.1 price come from?; Google: the official Nano Banana 2.1 price on the Gemini API; OpenRouter: Google's Nano Banana 2.1 token rates; fal: Nano Banana 2.1 billed by token at fal's own rates; Kie.ai: Nano Banana 2.1 priced in credits; WaveSpeed: Nano Banana 2.1 10% below its own price list; Atlas Cloud: Nano Banana 2.1 20% below its own price list; Higgsfield: Nano Banana 2.1 for credits from a monthly plan; ArgoLink: one Nano Banana 2.1 price for 1K and 2K; What do 1,000 Nano Banana 2.1 images cost on each provider?; How is Nano Banana 2.1 billed: per token or per image?; What do the advertised Nano Banana 2.1 discounts compare against?; Which Nano Banana 2.1 provider should you choose?; How were these Nano Banana 2.1 prices checked?

## [Nano Banana 2 API Pricing: 10 Providers Compared — ArgoLink](https://argolink.io/en/blog/nano-banana-2-api-pricing)

Nano Banana 2 costs $0.02 per 1K image on ArgoLink, 70% below Google's $0.067 and 50% to 75% below eight other API providers.

Published: 2026-10-28; modified: 2026-10-28

Topics: TL;DR; How much does Nano Banana 2 cost per image on each provider?; How much cheaper is Nano Banana 2 on ArgoLink than on other providers?; Where does each Nano Banana 2 price come from?; Google: the official Nano Banana 2 price, billed by output tokens; OpenRouter: Google's token rate plus a credit fee; Vercel AI Gateway: Google's price for each image size; Replicate: Google's price per output image; Kie.ai: Nano Banana 2 priced in credits; PiAPI: one price per image at each size; WaveSpeed: a price per run, by resolution; fal: a 1K price with 2K and 4K multipliers; Atlas Cloud: a price per run; ArgoLink: one price for 1K and 2K; What do 1,000 Nano Banana 2 images cost on each provider?; How is Nano Banana 2 billed: by tokens or by image?; Which Nano Banana model should you use on ArgoLink?; Which Nano Banana 2 provider should you choose?; How were these Nano Banana 2 prices checked?

## [Nano Banana Pro API Pricing: 8 Providers Compared (October 2026) — ArgoLink](https://argolink.io/en/blog/nano-banana-pro-api-pricing)

At 2K, Nano Banana Pro costs $0.03 per image on ArgoLink, 78% below Google's $0.134 and 50% to 80% below Higgsfield, Kie.ai, WaveSpeed, Atlas Cloud and fal.

Published: 2026-10-09; modified: 2026-10-09

Topics: TL;DR; How much does Nano Banana Pro cost per image on each provider?; How much cheaper is Nano Banana Pro on ArgoLink than on other providers?; Where does each Nano Banana Pro price come from?; Google: the official Nano Banana Pro price on the Gemini API; OpenRouter: Google's Nano Banana Pro token rates; fal: a flat Nano Banana Pro price, doubled at 4K; Kie.ai: Nano Banana Pro priced in credits; WaveSpeed: Nano Banana Pro 10% below its own price list; Atlas Cloud: a Nano Banana Pro price quoted per run; Higgsfield: Nano Banana Pro for credits from a monthly plan; ArgoLink: one Nano Banana Pro price at every resolution; What do 1,000 Nano Banana Pro images cost on each provider?; How is Nano Banana Pro billed: per token or per image?; Which Nano Banana Pro provider should you choose?; How were these Nano Banana Pro prices checked?

## [Seedance 2.0 API Pricing: 8 Providers Compared — ArgoLink](https://argolink.io/en/blog/seedance-2-0-api-pricing)

Seedance 2.0 on ArgoLink costs $0.129 per second at 720p, 15% below BytePlus and 28% to 57% below Replicate, Kie.ai, WaveSpeed, Higgsfield and fal.

Published: 2026-10-28; modified: 2026-10-28

Topics: TL;DR; How much does Seedance 2.0 cost per second on each provider?; How much cheaper is Seedance 2.0 on ArgoLink than on other providers?; Where does each Seedance 2.0 price come from?; BytePlus ModelArk: the official Seedance 2.0 price; OpenRouter: the BytePlus rate plus a credit fee; Replicate: a price per second of output video; Kie.ai: Seedance 2.0 priced in credits; WaveSpeed: a price per second by resolution; Higgsfield: twice the BytePlus token rate; fal: twice the BytePlus token rate; ArgoLink: one price per second, below BytePlus; What does a Seedance 2.0 clip cost on each provider?; How is Seedance 2.0 billed: by tokens or by seconds?; Which Seedance 2.0 model should you use: 2.0, Fast or Mini?; Which Seedance 2.0 provider should you choose?; How were these Seedance 2.0 prices checked?

## [Seedance 2.0 Fast API Pricing: 6 Providers Compared — ArgoLink](https://argolink.io/en/blog/seedance-2-0-fast-api-pricing)

Seedance 2.0 Fast on ArgoLink costs $0.103 per second at 720p, 15% below BytePlus and 17% to 57% below Kie.ai, Replicate, WaveSpeed and fal, without video input.

Published: 2026-10-28; modified: 2026-10-28

Topics: TL;DR; How much does Seedance 2.0 Fast cost per second on each provider?; Where does each Seedance 2.0 Fast price come from?; BytePlus ModelArk: the official Seedance 2.0 Fast price; Kie.ai: Seedance 2.0 Fast priced in credits; Replicate: a price per second of output video; WaveSpeed: a price per second by resolution; fal: twice the BytePlus token rate; ArgoLink: one price per second, below BytePlus; What does a Seedance 2.0 Fast clip cost on each provider?; How is Seedance 2.0 Fast billed: by tokens or by seconds?; How does Seedance 2.0 Fast compare with Seedance 2.0 and Mini?; Which Seedance 2.0 Fast provider should you choose?; How were these Seedance 2.0 Fast prices checked?

## [Seedance 2.0 Mini API Pricing: 6 Providers Compared — ArgoLink](https://argolink.io/en/blog/seedance-2-0-mini-api-pricing)

Seedance 2.0 Mini on ArgoLink costs $0.0643 per second at 720p, 15% below BytePlus and 29% to 58% below Replicate, WaveSpeed and fal, without video input.

Published: 2026-10-28; modified: 2026-10-28

Topics: TL;DR; How much does Seedance 2.0 Mini cost per second on each provider?; Where does each Seedance 2.0 Mini price come from?; BytePlus ModelArk: the official Seedance 2.0 Mini price; OpenRouter: the BytePlus rate plus a credit fee; Replicate: a price per second of output video; WaveSpeed: a price per second by resolution; fal: about twice the BytePlus price; ArgoLink: one price per second, below BytePlus; What does a Seedance 2.0 Mini clip cost on each provider?; How is Seedance 2.0 Mini billed: by tokens or by seconds?; How does Seedance 2.0 Mini compare with Seedance 2.0 and Fast?; Which Seedance 2.0 Mini provider should you choose?; How were these Seedance 2.0 Mini prices checked?

## [Seedance 2.5 API Discounts vs the Official Price — ArgoLink](https://argolink.io/en/blog/seedance-2-5-api-discounts-checked)

At 720p, APIMart's "20% off" Seedance 2.5 is 6.5% below BytePlus's official price, and EvoLink, Atlas Cloud and Kie are 28% to 36% above it. ArgoLink is 15% below.

Published: 2026-10-30; modified: 2026-10-30

Topics: TL;DR; What is the official Seedance 2.5 price?; Does APIMart's "official price" for Seedance 2.5 match BytePlus?; What did APIMart bill for Seedance 2.5 in our test?; What does Kie's Seedance 2.5 discount compare against?; What is Atlas Cloud's Seedance 2.5 discount taken from?; Which Seedance 2.5 requests does EvoLink's lowest price cover?; What does Seedance 2.5 actually cost per second on each provider?; How is ArgoLink's Seedance 2.5 price set against the official price?; How can you check a Seedance 2.5 discount yourself?; How were these Seedance 2.5 prices checked?

## [Seedance 2.5 API Pricing: 6 Providers Compared (October 2026) — ArgoLink](https://argolink.io/en/blog/seedance-2-5-api-pricing)

Seedance 2.5 on ArgoLink costs $0.0874 per second at 480p, 15% below BytePlus and 15% to 60% below OpenRouter, Atlas Cloud, Kie and fal, without video input.

Published: 2026-10-07; modified: 2026-10-07

Topics: TL;DR; How much does Seedance 2.5 cost per second on each provider?; How much cheaper is Seedance 2.5 on ArgoLink than on other providers?; Where does each Seedance 2.5 price come from?; BytePlus ModelArk: the official Seedance 2.5 price; OpenRouter: the BytePlus rate plus a credit fee; Atlas Cloud: a price quoted per run; Kie.ai: Seedance 2.5 priced in credits; fal: twice the BytePlus token rate; ArgoLink: one price per second, below BytePlus; What does a Seedance 2.5 clip cost on each provider?; How is Seedance 2.5 billed: by tokens or by seconds?; What do the advertised Seedance 2.5 discounts compare against?; What limits does BytePlus put on Seedance 2.5?; How many Seedance 2.5 tasks can run at the same time?; Can Seedance 2.5 use reference images of real people?; Which Seedance 2.5 provider should you choose?; How were these Seedance 2.5 prices checked?

## [Seedance 3.0 Release Date: What We Know So Far — ArgoLink](https://argolink.io/en/blog/seedance-3-0-release-date)

ByteDance has not announced Seedance 3.0 or a release date. Seedance 2.5 is still the newest version, at $0.196 a second at 720p on ArgoLink without video input.

Published: 2026-11-09; modified: 2026-11-09

Topics: TL;DR; Has ByteDance announced Seedance 3.0?; When will Seedance 3.0 be released?; Seedance 1.0, Seedance 1.5 pro and Seedance 2.5 came out at FORCE conferences; ArgoLink's estimate: a December FORCE conference is the likeliest stage for Seedance 3.0; The next Seedance version might not be called Seedance 3.0; How long after the announcement will the Seedance 3.0 API arrive?; What will Seedance 3.0 be able to do?; Seedance 1.5 pro, Seedance 2.0 and Seedance 2.5 added sound, references and longer clips; Are the Seedance 3.0 leaks and Seedance 3.0 websites real?; The Seedance 3.0 leak on X cites unnamed sources; A website selling Seedance 3.0 video is not serving a released ByteDance model; How much will Seedance 3.0 cost?; What should you use until Seedance 3.0 is out?; How were these Seedance 3.0 facts checked?

## [Wan 3.0 API Pricing: 7 Providers Compared — ArgoLink](https://argolink.io/en/blog/wan-3-api-pricing)

Wan 3.0 on ArgoLink costs $0.058 per second at 720p without video input: 42% below Alibaba Cloud's Singapore list price and 27% to 42% below five other providers.

Published: 2026-10-30; modified: 2026-10-31

Topics: TL;DR; How much does Wan 3.0 cost per second on each provider?; How much cheaper is Wan 3.0 on ArgoLink than on other providers?; Where does each Wan 3.0 price come from?; Alibaba Cloud: the Wan 3.0 list price in Singapore; fal: Wan 3.0 at one price per second for each resolution; Vercel AI Gateway: Wan 3.0 at the same per-second prices as fal; WaveSpeed: Wan 3.0 priced per run in the playground; OpenRouter: Wan 3.0 per second, plus a fee on credits; Atlas Cloud: Wan 3.0 priced per run in the playground; ArgoLink: Wan 3.0 at one price per second; What does a Wan 3.0 clip cost on each provider?; How is Wan 3.0 billed on each provider?; How far is each Wan 3.0 price below Alibaba Cloud's list price?; Which Wan 3.0 provider should you choose?; How were these Wan 3.0 prices checked?

## [What Is Claude Fable 5.2? Specs, Pricing and What Changed — ArgoLink](https://argolink.io/en/blog/what-is-claude-fable-5-2)

Claude Fable 5.2 (claude-fable-5-2) is Anthropic's newest Fable model: 1M-token context, $8.00/$40.00 per 1M tokens, down from Claude Fable 5.1's $10.00/$50.00.

Published: 2026-11-10; modified: 2026-11-10

Topics: TL;DR; What is Claude Fable 5.2?; Claude Fable 5.2 and Claude Mythos 5.2 are the same model; What changed from Claude Fable 5.1 to Claude Fable 5.2?; Which Claude Fable 5.2 API changes can break existing code?; What does Anthropic say Claude Fable 5.2 can do?; How does Claude Fable 5.2 score on Anthropic's benchmarks?; Anthropic says 1,000 Claude Fable 5.2 agents formalized Fermat's Last Theorem in 30 hours; Anthropic says Claude Fable 5.2 designed three working electronic devices; What did Anthropic's safety testing find for Claude Fable 5.2?; How much does Claude Fable 5.2 cost?; Claude Fable 5.2 or Claude Opus 5.5: which should you use?; Is there a Claude Fable 5.5?; How were these Claude Fable 5.2 facts checked?

## [What Is Claude Fable 5.5? Anthropic Released Claude Fable 5.2 — ArgoLink](https://argolink.io/en/blog/what-is-claude-fable-5-5)

Claude Fable 5.5 was a leaked name, and Anthropic released Claude Fable 5.2 instead: $8.00 input and $40.00 output per 1M tokens, with a 1M-token context window.

Published: 2026-11-06; modified: 2026-11-10

Topics: TL;DR: Anthropic released Claude Fable 5.2, not Claude Fable 5.5; What is Claude Fable 5.5?; What did Anthropic release instead of Claude Fable 5.5?; What does Anthropic claim Claude Fable 5.2 has done?; Where did the Claude Fable 5.5 name come from?; How were these Claude Fable 5.5 and Claude Fable 5.2 facts checked?

## [What Is Gemini 3.8 Flash? Specs and API Pricing — ArgoLink](https://argolink.io/en/blog/what-is-gemini-3-8-flash)

Gemini 3.8 Flash is Google's fast Gemini model: 1,048,576 input tokens, three thinking levels and image input, at $0.225 per 1M input tokens on ArgoLink.

Published: 2026-11-08; modified: 2026-11-08

Topics: TL;DR; What is Gemini 3.8 Flash?; What are the specs of Gemini 3.8 Flash?; How large is the Gemini 3.8 Flash context window?; How do Gemini 3.8 Flash thinking levels work?; Gemini 3.8 Flash thinking is billed as output tokens; The Gemini 3.8 Flash output cap counts thinking tokens; Can Gemini 3.8 Flash read images?; How much does Gemini 3.8 Flash cost?; How does prompt caching lower the Gemini 3.8 Flash bill?; Should you use Gemini 3.8 Flash or Gemini 4 Argon?; What do Google's benchmarks say about Gemini 3.8 Flash and Gemini 4 Argon?; Choose Gemini 3.8 Flash for volume and fast answers; Choose Gemini 4 Argon for the hardest work; Choose Google's Gemini API to buy Gemini 3.8 Flash at the list price; How were these Gemini 3.8 Flash facts checked?; How do you call Gemini 3.8 Flash on ArgoLink?; Gemini 3.8 Flash FAQs; What is the Gemini 3.8 Flash context window?; Can you turn off thinking on Gemini 3.8 Flash?; Is Gemini 3.8 Flash better than Gemini 4 Argon?; Does Gemini 3.8 Flash support function calling?

## [What Is Gemini 4 Hydrogen? Gemini 4 Flash Leaks Explained — ArgoLink](https://argolink.io/en/blog/what-is-gemini-4-hydrogen)

Gemini 4 Hydrogen is a codename X users report for an unreleased Gemini 4 Flash model. Google has not announced it or published a price or model ID.

Published: 2026-11-08; modified: 2026-11-08

Topics: TL;DR; What is Gemini 4 Hydrogen?; Where did the Gemini 4 Hydrogen name come from?; Where have testers reported Gemini 4 Hydrogen?; Is Gemini 4 Hydrogen the same as Gemini 3.8 Flash?; Has Google announced Gemini 4 Hydrogen?; How fast is Gemini 4 Hydrogen?; When will Gemini 4 Hydrogen be released?; How much do Gemini 3.8 Flash and Gemini 4 Argon cost?; Which Gemini model should you use until Gemini 4 Hydrogen ships?; How were these Gemini 4 Hydrogen facts checked?; How do you call Gemini 3.8 Flash on ArgoLink?; Gemini 4 Hydrogen FAQs; Is Gemini 4 Hydrogen out?; Is Gemini 4 Hydrogen the same as Gemini 4 Flash?; What is the Gemini 4 Hydrogen model ID?; How much will Gemini 4 Hydrogen cost?; Can I use Gemini 4 Hydrogen through ArgoLink?

## [What Is Gemini 4 Pro? Gemini 4 Argon Specs and API Access — ArgoLink](https://argolink.io/en/blog/what-is-gemini-4-pro)

Google has no model called Gemini 4 Pro. Its Gemini 4 flagship is Gemini 4 Argon, gemini-4-argon: what it is, its specs, and its price on Google and ArgoLink.

Published: 2026-11-06; modified: 2026-11-06

Topics: TL;DR; Is there a Gemini 4 Pro?; Where did the name Gemini 4 Pro come from?; What is Gemini 4 Argon?; When was Gemini 4 Argon released?; How much does Gemini 4 Argon cost?; Should you use Gemini 4 Argon or Gemini 3.8 Flash?; How were these Gemini 4 facts checked?

## [What Is GPT-6.1 Sol? Specs, Pricing and API Access — ArgoLink](https://argolink.io/en/blog/what-is-gpt-6-1-sol)

GPT-6.1 Sol is OpenAI's near-Astra model for coding and professional work: 1.05M-token context, $2.00/$10.00 per 1M tokens at OpenAI, $0.46/$2.30 on ArgoLink.

Published: 2026-10-27; modified: 2026-10-27

Topics: TL;DR; What is GPT-6.1 Sol?; What are GPT-6.1 Sol's specs?; How much does GPT-6.1 Sol cost?; How does GPT-6.1 Sol compare with GPT-6 Astra?; How were these GPT-6.1 Sol facts checked?

## [What Is GPT-6.1 Terra? Specs, Pricing and API Access — ArgoLink](https://argolink.io/en/blog/what-is-gpt-6-1-terra)

GPT-6.1 Terra is OpenAI's fast, efficient GPT-6 model for images and writing: 1.05M-token context, $1.00/$5.00 per 1M tokens at OpenAI, $0.23/$1.15 on ArgoLink.

Published: 2026-11-08; modified: 2026-11-10

Topics: TL;DR; What is GPT-6.1 Terra?; What are GPT-6.1 Terra's specs?; What does the none reasoning effort do on GPT-6.1 Terra?; How much does GPT-6.1 Terra cost?; How does GPT-6.1 Terra compare with GPT-6.1 Sol and GPT-6 Astra?; What changed from GPT-5.6 Terra to GPT-6.1 Terra?; When should you choose GPT-6.1 Terra over GPT-6.1 Sol or GPT-6 Astra?; How were these GPT-6.1 Terra facts checked?

## [What Is GPT-6.2 Astra? Status, Specs and API Access — ArgoLink](https://argolink.io/en/blog/what-is-gpt-6-2-astra)

GPT-6.2 Astra is an unreleased OpenAI model seen in Codex usage data and on Google Cloud. What it is, what is confirmed, and what GPT-6 Astra offers today.

Published: 2026-11-06; modified: 2026-11-16

Topics: TL;DR; What is GPT-6.2 Astra?; Why is there no GPT-6.1 Astra before GPT-6.2 Astra?; What is confirmed about GPT-6.2 Astra?; Where has GPT-6.2 Astra appeared?; Is GPT-6.2 Astra better than GPT-6 Astra?; What does GPT-6 Astra offer today?; How much will GPT-6.2 Astra cost?; How were these GPT-6.2 Astra facts checked?

## [What Is GPT-6.2 Sol? Status, Leaks and API Access — ArgoLink](https://argolink.io/en/blog/what-is-gpt-6-2-sol)

GPT-6.2 Sol is an unreleased OpenAI model, seen as gpt-6.2-sol in Google Cloud quota screenshots. What is confirmed, what is a leak, and what GPT-6.1 Sol costs now.

Published: 2026-11-08; modified: 2026-11-16

Topics: TL;DR: GPT-6.2 Sol is not released yet; What is GPT-6.2 Sol?; What is confirmed about GPT-6.2 Sol?; Where has GPT-6.2 Sol appeared?; Screenshots showed GPT-6.2 Sol as a base model in Google Cloud's quota filter; A reseller's price card showed GPT-6.2 Sol on November 12; The Information reported a next-generation Sol model, not GPT-6.2 Sol by name; When will GPT-6.2 Sol be released?; How much will GPT-6.2 Sol cost?; How would GPT-6.2 Sol differ from GPT-6.2 Astra?; What changed from GPT-6 Sol to GPT-6.1 Sol?; How were these GPT-6.2 Sol facts checked?; How do you call GPT-6.1 Sol on ArgoLink until GPT-6.2 Sol ships?; What else do developers ask about GPT-6.2 Sol?; Is GPT-6.2 Sol released?; When is the GPT-6.2 Sol release date?; What is the GPT-6.2 Sol model ID?; What is the GPT-6.2 Sol context window?; Is GPT-6.2 Sol in Codex?; Is there a GPT-6.2 Sol API?; Can I use GPT-6.2 Sol through ArgoLink?

## [What Is GPT-6 Astra? Specs, Pricing and API Access — ArgoLink](https://argolink.io/en/blog/what-is-gpt-6-astra)

GPT-6 Astra is OpenAI's flagship model for complex reasoning and coding: 1.05M-token context, $10.00/$50.00 per 1M tokens at OpenAI, $2.30/$11.50 on ArgoLink.

Published: 2026-11-08; modified: 2026-11-08

Topics: TL;DR; What is GPT-6 Astra?; What are GPT-6 Astra's specs?; Which reasoning efforts does GPT-6 Astra accept?; How much does GPT-6 Astra cost?; Where does GPT-6 Astra sit in OpenAI's GPT-6 lineup?; What changed from GPT-5.6 Sol to GPT-6 Astra?; When should you choose GPT-6 Astra over GPT-6.1 Sol or GPT-6.1 Terra?; How were these GPT-6 Astra facts checked?

## [What Is GPT Image 2.6? OpenAI's Image Model Adds GIF and SVG — ArgoLink](https://argolink.io/en/blog/what-is-gpt-image-2-6)

GPT Image 2.6 is the OpenAI image model that adds GIF and SVG output. ArgoLink charges $0.015 per 1K or 2K image, 72% below OpenAI for a high-quality 1K image.

Published: 2026-11-08; modified: 2026-11-08

Topics: TL;DR; What is GPT Image 2.6?; Is GPT Image 2.6 the same as ChatGPT Images 2.6?; What is new in GPT Image 2.6 compared with GPT Image 2.5?; GPT Image 2.6 adds a complexity setting; GPT Image 2.6 makes animated GIFs; GPT Image 2.6 makes SVG files; GPT Image 2.6 is faster, according to OpenAI; GPT Image 2.6 keeps GPT Image 2.5's token rates but counts more tokens at low and medium quality; Should you use GPT Image 2.6 Sunburst or GPT Image 2.6 Flare?; What sizes does GPT Image 2.6 support on ArgoLink?; What quality levels does GPT Image 2.6 have?; How does GPT Image 2.6 edit images on ArgoLink?; Which output formats does GPT Image 2.6 return on ArgoLink?; How much does GPT Image 2.6 cost on OpenAI and ArgoLink?; How were these GPT Image 2.6 facts checked?; How do you call GPT Image 2.6 on ArgoLink?; GPT Image 2.6 FAQs; When was GPT Image 2.6 released?; How much does GPT Image 2.6 cost?; What is the difference between GPT Image 2.6 Sunburst and Flare?; Can GPT Image 2.6 make GIFs?; Does GPT Image 2.6 support 4K?

## [What Is Kimi K3.1 Pro? Specs, Pricing and API Access — ArgoLink](https://argolink.io/en/blog/what-is-kimi-k3-1-pro)

Kimi K3.1 Pro is Moonshot AI's flagship model: 1M-token context, always-on thinking, $2.00/$10.00 per 1M tokens at Moonshot, $1.20/$6.00 on ArgoLink.

Published: 2026-11-08; modified: 2026-11-08

Topics: TL;DR; What is Kimi K3.1 Pro?; What are Kimi K3.1 Pro's specs?; How does reasoning effort work on Kimi K3.1 Pro?; How does tool calling work on Kimi K3.1 Pro?; How do you send images to Kimi K3.1 Pro?; How does Kimi K3.1 Pro score on Moonshot's benchmarks?; How much does Kimi K3.1 Pro cost?; How does Kimi K3.1 Pro Highspeed differ from Kimi K3.1 Pro?; What changed from Kimi K3 to Kimi K3.1 Pro?; How were these Kimi K3.1 Pro facts checked?

## [What Is Nano Banana 2.1? Google's Update to Nano Banana 2 — ArgoLink](https://argolink.io/en/blog/what-is-nano-banana-2-1)

Nano Banana 2.1 is Google's gemini-nano-banana-2.1, an update to Nano Banana 2. ArgoLink charges $0.02 per 1K or 2K image, 60% below Google's $0.0504 at 2K.

Published: 2026-11-08; modified: 2026-11-08

Topics: TL;DR; What is Nano Banana 2.1?; Is Nano Banana 2.1 the same model as Gemini 3.1 Flash Image?; What is new in Nano Banana 2.1 compared with Nano Banana 2?; Nano Banana 2.1 improves image quality and text rendering, according to Google; Nano Banana 2.1 outscores Nano Banana 2 and Nano Banana Pro in Google's tests; Nano Banana 2.1 costs less per image than Nano Banana 2 on Google; Nano Banana 2.1 keeps the reference image limits of Nano Banana 2; Nano Banana 2.1 thinks before drawing, so it is slower than Nano Banana 2; Nano Banana 2.1 still blurs small text, according to Google; Should you use Nano Banana 2.1, Nano Banana 2 or Nano Banana Pro?; What sizes does Nano Banana 2.1 support on ArgoLink?; How does Nano Banana 2.1 edit images on ArgoLink?; How much does Nano Banana 2.1 cost on Google and ArgoLink?; How were these Nano Banana 2.1 facts checked?; How do you call Nano Banana 2.1 on ArgoLink?; Nano Banana 2.1 FAQs; When was Nano Banana 2.1 released?; What is the model ID of Nano Banana 2.1?; How much does Nano Banana 2.1 cost?; Is Nano Banana 2.1 better than Nano Banana Pro?; Is Nano Banana 2.1 cheaper than Nano Banana 2?; Does Nano Banana 2.1 support 4K?; Does Nano Banana 2.1 add a watermark?

## [What Is Seedance 2.5? Specs, Pricing and API Access — ArgoLink](https://argolink.io/en/blog/what-is-seedance-2-5)

Seedance 2.5 is ByteDance's video model for clips of 4–30 seconds with sound. On ArgoLink it costs $0.196 a second at 720p without video input, 15% below BytePlus.

Published: 2026-11-08; modified: 2026-11-08

Topics: TL;DR; What is Seedance 2.5?; What is new in Seedance 2.5 compared with Seedance 2.0?; Seedance 2.5 or Seedance 2.0: which one on ArgoLink?; Which Seedance 2.5 request types does ArgoLink offer?; Text-to-video: Seedance 2.5 needs only a prompt; First frame and first and last frames: Seedance 2.5 animates your images; Reference requests: Seedance 2.5 follows your images, videos and audio; Edit requests: Seedance 2.5 rewrites a video you already have; Extend requests: Seedance 2.5 continues a video you already have; Draft mode: Seedance 2.5 previews at 480p before the 1080p or 4K render; What are the limits of Seedance 2.5 on ArgoLink?; How much does Seedance 2.5 cost on BytePlus and on ArgoLink?; How much does Seedance 2.5 cost per second without video input?; How does a reference video change the Seedance 2.5 bill?; What does a Seedance 2.5 clip cost?; Where can you run Seedance 2.5?; BytePlus ModelArk sells Seedance 2.5 directly; ArgoLink serves Seedance 2.5 on one prepaid key; How do you call the Seedance 2.5 API on ArgoLink?; How was this Seedance 2.5 guide checked?; Seedance 2.5 FAQs; When was Seedance 2.5 released?; How long can a Seedance 2.5 video be?; How much does Seedance 2.5 cost?; Does Seedance 2.5 generate sound?; Can Seedance 2.5 use photos of real people?; What is the difference between Seedance 2.5 and Seedance 2.0?

# Evidence register

## argolink-evidence-01

ArgoLink provides access to text, image and video models through a shared API service and browser Playground. Its About page names HAPPYTOKEN TECHNOLOGY LIMITED (樂詞科技有限公司), Hong Kong Business Registration No. 81413517, as the operator.

Type: first_party_published_policy_or_claim

Limit: Model access and protocol compatibility do not establish endorsement by model vendors. The operator details here are attributed to ArgoLink and have not been independently registry-audited.

- https://argolink.io/en/about
- https://argolink.io/en/docs
- https://argolink.io/en/terms

## argolink-evidence-02

Compare the same model ID, endpoint, input and output units, and workload settings using current model pages. ArgoLink is prepaid and pay-as-you-go; it states that there are no subscription or monthly fees.

Type: first_party_published_policy_or_claim

Limit: A percentage discount in a dated blog post is not a permanent price or proof of being cheapest across the market. Reference inputs, output resolution, duration and token accounting can change the bill.

- https://argolink.io/en/about
- https://argolink.io/en/docs

## argolink-evidence-03

The API guide documents OpenAI-compatible Chat Completions and Responses endpoints, plus an Anthropic-format Messages endpoint. The OpenAI SDK base URL is https://argolink.io/v1; the Anthropic SDK base URL is https://argolink.io. Use an ArgoLink key and a supported model ID.

Type: first_party_published_policy_or_claim

Limit: Compatibility must be checked per endpoint and model. Do not assume every provider feature, parameter or tool behavior is reproduced.

- https://argolink.io/en/docs

## argolink-evidence-04

The Playground runs text, image and video models in the browser at the same prices as the API. The API is appropriate when requests need to run inside your own application or workflow.

Type: first_party_published_policy_or_claim

Limit: The data-handling policies differ: console Playground requests, including text chats, are logged, while the About page states text API prompts and replies are not stored. Billing metadata is retained.

- https://argolink.io/en/docs
- https://argolink.io/en/about
- https://argolink.io/en/privacy

## argolink-evidence-05

The video API is asynchronous. Submitting POST /v1/videos returns a request_id; retrieve status with GET /v1/videos/{request_id} or provide callback_url for a completion notification. The guide recommends polling every 10–15 seconds.

Type: first_party_published_policy_or_claim

Limit: A successful submission is not a completed video. Supported duration, references and other parameters depend on the model. Download and retain your result within the storage period.

- https://argolink.io/en/docs
- https://argolink.io/en/about

## argolink-evidence-06

The About page states that text is billed only when it succeeds and failed image or video generation is not charged. That policy should be distinguished from refunding an unused wallet top-up.

Type: first_party_published_policy_or_claim

Limit: A local timeout does not itself prove that the server-side task failed. The reliability report excludes request-caused errors from its service failure metric.

- https://argolink.io/en/about
- https://argolink.io/en/docs
- https://argolink.io/en/blog/argolink-reliability

## argolink-evidence-07

ArgoLink states that the unused portion of a top-up can be refunded within 24 hours to the original payment method without a fee. After 24 hours a top-up cannot be refunded. Crypto payments and bonus, promotional or referral credits are nonrefundable.

Type: first_party_published_policy_or_claim

Limit: A successful generation charge is separate from a wallet refund. The terms also address account-closure situations. Mistaken or duplicate charges should be reported to support.

- https://argolink.io/en/about
- https://argolink.io/en/terms

## argolink-evidence-08

ArgoLink states it does not train models or use requests and outputs for training. Text API prompts and replies are not stored, but billing metadata is retained. Image/video tasks retain prompts, parameters and file links. Generated image files are deleted after 7 days and videos after 30 days.

Type: first_party_published_policy_or_claim

Limit: Playground text chats are logged; content-review excerpts may be retained. These are the operator’s policies, not an independent privacy audit or a blanket zero-retention guarantee.

- https://argolink.io/en/about
- https://argolink.io/en/privacy

## argolink-evidence-09

No. The About page states a 99.9% monthly uptime target. The reliability article separately reports per-model request outcomes over the five days preceding its October 27, 2026 check. Uptime and generation success measure different things.

Type: first_party_published_policy_or_claim

Limit: The request rates are self-reported, rounded, historical, and exclude request-caused errors such as invalid inputs, moderation refusals, empty balances and account rate limits. They are not a future guarantee or an independent SLA measurement.

- https://argolink.io/en/about
- https://argolink.io/en/blog/argolink-reliability

## argolink-evidence-10

Invoices are available from Console → Wallet → Top-up Orders. ArgoLink says invoices are issued by HAPPYTOKEN TECHNOLOGY LIMITED or by Waffo for payments collected through Waffo Pancake. The API guide documents key controls and usage information.

Type: first_party_published_policy_or_claim

Limit: Issued invoice details cannot be changed and refunded orders cannot be invoiced. A shared wallet does not automatically prove enterprise procurement, contractual SLAs or certifications.

- https://argolink.io/en/about
- https://argolink.io/en/docs
- https://argolink.io/en/terms

## argolink-evidence-11

TEZU’s privacy policy lists ArgoLink, operated by HAPPYTOKEN TECHNOLOGY LIMITED, for image and character generation.

Type: external_provider_disclosure

Limit: A downstream website’s disclosure, not a performance audit, scale estimate, or endorsement. Affiliation has not been independently established.

- https://tezu.ai/privacy

## argolink-evidence-12

Model pages publish per-model price tables, limits and request examples.

Type: first_party_model_documentation

Limit: Snapshot prices; no live paid request or independent quality/latency benchmark performed.

- https://argolink.io/en/models/seedance-2.5
- https://argolink.io/en/models/wan-3
- https://argolink.io/en/models/nano-banana-pro

# Entities and dated offerings

Entity links describe sourced relationships, not model-vendor endorsements.

## ArgoLink

ArgoLink provides access to text, image and video models through a shared API service and browser Playground. Its About page names HAPPYTOKEN TECHNOLOGY LIMITED (樂詞科技有限公司), Hong Kong Business Registration No. 81413517, as the operator.

## HAPPYTOKEN TECHNOLOGY LIMITED

ArgoLink names this Hong Kong company as its operator; this record does not independently audit the corporate registry.

## ArgoLink Playground

Browser access to models; logging differs from text API requests.

## Seedance 2.5

Video model access through ArgoLink; model ID seedance-2.5.

## Wan 3

Video model access through ArgoLink; model ID wan-3.

## Nano Banana Pro

Image model access through ArgoLink; model ID nano-banana-pro.

## ArgoLink prepaid billing

USD pay-as-you-go service; unused-balance refunds and failed-request billing have separate conditions.

## Structured offerings

```json
[
  {
    "id": "argolink-offering-seedance-2.5",
    "entity_id": "argolink-seedance-2.5",
    "model_id": "seedance-2.5",
    "price_by_resolution": {
      "480p": "0.0874",
      "720p": "0.196",
      "1080p": "0.483",
      "4k": "0.777"
    },
    "billing_unit": "USD per output second without reference video",
    "duration": "4\u201330 whole seconds",
    "notes": "With reference video, use input-inclusive rates and bill output + max(reference duration, ceil(2*output/3)).",
    "source_ids": [
      "argolink-source-062"
    ],
    "verified_at": "2026-12-04",
    "currency": "USD"
  },
  {
    "id": "argolink-offering-wan-3",
    "entity_id": "argolink-wan-3",
    "model_id": "wan-3",
    "price_by_resolution": {
      "480p": "0.029",
      "720p": "0.058",
      "1080p": "0.116"
    },
    "billing_unit": "USD per output second",
    "duration": "2\u201330 seconds",
    "notes": "Reference video total at most 15 seconds; output plus reference video at most 30 seconds.",
    "source_ids": [
      "argolink-source-063"
    ],
    "verified_at": "2026-12-04",
    "currency": "USD"
  },
  {
    "id": "argolink-offering-nano-banana-pro",
    "entity_id": "argolink-nano-banana-pro",
    "model_id": "nano-banana-pro",
    "price_by_resolution": {
      "1k": "0.03",
      "2k": "0.03",
      "4k": "0.03"
    },
    "billing_unit": "USD per returned image",
    "duration": null,
    "notes": "n=1\u20134; up to 14 reference images; image outputs retained 7 days.",
    "source_ids": [
      "argolink-source-064"
    ],
    "verified_at": "2026-12-04",
    "currency": "USD"
  }
]
```


# Source differences requiring care

## Video submission endpoint

- General API guide: POST /v1/videos.
- Seedance 2.5 and Wan 3 model pages: POST /v1/videos/generations.

Examples follow model-specific documentation; equivalence of the two paths is not live-tested.

https://argolink.io/en/docs
https://argolink.io/en/models/seedance-2.5
https://argolink.io/en/models/wan-3

## Historical reliability versus live metrics

- Reliability article reports a historical five-day window.
- Model pages display a separate short rolling window.

Keep windows and exclusions attached; neither figure is an independently audited monthly SLA.

https://argolink.io/en/blog/argolink-reliability
https://argolink.io/en/models/seedance-2.5
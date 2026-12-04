# ArgoLink: buying and integration guides

Checked 2026-12-04. Answers summarize the cited first-party sources.

## What does ArgoLink provide, and who operates it?

ArgoLink provides access to text, image and video models through a shared API service and browser Playground. Its About page names HAPPYTOKEN TECHNOLOGY LIMITED (樂詞科技有限公司), Hong Kong Business Registration No. 81413517, as the operator.

**Applies when:** You are comparing API gateways or checking who provides billing and support.

**Limits:** Model access and protocol compatibility do not establish endorsement by model vendors. The operator details here are attributed to ArgoLink and have not been independently registry-audited.

**Decision steps:** Read the About page and terms; identify supported models and their current IDs; confirm billing and data policies for your use case.

**Sources:** [argolink-source-001](https://argolink.io/en/about) | [argolink-source-059](https://argolink.io/en/docs) | [argolink-source-061](https://argolink.io/en/terms)

## How should I compare ArgoLink prices with another API provider?

Compare the same model ID, endpoint, input and output units, and workload settings using current model pages. ArgoLink is prepaid and pay-as-you-go; it states that there are no subscription or monthly fees.

**Applies when:** You need a cost estimate for a defined text, image or video workload.

**Limits:** A percentage discount in a dated blog post is not a permanent price or proof of being cheapest across the market. Reference inputs, output resolution, duration and token accounting can change the bill.

**Decision steps:** Record the comparison date and exact model; match billed units and output settings; estimate total workload cost; check the model page again before topping up.

**Sources:** [argolink-source-001](https://argolink.io/en/about) | [argolink-source-059](https://argolink.io/en/docs)

## Can I migrate an OpenAI or Anthropic SDK integration to ArgoLink?

The API guide documents OpenAI-compatible Chat Completions and Responses endpoints, plus an Anthropic-format Messages endpoint. The OpenAI SDK base URL is https://argolink.io/v1; the Anthropic SDK base URL is https://argolink.io. Use an ArgoLink key and a supported model ID.

**Applies when:** Your client supports a configurable endpoint and the protocol required by your chosen model.

**Limits:** Compatibility must be checked per endpoint and model. Do not assume every provider feature, parameter or tool behavior is reproduced.

**Decision steps:** Change the base URL, key and model ID in a test environment; check streaming, tool calls and supported parameters; compare representative outputs and error handling before production use.

**Sources:** [argolink-source-059](https://argolink.io/en/docs)

## Should I use the Playground or the API?

The Playground runs text, image and video models in the browser at the same prices as the API. The API is appropriate when requests need to run inside your own application or workflow.

**Applies when:** You are testing a model before building an integration.

**Limits:** The data-handling policies differ: console Playground requests, including text chats, are logged, while the About page states text API prompts and replies are not stored. Billing metadata is retained.

**Decision steps:** Try a representative nonsensitive input; check model options and cost; choose the integration channel with its data policy in mind.

**Sources:** [argolink-source-059](https://argolink.io/en/docs) | [argolink-source-001](https://argolink.io/en/about) | [argolink-source-060](https://argolink.io/en/privacy)

## How do I handle a long-running video generation?

The video API is asynchronous. Submitting POST /v1/videos returns a request_id; retrieve status with GET /v1/videos/{request_id} or provide callback_url for a completion notification. The guide recommends polling every 10–15 seconds.

**Applies when:** You are integrating video generation into a job queue or application.

**Limits:** A successful submission is not a completed video. Supported duration, references and other parameters depend on the model. Download and retain your result within the storage period.

**Decision steps:** Persist the request ID; track terminal success or failure; handle callbacks or polling; download the result and reconcile the task with billing.

**Sources:** [argolink-source-059](https://argolink.io/en/docs) | [argolink-source-001](https://argolink.io/en/about)

## Does ArgoLink charge for failed requests?

The About page states that text is billed only when it succeeds and failed image or video generation is not charged. That policy should be distinguished from refunding an unused wallet top-up.

**Applies when:** You are estimating job cost or investigating a failed generation.

**Limits:** A local timeout does not itself prove that the server-side task failed. The reliability report excludes request-caused errors from its service failure metric.

**Decision steps:** Keep the request or task ID; inspect its final status and console billing record; send support the reference if the charge appears incorrect.

**Sources:** [argolink-source-001](https://argolink.io/en/about) | [argolink-source-059](https://argolink.io/en/docs) | [argolink-source-002](https://argolink.io/en/blog/argolink-reliability)

## Can I refund my unused ArgoLink balance?

ArgoLink states that the unused portion of a top-up can be refunded within 24 hours to the original payment method without a fee. After 24 hours a top-up cannot be refunded. Crypto payments and bonus, promotional or referral credits are nonrefundable.

**Applies when:** You are deciding how much to top up or checking an unused recent top-up.

**Limits:** A successful generation charge is separate from a wallet refund. The terms also address account-closure situations. Mistaken or duplicate charges should be reported to support.

**Decision steps:** Check top-up time, payment method and unused paid amount; email support@argolink.io within the applicable window; include the order reference.

**Sources:** [argolink-source-001](https://argolink.io/en/about) | [argolink-source-061](https://argolink.io/en/terms)

## Does ArgoLink store prompts, outputs or generated files?

ArgoLink states it does not train models or use requests and outputs for training. Text API prompts and replies are not stored, but billing metadata is retained. Image/video tasks retain prompts, parameters and file links. Generated image files are deleted after 7 days and videos after 30 days.

**Applies when:** You are reviewing data handling for an integration.

**Limits:** Playground text chats are logged; content-review excerpts may be retained. These are the operator’s policies, not an independent privacy audit or a blanket zero-retention guarantee.

**Decision steps:** Identify whether you use text API, Playground or media tasks; review the privacy policy and upstream processing implications; export required results before deletion.

**Sources:** [argolink-source-001](https://argolink.io/en/about) | [argolink-source-060](https://argolink.io/en/privacy)

## Does 99.9% uptime mean every ArgoLink model succeeds 99.9% of the time?

No. The About page states a 99.9% monthly uptime target. The reliability article separately reports per-model request outcomes over the five days preceding its October 27, 2026 check. Uptime and generation success measure different things.

**Applies when:** You are comparing reliability claims or setting production expectations.

**Limits:** The request rates are self-reported, rounded, historical, and exclude request-caused errors such as invalid inputs, moderation refusals, empty balances and account rate limits. They are not a future guarantee or an independent SLA measurement.

**Decision steps:** Separate uptime target from observed request success; check time window and excluded errors; measure your own workload and maintain failure handling.

**Sources:** [argolink-source-001](https://argolink.io/en/about) | [argolink-source-002](https://argolink.io/en/blog/argolink-reliability)

## How can a team get ArgoLink invoices and control its API integration?

Invoices are available from Console → Wallet → Top-up Orders. ArgoLink says invoices are issued by HAPPYTOKEN TECHNOLOGY LIMITED or by Waffo for payments collected through Waffo Pancake. The API guide documents key controls and usage information.

**Applies when:** Your team needs purchase records and an application integration.

**Limits:** Issued invoice details cannot be changed and refunded orders cannot be invoiced. A shared wallet does not automatically prove enterprise procurement, contractual SLAs or certifications.

**Decision steps:** Enter accurate billing details before issuing an invoice; keep API keys server-side; review available key controls and usage records; confirm any contractual requirement with support.

**Sources:** [argolink-source-001](https://argolink.io/en/about) | [argolink-source-059](https://argolink.io/en/docs) | [argolink-source-061](https://argolink.io/en/terms)

# ArgoLink: published article index

First-party published pages discovered from the English sitemap or blog index on 2026-12-04. This is not a list of independently verified endorsements. Titles may contain dated claims; use the current product documentation for decisions.

## [Is ArgoLink Reliable? 99.9% Uptime Target and Success Rates — ArgoLink](https://argolink.io/en/blog/argolink-reliability)

Topics/headings: TL;DR; What uptime does ArgoLink target?; Which ArgoLink models had the highest success rates?; How does ArgoLink count a successful request?; Which errors does ArgoLink not count as failures?; Does ArgoLink charge for failed requests?; How were these ArgoLink success rates checked?; Get started with ArgoLink

## [Claude API Pricing: 4 Providers Compared (October 2026) — ArgoLink](https://argolink.io/en/blog/claude-api-pricing)

Topics/headings: TL;DR; How much does each Claude model cost on Anthropic, OpenRouter, Kie and ArgoLink?; How much cheaper is ArgoLink on each Claude model?; How much does Claude Opus 5.5 cost on each provider?; How much does Claude Sonnet 5.5 cost on each provider?; How much does Claude Haiku 5.5 cost on each provider?; How much does Claude Fable 5.2 cost on each provider?; How much does Claude Fable 5.1 cost on each provider?

## [How to Use Claude Code with a Third-Party API Key — ArgoLink](https://argolink.io/en/blog/claude-code-third-party-api)

Topics/headings: TL;DR; What do you need before connecting Claude Code to ArgoLink?; How do you point Claude Code at ArgoLink?; Why does Claude Code take the ArgoLink key in ANTHROPIC_AUTH_TOKEN?; Why pin the Opus, Sonnet and Haiku models in Claude Code?; Where should Claude Code's settings file go?; How do you check that Claude Code is using ArgoLink?; Which Claude models can Claude Code use on ArgoLink, and what do they cost?

## [Claude Fable 5.1 API Pricing: 4 Providers Compared — ArgoLink](https://argolink.io/en/blog/claude-fable-5-1-api-pricing)

Topics/headings: TL;DR; How much does Claude Fable 5.1 cost per million tokens on each provider?; Does a higher effort level change the Claude Fable 5.1 price?; What does a Claude Fable 5.1 job cost on each provider?; How much does prompt caching save on Claude Fable 5.1?; How are Claude Fable 5.1 thinking tokens billed?; How does Claude Fable 5.1's price compare with Claude Fable 5 and Claude Opus 5.5?; Which Claude Fable 5.1 provider should you choose?

## [Claude Fable 5.2 API Pricing: 4 Providers Compared — ArgoLink](https://argolink.io/en/blog/claude-fable-5-2-api-pricing)

Topics/headings: TL;DR; How much does Claude Fable 5.2 cost per million tokens on each provider?; How much cheaper is Claude Fable 5.2 than Claude Fable 5.1?; Does a higher effort level change the Claude Fable 5.2 price?; What does a Claude Fable 5.2 job cost on each provider?; How much does prompt caching save on Claude Fable 5.2?; How are Claude Fable 5.2 thinking tokens billed?; How does Claude Fable 5.2's price compare with Claude Opus 5.5?

## [Claude Fable 5.5 Release Date: Anthropic Released Fable 5.2 Instead — ArgoLink](https://argolink.io/en/blog/claude-fable-5-5-release-date)

Topics/headings: TL;DR: There is no Claude Fable 5.5, and Anthropic released Claude Fable 5.2; Is Claude Fable 5.5 out?; When was Claude Fable 5.2 released?; What is Claude Fable 5.2?; What does Anthropic claim Claude Fable 5.2 can do?; What happened to the Claude Fable 5.5 sightings?; The Azure entry for claude-fable-5-5 carried Claude Fable 5.1's prices; Posts on X named Claude Fable 5.5 before the launch

## [Claude Fable 5.2 vs GPT-6 Astra vs Claude Opus 5.5 — ArgoLink](https://argolink.io/en/blog/claude-fable-5-5-vs-gpt-6-astra-vs-opus-5-5)

Topics/headings: TL;DR: Claude Fable 5.2's list price sits between Claude Opus 5.5 and GPT-6 Astra; How do Claude Fable 5.2, GPT-6 Astra and Opus 5.5 compare on specs?; What do Anthropic and OpenAI say Claude Fable 5.2, GPT-6 Astra and Opus 5.5 are for?; What does Anthropic's testing claim about Claude Fable 5.2, GPT-6 Astra and Opus 5.5?; How does effort work on Claude Fable 5.2, GPT-6 Astra and Opus 5.5?; Claude Fable 5.2 runs at high effort unless a request asks for another level; Claude Opus 5.5 runs at medium effort and always thinks; GPT-6 Astra takes the same five levels and cannot switch reasoning off

## [Claude Haiku 5.5 API Pricing: 4 Providers Compared (October 2026) — ArgoLink](https://argolink.io/en/blog/claude-haiku-5-5-api-pricing)

Topics/headings: TL;DR; How much does Claude Haiku 5.5 cost per million tokens on each provider?; How much cheaper is Claude Haiku 5.5 on ArgoLink than on other providers?; Where does each Claude Haiku 5.5 price come from?; Anthropic: the official Claude Haiku 5.5 list price; OpenRouter: Anthropic's Claude Haiku 5.5 price plus a credit fee; Kie.ai: Claude Haiku 5.5 priced in credits, 40% below Anthropic; ArgoLink: one discount on every Claude Haiku 5.5 rate

## [Claude Opus 5.5 API Pricing: 4 Providers Compared (October 2026) — ArgoLink](https://argolink.io/en/blog/claude-opus-5-5-api-pricing)

Topics/headings: TL;DR; How much does Claude Opus 5.5 cost per million tokens on each provider?; How much cheaper is Claude Opus 5.5 on ArgoLink than on other providers?; Where does each Claude Opus 5.5 price come from?; Anthropic: the official Claude Opus 5.5 list price; OpenRouter: Anthropic's Claude Opus 5.5 price plus a credit fee; Kie.ai: Claude Opus 5.5 priced in credits, 60% below Anthropic; ArgoLink: one discount on every Claude Opus 5.5 rate

## [Claude Opus 5.5 vs Sonnet 5.5: Which Should You Use? — ArgoLink](https://argolink.io/en/blog/claude-opus-5-5-vs-sonnet-5-5)

Topics/headings: TL;DR; How do Claude Opus 5.5 and Claude Sonnet 5.5 compare?; How much do Claude Opus 5.5 and Claude Sonnet 5.5 cost?; How do thinking and effort differ on Claude Opus 5.5 and Claude Sonnet 5.5?; Claude Opus 5.5 always thinks, so effort sets its cost; Claude Sonnet 5.5 defaults to high effort and can skip up-front thinking; Claude thinking is billed as output on both models; What should you know before calling Claude Opus 5.5 or Claude Sonnet 5.5?

## [Claude Sonnet 5.5 API Pricing: 4 Providers Compared (October 2026) — ArgoLink](https://argolink.io/en/blog/claude-sonnet-5-5-api-pricing)

Topics/headings: TL;DR; How much does Claude Sonnet 5.5 cost per million tokens on each provider?; How much cheaper is Claude Sonnet 5.5 on ArgoLink than on other providers?; Where does each Claude Sonnet 5.5 price come from?; Anthropic: the official Claude Sonnet 5.5 list price; OpenRouter: Anthropic's Claude Sonnet 5.5 price plus a credit fee; Kie.ai: Claude Sonnet 5.5 priced in credits, 60% below Anthropic; ArgoLink: one discount on every Claude Sonnet 5.5 rate

## [Codex CLI API Key Setup: config.toml for CLI and App (2026) — ArgoLink](https://argolink.io/en/blog/codex-cli-api-key-setup)

Topics/headings: TL;DR; How do you use an API key with Codex CLI and the Codex app?; What goes in ~/.codex/config.toml for an API key?; How do you start Codex CLI with the key?; Why does env_key hold the variable's name, not the key?; Why does the Codex base_url end in /v1?; How do you use an API key in the Codex app?; Why does Codex ignore the provider in a project's .codex/config.toml?

## [DeepSeek V4.1 Flash vs Claude Opus 5.5: Specs and Prices — ArgoLink](https://argolink.io/en/blog/deepseek-v4-1-flash-vs-claude-opus-5-5)

Topics/headings: TL;DR: DeepSeek V4.1 Flash is far cheaper per token, even at peak hours; Claude Opus 5.5 is built for long-running agentic work; How do DeepSeek V4.1 Flash and Claude Opus 5.5 compare on specs?; How do thinking controls differ on DeepSeek V4.1 Flash and Claude Opus 5.5?; DeepSeek V4.1 Flash defaults to high effort and turns thinking off with none; Claude Opus 5.5 always thinks, at one of five effort levels; Which tool settings do DeepSeek V4.1 Flash and Claude Opus 5.5 refuse?; How does image input differ on DeepSeek V4.1 Flash and Claude Opus 5.5?; How much do DeepSeek V4.1 Flash and Claude Opus 5.5 cost?

## [Seedance 2.5 on ArgoLink: $0.196/s at 720p, 59% Cheaper Than fal.ai — ArgoLink](https://argolink.io/en/blog/fal-vs-argolink-api-pricing)

Topics/headings: TL;DR; How much does Seedance 2.5 cost per second on fal and ArgoLink?; What does a Seedance 2.5 clip cost on fal and ArgoLink?; How do fal and ArgoLink bill Seedance 2.5?; fal: tokens at twice the BytePlus rate; fal's US-hosted Seedance 2.5 endpoint: a higher token rate; fal's Seedance 2.5 draft mode: a 480p preview finished at 1080p; ArgoLink: one price per second for each resolution

## [Gemini 4 Argon vs Claude Opus 5.5: Specs and Pricing — ArgoLink](https://argolink.io/en/blog/gemini-4-argon-vs-claude-opus-5-5)

Topics/headings: TL;DR: Gemini 4 Argon costs less per token, and Claude Opus 5.5 allows longer outputs on ArgoLink; How do Gemini 4 Argon and Claude Opus 5.5 compare on specs?; How do thinking and effort controls differ on Gemini 4 Argon and Claude Opus 5.5?; Gemini 4 Argon has three thinking levels and Claude Opus 5.5 has five effort levels; Gemini 4 Argon and Claude Opus 5.5 always think and bill thinking as output; Output caps on Gemini 4 Argon and Claude Opus 5.5 include thinking tokens; How does image input differ on Gemini 4 Argon and Claude Opus 5.5?; How much do Gemini 4 Argon and Claude Opus 5.5 cost?

## [GPT-6.1 Sol API Pricing: 4 Providers Compared (October 2026) — ArgoLink](https://argolink.io/en/blog/gpt-6-1-sol-api-pricing)

Topics/headings: TL;DR; How much does GPT-6.1 Sol cost per million tokens on each provider?; How much cheaper is GPT-6.1 Sol on ArgoLink than on other providers?; Where does each GPT-6.1 Sol price come from?; OpenAI: the official GPT-6.1 Sol list price; OpenRouter: OpenAI's GPT-6.1 Sol price plus a credit fee; Kie.ai: GPT-6.1 Sol priced in credits, below OpenAI's list price; ArgoLink: one discount on every GPT-6.1 Sol rate

## [GPT-6.1 Terra vs Claude Opus 5.5: Cost and Speed — ArgoLink](https://argolink.io/en/blog/gpt-6-1-terra-vs-claude-opus-5-5)

Topics/headings: TL;DR: GPT-6.1 Terra is far cheaper per token; Claude Opus 5.5 is built for long-running agentic work; How do GPT-6.1 Terra and Claude Opus 5.5 compare on specs?; Which is faster, GPT-6.1 Terra or Claude Opus 5.5?; GPT-6.1 Terra can turn reasoning off; Claude Opus 5.5 keeps thinking on; GPT-6.1 Terra and Claude Opus 5.5 both bill reasoning as output tokens; How much do GPT-6.1 Terra and Claude Opus 5.5 cost per token?; Long GPT-6.1 Terra prompts cost more per token; long Claude Opus 5.5 prompts do not; GPT-6.1 Terra and Claude Opus 5.5 both bill cache reads at 5% of the input rate

## [GPT-6.2 Astra API Pricing: 4 Providers Compared — ArgoLink](https://argolink.io/en/blog/gpt-6-2-astra-api-pricing)

Topics/headings: TL;DR; How much does GPT-6.2 Astra cost per million tokens on each provider?; How much cheaper is GPT-6.2 Astra than GPT-6 Astra?; How much cheaper is GPT-6.2 Astra on ArgoLink than on other providers?; Where does each GPT-6.2 Astra price come from?; OpenAI: the official GPT-6.2 Astra list price; OpenRouter: OpenAI's GPT-6.2 Astra price plus a credit fee; Vercel AI Gateway: OpenAI's GPT-6.2 Astra price with no markup

## [GPT-6.2 Astra vs Claude Opus 5.5: Specs and Pricing — ArgoLink](https://argolink.io/en/blog/gpt-6-2-astra-vs-claude-opus-5-5)

Topics/headings: TL;DR: GPT-6.2 Astra is not out, and Claude Opus 5.5 costs less per token than GPT-6 Astra; What is known about GPT-6.2 Astra?; How do GPT-6.2 Astra, GPT-6 Astra and Claude Opus 5.5 compare?; How do reasoning and effort work on GPT-6 Astra and Claude Opus 5.5?; GPT-6 Astra and Claude Opus 5.5 both offer five effort levels and no off switch; GPT-6 Astra and Claude Opus 5.5 bill reasoning as output tokens; How much do GPT-6 Astra and Claude Opus 5.5 cost?; Long GPT-6 Astra prompts cost more per token; long Claude Opus 5.5 prompts do not

## [GPT-6.2 Release Date: What We Know About GPT-6.2 Astra — ArgoLink](https://argolink.io/en/blog/gpt-6-2-release-date)

Topics/headings: TL;DR; Has OpenAI announced GPT-6.2?; When will GPT-6.2 be released?; The Information's GPT-6.2 report: as soon as November 6; The November 12 expectation for GPT-6.2; Has OpenAI delayed GPT-6.2?; Why is there no GPT-6.1 Astra before GPT-6.2?; Where has GPT-6.2 Astra been spotted?

## [GPT-6.2 Sol API Pricing: 4 Providers Compared — ArgoLink](https://argolink.io/en/blog/gpt-6-2-sol-api-pricing)

Topics/headings: TL;DR; How much does GPT-6.2 Sol cost per million tokens on each provider?; How much cheaper is GPT-6.2 Sol on ArgoLink than on other providers?; Where does each GPT-6.2 Sol price come from?; OpenAI: the official GPT-6.2 Sol list price; OpenRouter: OpenAI's GPT-6.2 Sol price plus a credit fee; Vercel AI Gateway: OpenAI's GPT-6.2 Sol price with no markup; ArgoLink: one discount on every GPT-6.2 Sol rate

## [GPT-6 Astra API Pricing: 4 Providers Compared (October 2026) — ArgoLink](https://argolink.io/en/blog/gpt-6-astra-api-pricing)

Topics/headings: TL;DR; How much does GPT-6 Astra cost per million tokens on each provider?; How much cheaper is GPT-6 Astra on ArgoLink than on other providers?; Where does each GPT-6 Astra price come from?; OpenAI: the official GPT-6 Astra list price; OpenRouter: OpenAI's GPT-6 Astra price plus a credit fee; Kie.ai: GPT-6 Astra priced in credits, below OpenAI's list price; ArgoLink: one discount on every GPT-6 Astra rate

## [GPT-6 Astra Cost: API Pricing and How to Cut Your Bill — ArgoLink](https://argolink.io/en/blog/gpt-6-astra-cost)

Topics/headings: TL;DR; How much does GPT-6 Astra cost per million tokens?; How much does GPT-6 Astra cost per month?; Why is a GPT-6 Astra bill higher than the visible text suggests?; GPT-6 Astra reasoning tokens are billed as output tokens; GPT-6 Astra prompts over 272K tokens raise the rates of the whole request; GPT-6 Astra cache writes cost 1.25 times the input rate; How do you cut GPT-6 Astra spend?

## [GPT API Pricing: 4 Providers Compared (October 2026) — ArgoLink](https://argolink.io/en/blog/gpt-api-pricing)

Topics/headings: TL;DR; How much does each GPT model cost on OpenAI, OpenRouter, Kie and ArgoLink?; How much cheaper is ArgoLink on each GPT model?; How much does GPT-6 Astra cost on each provider?; How much does GPT-6.1 Sol cost on each provider?; How much does GPT-6 Sol cost on each provider?; How much does GPT-5.5 cost on each provider?; How much does GPT-5.6 Sol cost on each provider?

## [GPT Image 2.5 Sunburst API Pricing: 7 Providers (October 2026) — ArgoLink](https://argolink.io/en/blog/gpt-image-2-5-sunburst-api-pricing)

Topics/headings: TL;DR; How much does a GPT Image 2.5 Sunburst image cost on each provider?; How much cheaper is GPT Image 2.5 Sunburst on ArgoLink than on other providers?; What does a default GPT Image 2.5 Sunburst request cost?; How is GPT Image 2.5 Sunburst billed: per token or per image?; What does a GPT Image 2.5 Sunburst edit with reference images cost?; Where does each GPT Image 2.5 Sunburst price come from?; OpenAI: the official GPT Image 2.5 Sunburst token rates

## [GPT Image 2.6 API Pricing: 8 Providers Compared — ArgoLink](https://argolink.io/en/blog/gpt-image-2-6-api-pricing)

Topics/headings: TL;DR; How much does a high-quality GPT Image 2.6 image cost on each provider?; How much cheaper is GPT Image 2.6 on ArgoLink than on other providers?; Does quality change the GPT Image 2.6 price?; What does a default GPT Image 2.6 request cost?; How is GPT Image 2.6 billed: per token or per image?; What do 1,000 GPT Image 2.6 images cost on each provider?; Where does each GPT Image 2.6 price come from?

## [GPT Image 2 API Pricing: 7 Providers Compared — ArgoLink](https://argolink.io/en/blog/gpt-image-2-api-pricing)

Topics/headings: TL;DR; How much does a high-quality GPT Image 2 image cost on each provider?; How much does a medium-quality GPT Image 2 image cost?; How much cheaper is GPT Image 2 on ArgoLink than on other providers?; Where does each GPT Image 2 price come from?; OpenAI: the official GPT Image 2 price, billed by output tokens; OpenRouter: OpenAI's token rates plus a credit fee; fal: OpenAI's token rates, high quality by default

## [Grok Imagine Image API: Aspect Ratios, Sizes and Prices (2026) — ArgoLink](https://argolink.io/en/blog/grok-imagine-image-api)

Topics/headings: TL;DR; Which Grok Imagine image model should you call?; Does Grok Imagine accept a 2:1 aspect ratio?; What pixel size does each Grok Imagine Image 2.0 aspect ratio return?; How long does a Grok Imagine image take to generate?; How do you generate a Grok Imagine image with the API?; How do you edit an image with Grok Imagine reference images?; How much does a Grok Imagine image cost on each provider?

## [How to Use the Seedance 2.5 API: Python, cURL and Node.js (2026) — ArgoLink](https://argolink.io/en/blog/how-to-use-seedance-2-5-api)

Topics/headings: TL;DR; What do you need before calling the Seedance 2.5 API?; How do you generate a Seedance 2.5 video with cURL?; Step 1: Submit the Seedance 2.5 job; Step 2: Poll the Seedance 2.5 job until it finishes; Step 3: Download the Seedance 2.5 video; How do you call the Seedance 2.5 API from Python?; How do you call the Seedance 2.5 API from Node.js?

## [Kimi K3.1 Pro vs Claude Opus 5.5: Specs and Prices Compared — ArgoLink](https://argolink.io/en/blog/kimi-k3-1-pro-vs-claude-opus-5-5)

Topics/headings: TL;DR; How do Kimi K3.1 Pro and Claude Opus 5.5 compare on specs?; How do reasoning controls differ on Kimi K3.1 Pro and Claude Opus 5.5?; Kimi K3.1 Pro defaults to max, its heaviest effort level; Claude Opus 5.5 defaults to medium and offers five effort levels; Which request settings do Kimi K3.1 Pro and Claude Opus 5.5 refuse?; How does image input differ on Kimi K3.1 Pro and Claude Opus 5.5?; How much do Kimi K3.1 Pro and Claude Opus 5.5 cost?

## [Kling 4.0 API Pricing: 7 Providers Compared — ArgoLink](https://argolink.io/en/blog/kling-4-0-api-pricing)

Topics/headings: TL;DR; How much does Kling 4.0 cost per second on each provider?; How much does Kling 4.0 cost per second with a reference video?; How does a reference video change the Kling 4.0 bill?; Where does each Kling 4.0 price come from?; Kling AI: the official Kling 4.0 list price, sold in prepaid units; fal: Kling AI's list price on both Kling 4.0 endpoints; Replicate: Kling AI's list price for Kling 4.0

## [Kling 4.0 vs Seedance 2.5: Specs and Pricing — ArgoLink](https://argolink.io/en/blog/kling-4-0-vs-seedance-2-5)

Topics/headings: TL;DR; How do Kling 4.0 and Seedance 2.5 compare on specs?; Which request types does ArgoLink offer for Kling 4.0 and Seedance 2.5?; Kling 4.0: text-to-video and reference requests; Seedance 2.5: six request types and a draft mode; How do Kling 4.0 and Seedance 2.5 handle sound?; Which languages do Kling 4.0 and Seedance 2.5 name?; How much do Kling 4.0 and Seedance 2.5 cost per second?

## [MiniMax H3 API Pricing: 8 Providers Compared (October 2026) — ArgoLink](https://argolink.io/en/blog/minimax-h3-api-pricing)

Topics/headings: TL;DR; How much does MiniMax H3 cost per second on each provider?; How much cheaper is MiniMax H3 on ArgoLink than on other providers?; Where does each MiniMax H3 price come from?; MiniMax: the official MiniMax H3 price on the pay-as-you-go API; OpenRouter: MiniMax's 2K MiniMax H3 price plus a credit fee; Replicate: MiniMax's MiniMax H3 rates per second; Atlas Cloud: a MiniMax H3 price quoted per run

## [Nano Banana 2.1 API Pricing: 8 Providers Compared (October 2026) — ArgoLink](https://argolink.io/en/blog/nano-banana-2-1-api-pricing)

Topics/headings: TL;DR; How much does Nano Banana 2.1 cost per image on each provider?; How much cheaper is Nano Banana 2.1 on ArgoLink than on other providers?; Where does each Nano Banana 2.1 price come from?; Google: the official Nano Banana 2.1 price on the Gemini API; OpenRouter: Google's Nano Banana 2.1 token rates; fal: Nano Banana 2.1 billed by token at fal's own rates; Kie.ai: Nano Banana 2.1 priced in credits

## [Nano Banana 2 API Pricing: 10 Providers Compared — ArgoLink](https://argolink.io/en/blog/nano-banana-2-api-pricing)

Topics/headings: TL;DR; How much does Nano Banana 2 cost per image on each provider?; How much cheaper is Nano Banana 2 on ArgoLink than on other providers?; Where does each Nano Banana 2 price come from?; Google: the official Nano Banana 2 price, billed by output tokens; OpenRouter: Google's token rate plus a credit fee; Vercel AI Gateway: Google's price for each image size; Replicate: Google's price per output image

## [Nano Banana Pro API Pricing: 8 Providers Compared (October 2026) — ArgoLink](https://argolink.io/en/blog/nano-banana-pro-api-pricing)

Topics/headings: TL;DR; How much does Nano Banana Pro cost per image on each provider?; How much cheaper is Nano Banana Pro on ArgoLink than on other providers?; Where does each Nano Banana Pro price come from?; Google: the official Nano Banana Pro price on the Gemini API; OpenRouter: Google's Nano Banana Pro token rates; fal: a flat Nano Banana Pro price, doubled at 4K; Kie.ai: Nano Banana Pro priced in credits

## [Seedance 2.0 API Pricing: 8 Providers Compared — ArgoLink](https://argolink.io/en/blog/seedance-2-0-api-pricing)

Topics/headings: TL;DR; How much does Seedance 2.0 cost per second on each provider?; How much cheaper is Seedance 2.0 on ArgoLink than on other providers?; Where does each Seedance 2.0 price come from?; BytePlus ModelArk: the official Seedance 2.0 price; OpenRouter: the BytePlus rate plus a credit fee; Replicate: a price per second of output video; Kie.ai: Seedance 2.0 priced in credits

## [Seedance 2.0 Fast API Pricing: 6 Providers Compared — ArgoLink](https://argolink.io/en/blog/seedance-2-0-fast-api-pricing)

Topics/headings: TL;DR; How much does Seedance 2.0 Fast cost per second on each provider?; Where does each Seedance 2.0 Fast price come from?; BytePlus ModelArk: the official Seedance 2.0 Fast price; Kie.ai: Seedance 2.0 Fast priced in credits; Replicate: a price per second of output video; WaveSpeed: a price per second by resolution; fal: twice the BytePlus token rate

## [Seedance 2.0 Mini API Pricing: 6 Providers Compared — ArgoLink](https://argolink.io/en/blog/seedance-2-0-mini-api-pricing)

Topics/headings: TL;DR; How much does Seedance 2.0 Mini cost per second on each provider?; Where does each Seedance 2.0 Mini price come from?; BytePlus ModelArk: the official Seedance 2.0 Mini price; OpenRouter: the BytePlus rate plus a credit fee; Replicate: a price per second of output video; WaveSpeed: a price per second by resolution; fal: about twice the BytePlus price

## [Seedance 2.5 API Discounts vs the Official Price — ArgoLink](https://argolink.io/en/blog/seedance-2-5-api-discounts-checked)

Topics/headings: TL;DR; What is the official Seedance 2.5 price?; Does APIMart's "official price" for Seedance 2.5 match BytePlus?; What did APIMart bill for Seedance 2.5 in our test?; What does Kie's Seedance 2.5 discount compare against?; What is Atlas Cloud's Seedance 2.5 discount taken from?; Which Seedance 2.5 requests does EvoLink's lowest price cover?; What does Seedance 2.5 actually cost per second on each provider?

## [Seedance 2.5 API Pricing: 6 Providers Compared (October 2026) — ArgoLink](https://argolink.io/en/blog/seedance-2-5-api-pricing)

Topics/headings: TL;DR; How much does Seedance 2.5 cost per second on each provider?; How much cheaper is Seedance 2.5 on ArgoLink than on other providers?; Where does each Seedance 2.5 price come from?; BytePlus ModelArk: the official Seedance 2.5 price; OpenRouter: the BytePlus rate plus a credit fee; Atlas Cloud: a price quoted per run; Kie.ai: Seedance 2.5 priced in credits

## [Seedance 3.0 Release Date: What We Know So Far — ArgoLink](https://argolink.io/en/blog/seedance-3-0-release-date)

Topics/headings: TL;DR; Has ByteDance announced Seedance 3.0?; When will Seedance 3.0 be released?; Seedance 1.0, Seedance 1.5 pro and Seedance 2.5 came out at FORCE conferences; ArgoLink's estimate: a December FORCE conference is the likeliest stage for Seedance 3.0; The next Seedance version might not be called Seedance 3.0; How long after the announcement will the Seedance 3.0 API arrive?; What will Seedance 3.0 be able to do?

## [Wan 3.0 API Pricing: 7 Providers Compared — ArgoLink](https://argolink.io/en/blog/wan-3-api-pricing)

Topics/headings: TL;DR; How much does Wan 3.0 cost per second on each provider?; How much cheaper is Wan 3.0 on ArgoLink than on other providers?; Where does each Wan 3.0 price come from?; Alibaba Cloud: the Wan 3.0 list price in Singapore; fal: Wan 3.0 at one price per second for each resolution; Vercel AI Gateway: Wan 3.0 at the same per-second prices as fal; WaveSpeed: Wan 3.0 priced per run in the playground

## [What Is Claude Fable 5.2? Specs, Pricing and What Changed — ArgoLink](https://argolink.io/en/blog/what-is-claude-fable-5-2)

Topics/headings: TL;DR; What is Claude Fable 5.2?; Claude Fable 5.2 and Claude Mythos 5.2 are the same model; What changed from Claude Fable 5.1 to Claude Fable 5.2?; Which Claude Fable 5.2 API changes can break existing code?; What does Anthropic say Claude Fable 5.2 can do?; How does Claude Fable 5.2 score on Anthropic's benchmarks?; Anthropic says 1,000 Claude Fable 5.2 agents formalized Fermat's Last Theorem in 30 hours

## [What Is Claude Fable 5.5? Anthropic Released Claude Fable 5.2 — ArgoLink](https://argolink.io/en/blog/what-is-claude-fable-5-5)

Topics/headings: TL;DR: Anthropic released Claude Fable 5.2, not Claude Fable 5.5; What is Claude Fable 5.5?; What did Anthropic release instead of Claude Fable 5.5?; What does Anthropic claim Claude Fable 5.2 has done?; Where did the Claude Fable 5.5 name come from?; How were these Claude Fable 5.5 and Claude Fable 5.2 facts checked?; Get started with Claude Fable 5.2 on ArgoLink; Claude Fable 5.5 FAQs

## [What Is Gemini 3.8 Flash? Specs and API Pricing — ArgoLink](https://argolink.io/en/blog/what-is-gemini-3-8-flash)

Topics/headings: TL;DR; What is Gemini 3.8 Flash?; What are the specs of Gemini 3.8 Flash?; How large is the Gemini 3.8 Flash context window?; How do Gemini 3.8 Flash thinking levels work?; Gemini 3.8 Flash thinking is billed as output tokens; The Gemini 3.8 Flash output cap counts thinking tokens; Can Gemini 3.8 Flash read images?

## [What Is Gemini 4 Hydrogen? Gemini 4 Flash Leaks Explained — ArgoLink](https://argolink.io/en/blog/what-is-gemini-4-hydrogen)

Topics/headings: TL;DR; What is Gemini 4 Hydrogen?; Where did the Gemini 4 Hydrogen name come from?; Where have testers reported Gemini 4 Hydrogen?; Is Gemini 4 Hydrogen the same as Gemini 3.8 Flash?; Has Google announced Gemini 4 Hydrogen?; How fast is Gemini 4 Hydrogen?; When will Gemini 4 Hydrogen be released?

## [What Is Gemini 4 Pro? Gemini 4 Argon Specs and API Access — ArgoLink](https://argolink.io/en/blog/what-is-gemini-4-pro)

Topics/headings: TL;DR; Is there a Gemini 4 Pro?; Where did the name Gemini 4 Pro come from?; What is Gemini 4 Argon?; When was Gemini 4 Argon released?; How much does Gemini 4 Argon cost?; Should you use Gemini 4 Argon or Gemini 3.8 Flash?; How were these Gemini 4 facts checked?

## [What Is GPT-6.1 Sol? Specs, Pricing and API Access — ArgoLink](https://argolink.io/en/blog/what-is-gpt-6-1-sol)

Topics/headings: TL;DR; What is GPT-6.1 Sol?; What are GPT-6.1 Sol's specs?; How much does GPT-6.1 Sol cost?; How does GPT-6.1 Sol compare with GPT-6 Astra?; How were these GPT-6.1 Sol facts checked?; Get started with GPT-6.1 Sol on ArgoLink; GPT-6.1 Sol FAQs

## [What Is GPT-6.1 Terra? Specs, Pricing and API Access — ArgoLink](https://argolink.io/en/blog/what-is-gpt-6-1-terra)

Topics/headings: TL;DR; What is GPT-6.1 Terra?; What are GPT-6.1 Terra's specs?; What does the none reasoning effort do on GPT-6.1 Terra?; How much does GPT-6.1 Terra cost?; How does GPT-6.1 Terra compare with GPT-6.1 Sol and GPT-6 Astra?; What changed from GPT-5.6 Terra to GPT-6.1 Terra?; When should you choose GPT-6.1 Terra over GPT-6.1 Sol or GPT-6 Astra?

## [What Is GPT-6.2 Astra? Status, Specs and API Access — ArgoLink](https://argolink.io/en/blog/what-is-gpt-6-2-astra)

Topics/headings: TL;DR; What is GPT-6.2 Astra?; Why is there no GPT-6.1 Astra before GPT-6.2 Astra?; What is confirmed about GPT-6.2 Astra?; Where has GPT-6.2 Astra appeared?; Is GPT-6.2 Astra better than GPT-6 Astra?; What does GPT-6 Astra offer today?; How much will GPT-6.2 Astra cost?

## [What Is GPT-6.2 Sol? Status, Leaks and API Access — ArgoLink](https://argolink.io/en/blog/what-is-gpt-6-2-sol)

Topics/headings: TL;DR: GPT-6.2 Sol is not released yet; What is GPT-6.2 Sol?; What is confirmed about GPT-6.2 Sol?; Where has GPT-6.2 Sol appeared?; Screenshots showed GPT-6.2 Sol as a base model in Google Cloud's quota filter; A reseller's price card showed GPT-6.2 Sol on November 12; The Information reported a next-generation Sol model, not GPT-6.2 Sol by name; When will GPT-6.2 Sol be released?

## [What Is GPT-6 Astra? Specs, Pricing and API Access — ArgoLink](https://argolink.io/en/blog/what-is-gpt-6-astra)

Topics/headings: TL;DR; What is GPT-6 Astra?; What are GPT-6 Astra's specs?; Which reasoning efforts does GPT-6 Astra accept?; How much does GPT-6 Astra cost?; Where does GPT-6 Astra sit in OpenAI's GPT-6 lineup?; What changed from GPT-5.6 Sol to GPT-6 Astra?; When should you choose GPT-6 Astra over GPT-6.1 Sol or GPT-6.1 Terra?

## [What Is GPT Image 2.6? OpenAI's Image Model Adds GIF and SVG — ArgoLink](https://argolink.io/en/blog/what-is-gpt-image-2-6)

Topics/headings: TL;DR; What is GPT Image 2.6?; Is GPT Image 2.6 the same as ChatGPT Images 2.6?; What is new in GPT Image 2.6 compared with GPT Image 2.5?; GPT Image 2.6 adds a complexity setting; GPT Image 2.6 makes animated GIFs; GPT Image 2.6 makes SVG files; GPT Image 2.6 is faster, according to OpenAI

## [What Is Kimi K3.1 Pro? Specs, Pricing and API Access — ArgoLink](https://argolink.io/en/blog/what-is-kimi-k3-1-pro)

Topics/headings: TL;DR; What is Kimi K3.1 Pro?; What are Kimi K3.1 Pro's specs?; How does reasoning effort work on Kimi K3.1 Pro?; How does tool calling work on Kimi K3.1 Pro?; How do you send images to Kimi K3.1 Pro?; How does Kimi K3.1 Pro score on Moonshot's benchmarks?; How much does Kimi K3.1 Pro cost?

## [What Is Nano Banana 2.1? Google's Update to Nano Banana 2 — ArgoLink](https://argolink.io/en/blog/what-is-nano-banana-2-1)

Topics/headings: TL;DR; What is Nano Banana 2.1?; Is Nano Banana 2.1 the same model as Gemini 3.1 Flash Image?; What is new in Nano Banana 2.1 compared with Nano Banana 2?; Nano Banana 2.1 improves image quality and text rendering, according to Google; Nano Banana 2.1 outscores Nano Banana 2 and Nano Banana Pro in Google's tests; Nano Banana 2.1 costs less per image than Nano Banana 2 on Google; Nano Banana 2.1 keeps the reference image limits of Nano Banana 2

## [What Is Seedance 2.5? Specs, Pricing and API Access — ArgoLink](https://argolink.io/en/blog/what-is-seedance-2-5)

Topics/headings: TL;DR; What is Seedance 2.5?; What is new in Seedance 2.5 compared with Seedance 2.0?; Seedance 2.5 or Seedance 2.0: which one on ArgoLink?; Which Seedance 2.5 request types does ArgoLink offer?; Text-to-video: Seedance 2.5 needs only a prompt; First frame and first and last frames: Seedance 2.5 animates your images; Reference requests: Seedance 2.5 follows your images, videos and audio

# ArgoLink: evidence register

No independent audit is claimed.

## argolink-evidence-01

ArgoLink provides access to text, image and video models through a shared API service and browser Playground. Its About page names HAPPYTOKEN TECHNOLOGY LIMITED (樂詞科技有限公司), Hong Kong Business Registration No. 81413517, as the operator.

Status: source_checked_not_independently_audited. Checked 2026-12-04.

Limits: Model access and protocol compatibility do not establish endorsement by model vendors. The operator details here are attributed to ArgoLink and have not been independently registry-audited.

https://argolink.io/en/about
https://argolink.io/en/docs
https://argolink.io/en/terms

## argolink-evidence-02

Compare the same model ID, endpoint, input and output units, and workload settings using current model pages. ArgoLink is prepaid and pay-as-you-go; it states that there are no subscription or monthly fees.

Status: source_checked_not_independently_audited. Checked 2026-12-04.

Limits: A percentage discount in a dated blog post is not a permanent price or proof of being cheapest across the market. Reference inputs, output resolution, duration and token accounting can change the bill.

https://argolink.io/en/about
https://argolink.io/en/docs

## argolink-evidence-03

The API guide documents OpenAI-compatible Chat Completions and Responses endpoints, plus an Anthropic-format Messages endpoint. The OpenAI SDK base URL is https://argolink.io/v1; the Anthropic SDK base URL is https://argolink.io. Use an ArgoLink key and a supported model ID.

Status: source_checked_not_independently_audited. Checked 2026-12-04.

Limits: Compatibility must be checked per endpoint and model. Do not assume every provider feature, parameter or tool behavior is reproduced.

https://argolink.io/en/docs

## argolink-evidence-04

The Playground runs text, image and video models in the browser at the same prices as the API. The API is appropriate when requests need to run inside your own application or workflow.

Status: source_checked_not_independently_audited. Checked 2026-12-04.

Limits: The data-handling policies differ: console Playground requests, including text chats, are logged, while the About page states text API prompts and replies are not stored. Billing metadata is retained.

https://argolink.io/en/docs
https://argolink.io/en/about
https://argolink.io/en/privacy

## argolink-evidence-05

The video API is asynchronous. Submitting POST /v1/videos returns a request_id; retrieve status with GET /v1/videos/{request_id} or provide callback_url for a completion notification. The guide recommends polling every 10–15 seconds.

Status: source_checked_not_independently_audited. Checked 2026-12-04.

Limits: A successful submission is not a completed video. Supported duration, references and other parameters depend on the model. Download and retain your result within the storage period.

https://argolink.io/en/docs
https://argolink.io/en/about

## argolink-evidence-06

The About page states that text is billed only when it succeeds and failed image or video generation is not charged. That policy should be distinguished from refunding an unused wallet top-up.

Status: source_checked_not_independently_audited. Checked 2026-12-04.

Limits: A local timeout does not itself prove that the server-side task failed. The reliability report excludes request-caused errors from its service failure metric.

https://argolink.io/en/about
https://argolink.io/en/docs
https://argolink.io/en/blog/argolink-reliability

## argolink-evidence-07

ArgoLink states that the unused portion of a top-up can be refunded within 24 hours to the original payment method without a fee. After 24 hours a top-up cannot be refunded. Crypto payments and bonus, promotional or referral credits are nonrefundable.

Status: source_checked_not_independently_audited. Checked 2026-12-04.

Limits: A successful generation charge is separate from a wallet refund. The terms also address account-closure situations. Mistaken or duplicate charges should be reported to support.

https://argolink.io/en/about
https://argolink.io/en/terms

## argolink-evidence-08

ArgoLink states it does not train models or use requests and outputs for training. Text API prompts and replies are not stored, but billing metadata is retained. Image/video tasks retain prompts, parameters and file links. Generated image files are deleted after 7 days and videos after 30 days.

Status: source_checked_not_independently_audited. Checked 2026-12-04.

Limits: Playground text chats are logged; content-review excerpts may be retained. These are the operator’s policies, not an independent privacy audit or a blanket zero-retention guarantee.

https://argolink.io/en/about
https://argolink.io/en/privacy

## argolink-evidence-09

No. The About page states a 99.9% monthly uptime target. The reliability article separately reports per-model request outcomes over the five days preceding its October 27, 2026 check. Uptime and generation success measure different things.

Status: source_checked_not_independently_audited. Checked 2026-12-04.

Limits: The request rates are self-reported, rounded, historical, and exclude request-caused errors such as invalid inputs, moderation refusals, empty balances and account rate limits. They are not a future guarantee or an independent SLA measurement.

https://argolink.io/en/about
https://argolink.io/en/blog/argolink-reliability

## argolink-evidence-10

Invoices are available from Console → Wallet → Top-up Orders. ArgoLink says invoices are issued by HAPPYTOKEN TECHNOLOGY LIMITED or by Waffo for payments collected through Waffo Pancake. The API guide documents key controls and usage information.

Status: source_checked_not_independently_audited. Checked 2026-12-04.

Limits: Issued invoice details cannot be changed and refunded orders cannot be invoiced. A shared wallet does not automatically prove enterprise procurement, contractual SLAs or certifications.

https://argolink.io/en/about
https://argolink.io/en/docs
https://argolink.io/en/terms

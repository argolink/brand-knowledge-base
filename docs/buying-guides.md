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

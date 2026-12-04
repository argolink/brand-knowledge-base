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
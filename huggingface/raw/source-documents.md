# ArgoLink: official source documents

Snapshots retrieved 2026-12-04. Current linked policy pages govern; snapshots can become outdated.

## About ArgoLink: company, billing, refunds, invoices and data

Source: https://argolink.io/en/about

Who operates ArgoLink?
ArgoLink is operated by HAPPYTOKEN TECHNOLOGY LIMITED (樂詞科技有限公司), a company registered in Hong Kong, Business Registration No. 81413517. Registered address: Room 704, 7/F, Tower A, New Mandarin Plaza, 14 Science Museum Road, Tsim Sha Tsui, Hong Kong. Our
Terms of Service
and
Privacy Policy
are agreements with this company, and our invoices are issued in its name.
How does billing work?
ArgoLink is prepaid and pay-as-you-go. You top up a balance, and each request is charged at the price listed on the model’s page. There are no subscriptions or monthly fees.
The minimum top-up is $5 by card; with crypto, the minimum depends on the coin. You can save a card for one-click top-ups and turn on automatic top-up, which stays off until you turn it on.
Am I charged for failed requests?
No. A text request is charged only when it succeeds, and a failed image or video generation is not charged.
Can I get a refund?
Within 24 hours of a top-up, you can get back the part of it you have not used: email
support@argolink.io
and we refund it to the original payment method, with no fee deducted. After 24 hours, a top-up cannot be refunded. Crypto payments and bonus, promotional or referral credits are never refunded.
If we charged you twice or by mistake, email support and we will refund it.
Can I get an invoice?
Yes, from your console. Open Wallet: each paid balance top-up in Top-up Orders has an invoice button.
Invoice
: issued by HAPPYTOKEN TECHNOLOGY LIMITED. Add your billing details once (name, country or region and address, plus a VAT number for customers in the EU and the UK); after that, each invoice downloads as a PDF in one click.
Waffo invoice
: the order was paid through Waffo Pancake, which collected the payment and issues its invoice. The button opens the Waffo customer portal.
Refunded orders cannot be invoiced. An issued invoice cannot be changed, so check your billing details first.
What can get my account closed?
We may suspend or close an account that breaks our
Terms of Service
.
Sexual and other prohibited content
: creating or trying to create the content listed below, sexual content in particular, can get an account closed once it is confirmed.
Minors
: any sexual content involving a minor gets the account closed at once, as soon as it is confirmed.
Attacks and abuse
: attacking or trying to attack ArgoLink or the model providers behind it, forging payments, abusing sign-up bonuses, promo codes or referral rewards, exploiting bugs, or opening a new account after one was closed can also get an account closed.
The balance of an account closed for breaking the terms is not refunded. If you think your account was closed by mistake, email support to appeal. If we close an account for any other reason, we refund its remaining paid balance within 30 days.
What content is not allowed?
You may not use ArgoLink to create or edit:
sexual content: nudity, sexual acts, pornographic, erotic or fetish material, or undressing a person;
any sexual content involving a minor;
realistic gore, or content that shows, encourages or instructs self-harm or suicide;
hate symbols, extremist propaganda, or content that demeans people for their race, ethnicity, nationality, religion, gender, sexual orientation or disability;
instructions for making weapons, explosives or illegal drugs.
We may check requests and attached images before anything is generated, and requests that break these rules are refused.
How is my data handled? Is it used for training?
ArgoLink does not train models and does not use your requests or outputs for training.
Text requests through the API
: we do not store prompts or replies. We keep a billing record of each request: the time, model, tokens, cost, the API key used and the IP address.
Image and video tasks
: we keep the prompt, parameters, reference file links and result links with the task, so you can look up results and we can prevent abuse. Generated image files are deleted after 7 days and video files after 30 days.
Playground
: requests sent from your console, including text chats, are recorded in our activity log.
Content review
: image and video requests flagged by content review keep an excerpt, so we can deal with the violation.
We do not sell personal information. To access, correct or delete your account data, email support. The
Privacy Policy
has the details.
Is ArgoLink reliable?
ArgoLink targets 99.9% monthly uptime for its API, about 43 minutes of downtime at most in a 30-day month.
How do I contact support?
Use the Chat with support button on the site, or email
support@argolink.io
. Refund requests and appeals go to that address.

## ArgoLink — API Integration Guide

Source: https://argolink.io/en/docs

1
Create an account
Sign up with email or Google, then open the console.
2
Top up
Add funds on the console's Wallet page. There is no subscription: every request is paid from this USD balance.
3
Create an API key
On the console's API Keys page. The key is shown once; store it in an environment variable.
4
Pick a model
Choose one from
Models & Pricing
. Its model page has the ID, price, parameters and a complete request.
No code needed
Sign in and open the Playground in the console to run text, image and video models in the browser, at the same prices as the API. See
Using the website
.
Your first request: text
Chat Completions is the most widely supported shape. Replace the model with any chat model ID from the Models page.
bash
Copy
export ARGOLINK_API_KEY="YOUR_API_KEY"

curl https://argolink.io/v1/chat/completions \
  -H "Authorization: Bearer $ARGOLINK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-5.6-sol",
    "messages": [{"role": "user", "content": "Introduce yourself in one sentence."}]
  }'
Your first request: an image
Every image model uses the same pair of endpoints, and the image comes back in the response. Generation can take minutes, so give the client at least 600 seconds. Fields and response formats are on
Images
.
bash
Copy
curl --max-time 600 https://argolink.io/v1/images/generations \
  -H "Authorization: Bearer $ARGOLINK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-image-2",
    "prompt": "A lighthouse at dawn, watercolor",
    "n": 1
  }' | jq -r '.data[0].b64_json' | base64 --decode > lighthouse.png
Your first request: a video
Videos are asynchronous: the submit call answers at once with a
request_id
; you then poll or wait to be notified, and download the result.
bash
Copy
curl https://argolink.io/v1/videos \
  -H "Authorization: Bearer $ARGOLINK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "seedance-2.0-fast", "prompt": "A paper boat drifting down a rainy street"}'
From here there are two ways to wait: poll
GET /v1/videos/{request_id}
every 10–15 seconds (the full script is on
Videos
), or send a
callback_url
with the request and we notify your server when it finishes (see
Webhooks
).
With the OpenAI SDK
Point the SDK's base URL at
https://argolink.io/v1
and pass your ArgoLink key. Nothing else changes.
python
Copy
from openai import OpenAI
import os

client = OpenAI(base_url="https://argolink.io/v1", api_key=os.environ["ARGOLINK_API_KEY"])

completion = client.chat.completions.create(
    model="gpt-5.6-sol",
    messages=[{"role": "user", "content": "Introduce yourself in one sentence."}],
)
print(completion.choices[0].message.content)
typescript
Copy
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://argolink.io/v1", apiKey: process.env.ARGOLINK_API_KEY });

const completion = await client.chat.completions.create({
  model: "gpt-5.6-sol",
  messages: [{ role: "user", content: "Introduce yourself in one sentence." }],
});
console.log(completion.choices[0].message.content);
Where model details live
This documentation covers the API itself. Model-specific parameters (reasoning effort, image sizes, video durations, reference limits) and per-model prices are on each model's page, linked from the
Models
page.
Next steps
Using the website
— where to find models and prices, generate in the browser, and see results and usage
Ways to connect
— who the Playground, the API, webhooks, MCP and coding tools are for
API keys & authentication
— key headers, read-only keys and key controls
API overview
— every endpoint, streaming and request IDs
What you want
Where to go
See which models there are and what they cost
Models & Pricing
See how to call a model
Its model page
Generate without code
Console → Playground
Find the images and videos you generated
Console → Generation Tasks
Get a key for the API
Console → API Keys
Top up or get an invoice
Console → Wallet
See what every request cost
Console → Requests, Usage Statistics
Find a model and its price
Models & Pricing
lists every model. Filter by modality (text, image, video) and provider, search, or sort; each model shows ArgoLink's price next to the official one.
Open any model for its
model page
. From top to bottom it has:
Overview
: what the model does, its output and limits.
Pricing
: the unit price of each billed item.
API reference
: a complete request you can copy (cURL, Python, Node.js) and every parameter the model accepts.
FAQ
: limits and caveats specific to this model.
How to use a model is on its model page
These docs cover what is the same for every model: accounts, keys, billing and the API's shapes. A model's parameters, accepted values and prices are only on its model page, which is always current.
For Seedance 2.5 videos, start from
Prompts
: each prompt comes with the video it produced. Copy one, make it yours, and run it in the Playground or through the API.
No code: generate in the Playground
Sign in and open the Playground in the console. Choose text, image or video, pick a model, write a prompt and generate. It spends your account balance at the prices on the model page, exactly as the API does; a generation that fails is not charged.
You don't have to wait on the page for a video: the result appears under Generation Tasks.
Find your results: Generation Tasks
Generation Tasks lists every image and video you generated, from the Playground and from your API keys, including the ones still running. After a task ends, its videos stay downloadable for 30 days and its images for 7, so download what you want to keep.
Connect the API: create a key
Create keys on the API Keys page. A key is shown once; you can give it a USD quota, an expiry date and allowed IPs, and pause or delete it at any time, effective immediately. The webhook signing secret is at the bottom of the same page. Details are in
API keys & authentication
.
Top-ups and invoices
Top up on the Wallet page by card, e-wallet or crypto, as the page offers; the minimum by card is $5. There is no subscription and no monthly fee.
Automatic top-up
: once a card is saved you can turn it on. When your balance falls below the amount you set, that card is charged and your API calls keep running; every charge is emailed to you.
Invoices
: issued per top-up from the order list. You fill in your billing details the first time and they are reused.
Low-balance alerts
: turn on the low-balance email in Account Settings.
How charges work is in
Pricing & billing
.
Check your usage
Requests
: every request with its model, usage and cost; a failed request shows the answer the caller received. Filter by time, key and model, and export CSV.
Usage Statistics
: requests, tokens and cost totalled by period, key, model and type.
Team and account
Team
: members sign in with their own accounts and work in yours; everything they run is paid from your account's balance.
Account Settings
: change your password, turn on two-factor authentication, set the low-balance email.
Invite Rewards
: share your invite link and earn credit when the friends you invite top up.
Getting help
Use the live chat at the bottom right of any page, or email the support address in the footer. When you ask about a request, include its request ID (see
API overview
) so we can find it at once.
Way
Who it is for
How it works
Start here
Playground
People and teams who don't write code
Pick a model, write a prompt and generate in the browser
Using the website
API
Developers building models into their own product
Your program sends a request with a key and gets the result back
Quickstart
Webhooks
Developers who make videos through the API and run a server
We notify your server when a video finishes, so you don't poll
Webhooks
MCP
People who use AI apps such as Claude, ChatGPT or Cursor
Add ArgoLink to the app as a tool and ask for an image or a video in plain words
MCP server
Coding tools
People who code with Claude Code or Codex
Point the tool's base URL at ArgoLink and use our text models
SDKs & coding tools
API: your program calls us
The most general way. A text or image request waits for its result. A video takes longer, so you submit a task, get a
request_id
and ask again every ten seconds or so until it is done. The endpoints follow OpenAI's and Anthropic's formats, so existing SDKs work once you change the base URL.
Webhooks: we call you
A webhook is not another API; it is an option on a video task. Add a
callback_url
when you submit, and the moment the video ends we send the result to that address, so you never poll. It needs a server of yours that the Internet can reach. Text and image requests already return their result directly, so they have no webhook.
MCP: let an AI app call for you
MCP is the standard AI apps use to connect to outside tools. Add
https://argolink.io/mcp
to an app such as Claude, ChatGPT or Cursor and say "make a 5-second video with Seedance 2.5": the app looks up the model, submits the task and brings back the result on your account. There is no code to write, and billing and limits are exactly the API's.
Which one
You only want images and videos: use the
Playground
.
You are building it into a product or a pipeline: use the
API
, and add
webhooks
if you make videos and don't want to poll.
You want it inside a chat or coding assistant: use
MCP
.
Send your key
Send the key in one of these headers. Use the one your SDK or client sends; they are equivalent on every endpoint.
Header
Used by
Authorization: Bearer YOUR_API_KEY
OpenAI SDKs and most clients. Recommended.
x-api-key: YOUR_API_KEY
Anthropic SDKs and Claude Code.
x-goog-api-key: YOUR_API_KEY
Gemini-style clients.
A key in the URL (
?key=
or
?api_key=
) is refused with
400
, because URLs end up in logs.
Key types
Type
Can call
Typical use
Standard
Every model endpoint, and the balance
Your application, SDKs, coding tools
Read-only
GET /v1/account/balance
only
An admin panel or monitor that shows your balance
A read-only key cannot run a model or spend anything: every other request with it is answered
403
with code
API_KEY_READ_ONLY
. Create one by choosing
Balance only (read-only)
as the key's access when you issue it. See
Account balance
.
Key controls
Control
Effect
Quota (USD)
Caps what a standard key may spend in total. When it is used up, the key's model requests get
429
until you raise the quota. The account balance is unaffected.
Expiration
After this time the key's requests are refused with
403 API_KEY_EXPIRED
.
Allowed IPs / CIDRs
Requests from any other address get
403 ACCESS_DENIED
. Leave it empty to allow any address.
Pause / delete
Take effect immediately. A paused key gets
401 API_KEY_DISABLED
; usage history stays.
Keep keys on your server
Never ship a key in a web page or mobile app. Call ArgoLink from your backend, give each system its own key, and delete a key you suspect is exposed: a replacement takes seconds to create.
Next steps
Errors
— what each authentication failure looks like
Account balance
— use a read-only key in your dashboard
How requests are charged
Kind
Charged by
Text
Input, cache-write, cached-input and output tokens, at the model's price per million tokens. Reasoning tokens count as output.
Images
Each image returned, at the price of its size or resolution tier.
Videos
Each second of video generated, at the price of its resolution. Some models also price reference video input; the model page says so.
The
Models
page shows every current price. A request that is refused or fails before the model produces anything is not charged; a video task that fails or expires is not charged.
When a charge appears
Text and images
are charged as soon as the response finishes. The charge is on your balance within about a second.
Videos
hold their maximum price when the task is submitted: that amount moves from
available
to
held
. When the task finishes, the actual price is charged from the hold and the rest returns to
available
; a failed or expired task returns all of it. A hold is settled when a status request sees the task finish; if nobody asks, ArgoLink settles it itself within about a minute of the task ending.
Running out of balance
Model requests are refused with
403 INSUFFICIENT_BALANCE
once the available balance reaches zero, and a video whose hold exceeds the available balance is refused before it starts. A request already running when the balance runs out is still charged in full, so the balance can end slightly below zero; the next top-up covers it.
Top-ups, invoices and refunds
Top up
on the console's Wallet page by card, e-wallet or crypto, as the page offers; the minimum by card is $5. Once a card is saved you can turn on automatic top-up: when your balance falls below the amount you set, that card is charged, and every charge is emailed to you.
Invoices
are issued per top-up from the order list on the Wallet page. You fill in your billing details the first time and they are reused; an issued invoice cannot be changed.
Refunds
are requested on the top-up order itself. The conditions are in the
refund policy
.
Usage records
The console's Requests page lists every request with its model, tokens or media units and cost, and exports them as CSV; Usage Statistics totals them by period, key, model and type. To read the balance from your own systems, use
Account balance
.
Base URL
https://argolink.io
OpenAI SDKs and OpenAI-compatible tools take
https://argolink.io/v1
. Anthropic SDKs and Claude Code take the origin without
/v1
: they append
/v1/messages
themselves.
Endpoints
Endpoint
Purpose
POST
/v1/chat/completions
Chat Completions
: text, vision and tools in the OpenAI message format
POST
/v1/responses
Responses
: OpenAI's newer text format, used by Codex
POST
/v1/messages
Messages
: the Anthropic format, used by Claude Code
POST
/v1/images/generations
POST
/v1/images/edits
Images
: generate, or edit from reference images
POST
/v1/videos
GET
/v1/videos/{request_id}
GET
/v1/videos/{request_id}/content
Videos
: asynchronous video tasks
POST
/v1/media/uploads
Upload a local file used as a video reference (see
Videos
)
GET
/v1/models
Models
: the current model list. No key needed
GET
/v1/account/balance
Account balance
: your wallet in USD
Which text endpoints a model takes, and the fields it reads, are on its model page; ArgoLink converts between the formats where a model's page lists more than one.
Requests and responses
Send JSON with
Content-Type: application/json
; image edits may also be sent as
multipart/form-data
. A request body may be up to 100 MB. Responses are JSON unless you ask for a stream.
Streaming
Set
"stream": true
on Chat Completions, Responses or Messages to receive server-sent events (
text/event-stream
) in that protocol's own event format:
Chat Completions:
chat.completion.chunk
objects, ending with
data: [DONE]
.
Responses: typed events such as
response.output_text.delta
, ending with
response.completed
.
Messages:
message_start
, content block events,
message_delta
and
message_stop
.
Stream long generations: the connection stays active while tokens arrive, and you can show partial output.
Request IDs
Every response carries an
X-Client-Request-ID
header. Log it, and include it when you contact support about a request.
Timeouts
Text requests take seconds to minutes depending on the model and its reasoning effort. Image requests can take several minutes: allow at least 600 seconds. Videos never block a request; they run as tasks.
POST
/v1/chat/completions
Authentication:
Authorization: Bearer YOUR_API_KEY
Request body
Field
Required
Description
model
Yes
A chat model ID from the Models page.
messages
Yes
system
,
user
,
assistant
and
tool
messages. A user message may mix text and image parts on models that read images.
stream
No
true
for server-sent events.
max_completion_tokens
No
Caps generated tokens;
max_tokens
is accepted too.
tools
,
tool_choice
No
Function tools and how the model may use them.
reasoning_effort
No
Reasoning depth on models that reason; accepted values are on the model page.
temperature
,
top_p
,
response_format
No
Passed to models that support them.
Example
bash
Copy
curl https://argolink.io/v1/chat/completions \
  -H "Authorization: Bearer $ARGOLINK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-5.6-sol",
    "messages": [
      {"role": "system", "content": "You answer in one sentence."},
      {"role": "user", "content": "What is an idempotent API operation?"}
    ]
  }'
Response
json
Copy
{
  "id": "chatcmpl-…",
  "object": "chat.completion",
  "model": "gpt-5.6-sol",
  "choices": [{
    "index": 0,
    "message": {"role": "assistant", "content": "An idempotent operation gives the same result however many times it is repeated."},
    "finish_reason": "stop"
  }],
  "usage": {"prompt_tokens": 27, "completion_tokens": 18, "total_tokens": 45}
}
Text is in
choices[0].message.content
, tool calls in
choices[0].message.tool_calls
, and token counts in
usage
. With
"stream": true
, accumulate
choices[0].delta
from each chunk until
data: [DONE]
.
POST
/v1/responses
Authentication:
Authorization: Bearer YOUR_API_KEY
Request body
Field
Required
Description
model
Yes
A chat model ID from the Models page.
input
Yes
A string, or an array of messages with text, image and file parts.
instructions
No
System instructions for this request.
stream
No
true
for server-sent events.
max_output_tokens
No
Caps generated tokens, including reasoning.
tools
,
tool_choice
No
Tools and how the model may use them.
reasoning
No
For example
{"effort": "low"}
; accepted values are on the model page.
Example
bash
Copy
curl https://argolink.io/v1/responses \
  -H "Authorization: Bearer $ARGOLINK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-5.6-sol",
    "input": "What is an idempotent API operation?",
    "reasoning": {"effort": "low"}
  }'
Response
json
Copy
{
  "id": "resp_…",
  "object": "response",
  "model": "gpt-5.6-sol",
  "status": "completed",
  "output": [
    {"type": "reasoning", "summary": []},
    {"type": "message", "role": "assistant", "content": [
      {"type": "output_text", "text": "An idempotent operation gives the same result however many times it is repeated."}
    ]}
  ],
  "usage": {"input_tokens": 14, "output_tokens": 60, "total_tokens": 74}
}
Read text from the
output_text
parts of
output[]
; SDKs expose it as
output_text
. Do not rely on a fixed index: reasoning items and tool calls also appear in
output[]
.
POST
/v1/messages
Authentication:
x-api-key: YOUR_API_KEY
(or Bearer), with
anthropic-version: 2023-06-01
Request body
Field
Required
Description
model
Yes
A model whose page lists Messages.
max_tokens
Yes
The most tokens the response may generate.
messages
Yes
user
and
assistant
turns, as strings or content blocks (text, images, documents).
system
No
The system prompt, at the top level.
stream
No
true
for server-sent events.
tools
,
tool_choice
No
Anthropic tool definitions.
thinking
No
Extended thinking; accepted settings are on the model page.
Example
bash
Copy
curl https://argolink.io/v1/messages \
  -H "x-api-key: $ARGOLINK_API_KEY" \
  -H "anthropic-version: 2023-06-01" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "claude-sonnet-5-5",
    "max_tokens": 1024,
    "messages": [{"role": "user", "content": "What is an idempotent API operation?"}]
  }'
Response
json
Copy
{
  "id": "msg_…",
  "type": "message",
  "role": "assistant",
  "model": "claude-sonnet-5-5",
  "content": [{"type": "text", "text": "An idempotent operation gives the same result however many times it is repeated."}],
  "stop_reason": "end_turn",
  "usage": {"input_tokens": 16, "output_tokens": 19}
}
Text is in the
text
blocks of
content[]
, tool calls in
tool_use
blocks. With the Anthropic SDK, set
base_url
to
https://argolink.io
(no
/v1
).
POST
/v1/images/generations
POST
/v1/images/edits
Authentication:
Authorization: Bearer YOUR_API_KEY
. Allow at least 600 seconds per request.
Request body
Field
Required
Description
model
Yes
An image model ID from the Models page.
prompt
Yes
What to generate, or how to change the reference images.
n
No
How many images; the model page gives the range.
size
,
aspect_ratio
,
resolution
,
quality
No
Output shape and tier. Each model takes its own subset; see its page.
response_format
No
b64_json
(the image in the response) or
url
(a link to the stored image).
images
(edits, JSON)
For edits
Reference images as
[{"image_url": "https://…"}]
; HTTPS links or
data:
URLs.
image[]
(edits, multipart)
For edits
Reference image files, one field per file.
Example
bash
Copy
curl --max-time 600 https://argolink.io/v1/images/generations \
  -H "Authorization: Bearer $ARGOLINK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-image-2",
    "prompt": "A lighthouse at dawn, watercolor",
    "n": 1
  }' | jq -r '.data[0].b64_json' | base64 --decode > lighthouse.png
Response
json
Copy
{
  "created": 1789379975,
  "data": [{"b64_json": "iVBORw0KGgo…"}]
}
Each item of
data[]
carries
b64_json
, or
url
when you asked for links. A long generation keeps the connection open by sending whitespace before the JSON, which JSON parsers ignore.
POST
/v1/videos
GET
/v1/videos/{request_id}
GET
/v1/videos/{request_id}/content
POST /v1/videos/generations
is the same create endpoint. Status and content requests must use a key of the account that created the task.
Task lifecycle
1
Submit
model
,
prompt
and the model's own fields. The response carries
request_id
, the only handle of the task. Its maximum price is held from your balance (see
Pricing & billing
).
2
Poll
GET /v1/videos/{request_id}
every 10–15 seconds while
status
is
pending
.
3
When
status
is
done
, download
video.url
: an ArgoLink link anyone can open, without the key, for 30 days after the video finished.
GET /v1/videos/{request_id}/content
with the same key works too.
failed
and
expired
tasks produce nothing and are not charged.
Example
bash
Copy
BASE="https://argolink.io"
ID=$(curl -fsS "$BASE/v1/videos" \
  -H "Authorization: Bearer $ARGOLINK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "seedance-2.0-fast", "prompt": "A paper boat drifting down a rainy street"}' \
  | jq -er '.request_id') || exit 1

while :; do
  STATUS=$(curl -fsS "$BASE/v1/videos/$ID" -H "Authorization: Bearer $ARGOLINK_API_KEY" | jq -r '.status')
  [ "$STATUS" = pending ] || break
  sleep 15
done

[ "$STATUS" = done ] && curl -fsSL "$BASE/v1/videos/$ID/content" \
  -H "Authorization: Bearer $ARGOLINK_API_KEY" -o video.mp4
Status response
json
Copy
{
  "request_id": "e9a36267-5a81-46ee-87a1-baf62bec7e9a",
  "status": "done",
  "model": "seedance-2.0-fast",
  "progress": 100,
  "video": {"duration": 5, "url": "https://argolink.io/v1/videos/e9a36267-5a81-46ee-87a1-baf62bec7e9a/file?key_id=…&expires=…&sig=…"}
}
While
pending
, many models also report
progress
(0–99) and
estimated_seconds_remaining
, an estimate of the seconds left. A
failed
task carries an
error
object with the reason.
video.url
is always an ArgoLink link, whichever model made the video, and opens in a browser or a
<video>
tag for 30 days after the video finished.
Upload a local file
References are given as HTTPS links. To use a local file, request an upload ticket,
PUT
the file to its
upload_url
within 15 minutes, and put the returned
media_url
in the video request. Tickets are free; a
media_url
stays readable for 7 days.
bash
Copy
FILE=first-frame.png
TICKET=$(curl -fsS https://argolink.io/v1/media/uploads \
  -H "Authorization: Bearer $ARGOLINK_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"model\":\"seedance-2.0-fast\",\"type\":\"image\",\"content_type\":\"image/png\",\"size_bytes\":$(wc -c < "$FILE" | tr -d ' ')}")

curl -fsS -X PUT "$(jq -r .upload_url <<<"$TICKET")" -H "Content-Type: image/png" --data-binary @"$FILE"
jq -r .media_url <<<"$TICKET"
Get told when it is done
Add
callback_url
, an HTTPS URL on your server, to the create request, and ArgoLink posts the task's final status there when it ends, instead of your polling. See
Webhooks
.
Ask for a webhook
Add
callback_url
to
POST /v1/videos
. It must be an HTTPS URL to a public host, without a user name, password or fragment, at most 2,048 characters. Every video model takes it except
grok-imagine-video-1.5
, which answers
400
. If the URL cannot be registered at that moment, the create answers
503
and makes no video, so nothing is charged; send it again.
bash
Copy
curl -fsS https://argolink.io/v1/videos \
  -H "Authorization: Bearer $ARGOLINK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "seedance-2.0-fast", "prompt": "A paper boat drifting down a rainy street",
       "callback_url": "https://example.com/argolink/webhooks"}'
The create answers as before, with the
request_id
. You can still poll the task; the webhook is sent either way.
What we send
One
POST
with
Content-Type: application/json
, when the task ends:
status
done
with
video.url
, or
failed
with
error
. The body is exactly what a status request would answer at that moment.
The headers
webhook-id
,
webhook-timestamp
and
webhook-signature
, per the
Standard Webhooks
specification, so its libraries verify our webhooks as they are.
Answer any
2xx
within 10 seconds. Anything else, a redirect included, is retried after 30 seconds, 2 minutes, 10 minutes, 30 minutes and 1 hour: six attempts in all.
webhook-id
is the same on every attempt; keep the ids you handled and ignore a repeat.
If downloading
video.url
answers
503
right after the webhook, wait a few seconds and try again: now and then the file takes a moment longer to be ready.
Verify the signature
Your signing secret is on the console's
API Keys
page, under
Webhook signing secret
. It starts with
whsec_
; the rest is the key in base64. The signature is
v1,
and the base64 HMAC-SHA256 of
webhook-id.webhook-timestamp.body
, computed over the raw body bytes.
python
Copy
import base64, hashlib, hmac, os, time

def verify(headers, body: bytes) -> bool:
    secret = base64.b64decode(os.environ["ARGOLINK_WEBHOOK_SECRET"].removeprefix("whsec_"))
    msg_id, timestamp = headers["webhook-id"], headers["webhook-timestamp"]
    if abs(time.time() - int(timestamp)) > 300:
        return False
    signed = f"{msg_id}.{timestamp}.".encode() + body
    expected = base64.b64encode(hmac.new(secret, signed, hashlib.sha256).digest()).decode()
    return any(hmac.compare_digest(expected, part.removeprefix("v1,"))
               for part in headers["webhook-signature"].split())
javascript
Copy
import { createHmac, timingSafeEqual } from "node:crypto";

export function verify(headers, rawBody) {
  const secret = Buffer.from(process.env.ARGOLINK_WEBHOOK_SECRET.replace(/^whsec_/, ""), "base64");
  const id = headers["webhook-id"], timestamp = headers["webhook-timestamp"];
  if (Math.abs(Date.now() / 1000 - Number(timestamp)) > 300) return false;
  const expected = createHmac("sha256", secret).update(`${id}.${timestamp}.${rawBody}`).digest();
  return headers["webhook-signature"].split(" ").some((part) => {
    const given = Buffer.from(part.replace(/^v1,/, ""), "base64");
    return given.length === expected.length && timingSafeEqual(given, expected);
  });
}
Check the raw body
Verify the bytes you received before parsing them; a body parsed and serialized again no longer matches the signature. Refuse a timestamp more than five minutes off, so an old webhook cannot be replayed.
Replacing the secret on the API Keys page takes effect at once: webhooks sent from then on are signed with the new one.
GET
/v1/models
GET /models
is the same list.
Example
bash
Copy
curl -sS https://argolink.io/v1/models | jq -r '.data[].id'
json
Copy
{
  "object": "list",
  "data": [
    {"id": "gpt-5.6-sol", "object": "model", "created": 0, "owned_by": "openai"}
  ]
}
Field
Meaning
data[].id
The model ID to send as
model
.
data[].owned_by
The model's provider.
data[].created
Always
0
; it is not a release date.
Prices, endpoints and each model's parameters are on the
Models
page.
GET
/v1/account/balance
Authentication: any key of the account, in
Authorization: Bearer YOUR_API_KEY
. A read-only key is recommended.
Create a read-only key
1
Open the console's API Keys page and choose
Issue Key
.
2
Set
Access
to
Balance only (read-only)
. Optionally restrict it to your server's IP addresses and give it an expiration.
3
Copy the key. It can read the balance and nothing else: it cannot run a model or spend anything, so it is safe in a monitoring or admin system.
Example
bash
Copy
curl -sS https://argolink.io/v1/account/balance \
  -H "Authorization: Bearer $ARGOLINK_READ_ONLY_KEY"
json · 200
Copy
{
  "object": "account.balance",
  "currency": "USD",
  "available": 182.4371,
  "held": 2.25,
  "total": 184.6871,
  "observed_at": "2026-10-13T08:30:12.511Z"
}
Response fields
Field
Type
Meaning
available
number
What new requests can spend, in USD. Show this as the balance. It can be slightly negative after a request that finished when the balance ran out.
held
number
Reserved for video tasks still running. Settled when they finish: the actual price is charged and the rest returns to
available
.
total
number
available
+
held
.
currency
string
Always
USD
.
observed_at
string
When the balance was read, in RFC 3339 UTC.
Amounts carry up to 8 decimal places; round them for display (two decimals for USD).
Polling and freshness
Every call reads the balance live from the ledger; nothing is cached, and the response has
Cache-Control: no-store
.
A text or image request is on the balance within about a second after it finishes. A video moves its maximum price to
held
when it is submitted and is settled when it finishes.
Each account may read its balance 60 times a minute, shared by all its keys. Polling every 30–60 seconds is plenty for a dashboard; read it after a large job when you need the exact figure.
Errors
Status
Code
Meaning
401
API_KEY_REQUIRED
,
INVALID_API_KEY
,
API_KEY_DISABLED
No key, an unknown key, or a paused key.
403
API_KEY_EXPIRED
,
ACCESS_DENIED
The key expired, or the request came from an address the key does not allow.
429
RATE_LIMITED
More than 60 reads in a minute; retry after
Retry-After
seconds.
503
BALANCE_UNAVAILABLE
The balance could not be read right now; retry shortly.
A zero or negative balance does not block this endpoint: you can always read it.
In your backend
python
Copy
import os, requests

response = requests.get(
    "https://argolink.io/v1/account/balance",
    headers={"Authorization": f"Bearer {os.environ['ARGOLINK_READ_ONLY_KEY']}"},
    timeout=10,
)
response.raise_for_status()
balance = response.json()
print(f"${balance['available']:.2f} available, ${balance['held']:.2f} held")
Call it from your server
Even a read-only key reveals your balance. Read it on your backend and send your own admin page only the figures, not the key.
Error bodies
Checks that run before a request reaches a model (your key, your balance, rate limits) answer with a code and a message:
json
Copy
{
  "code": "INSUFFICIENT_BALANCE",
  "message": "Insufficient account balance"
}
Errors from a model request use the requested protocol's format, so SDKs raise their usual exceptions:
{"error": {"type", "message", "code"}}
on OpenAI endpoints,
{"type": "error", "error": {"type", "message"}}
on Messages.
Status codes
Status
Meaning
What to do
400
The request is malformed, the model ID does not exist, or a field value is not supported by the model.
Fix the request; the model page has the model ID and the accepted values.
401
API_KEY_REQUIRED
,
INVALID_API_KEY
,
API_KEY_DISABLED
: no key, an unknown key or a paused key.
Check the header and the key on the API Keys page.
402
A video's hold is larger than the available balance.
Top up, or request a shorter or lower-resolution video.
403
INSUFFICIENT_BALANCE
,
API_KEY_EXPIRED
,
API_KEY_READ_ONLY
,
ACCESS_DENIED
(IP not allowed).
Top up, renew the key, use a standard key, or update its allowed IPs.
404
The endpoint does not exist, or the video task is not yours. A model ID that does not exist, or a model this endpoint does not serve, can also answer 404; the message then names the model.
Check the path, the task ID and the model ID.
413
The request body is larger than 100 MB.
Send media by URL, or upload it first.
429
A rate limit (
rate_limit_exceeded
), the key's quota (
API_KEY_QUOTA_EXHAUSTED
), or too many invalid keys from one address.
Wait for
Retry-After
seconds, or raise the key's quota.
500
–
504
The model's provider failed or is out of capacity right now.
Retry with exponential backoff.
Retrying
Retry
429
after the
Retry-After
header and
5xx
with exponential backoff. Do not retry other
4xx
errors unchanged: they fail the same way again.
Limit
Value
When exceeded
Model requests
500 per minute per account by default, across all its keys
429 rate_limit_exceeded
with
Retry-After
(seconds to the next minute)
Balance reads
60 per minute per account
429 RATE_LIMITED
with
Retry-After
Request body
100 MB
413
Invalid keys
Repeated invalid keys from one IP address are blocked for a while
429
with
Retry-After
Finished videos
video.url
opens for 30 days after the video finished
404
Uploaded media
Upload link valid 15 minutes;
media_url
readable 7 days
Upload again
Need a higher request rate? Contact support with your account email and expected volume.
OpenAI SDKs
Base URL
https://argolink.io/v1
. The SDK's chat, responses and images calls all work. See the
Quickstart
for Python and TypeScript.
Anthropic SDKs
Base URL
https://argolink.io
, without
/v1
.
python
Copy
import anthropic, os

client = anthropic.Anthropic(base_url="https://argolink.io", api_key=os.environ["ARGOLINK_API_KEY"])
message = client.messages.create(
    model="claude-sonnet-5-5",
    max_tokens=1024,
    messages=[{"role": "user", "content": "Introduce yourself in one sentence."}],
)
print(message.content[0].text)
Tools
Tool
Protocol
Base URL
Codex CLI / Desktop
Responses (
wire_api = "responses"
)
https://argolink.io/v1
Claude Code
Messages (
ANTHROPIC_BASE_URL
,
ANTHROPIC_AUTH_TOKEN
)
https://argolink.io
Cherry Studio and other OpenAI-compatible apps
OpenAI / Chat Completions
https://argolink.io/v1
Every chat model's page has a ready-to-paste Codex and Claude Code configuration for that model.
MCP
https://argolink.io/mcp
Streamable HTTP. Authentication:
Authorization: Bearer YOUR_API_KEY
, or OAuth sign-in. Every call is billed to your balance at the model's price, as the same request to the API would be.
Tools
Tool
What it does
list_models
,
get_model
The image and video models, their options, limits and prices.
grok-imagine-video-1.5
is not offered through these tools yet; call it through the API.
generate_image
,
get_image
Generate or edit images; the answer links to them.
create_video
,
get_video
Start a video and follow it; once done, a download link anyone can open for 30 days after the video finished. Give
idempotency_key
and a retried create answers the video the first one started instead of a second paid one.
create_upload
Turn a local file into a reference URL, for assistants that can run commands.
get_balance
Your balance.
We recommend a key of its own for the assistant, with a quota, so you can see and cap what it spends and revoke it alone.
Sign in instead of a key
A client that supports OAuth needs only the URL. When you add it, the client opens ArgoLink in your browser; you sign in and allow the app. ArgoLink then creates an API key named
MCP · app name
for it, with the spending limit you set on that page. To disconnect the app, delete that key on the
API Keys
page.
ChatGPT
In ChatGPT's developer mode, create an app (connector) with the URL
https://argolink.io/mcp
and OAuth as its authentication. ChatGPT sends you to ArgoLink to sign in.
Claude
On claude.ai or Claude Desktop, open
Settings → Connectors
, add a custom connector with the URL
https://argolink.io/mcp
, and under request headers add
Authorization
with the value
Bearer YOUR_API_KEY
, or add no header and sign in when Claude asks. In Claude Code:
bash
Copy
claude mcp add --transport http argolink https://argolink.io/mcp \
  --header "Authorization: Bearer $ARGOLINK_API_KEY"
Codex
toml
Copy
# ~/.codex/config.toml
[mcp_servers.argolink]
url = "https://argolink.io/mcp"
bearer_token_env_var = "ARGOLINK_API_KEY"
Cursor
In
~/.cursor/mcp.json
:
json
Copy
{
  "mcpServers": {
    "argolink": {
      "url": "https://argolink.io/mcp",
      "headers": { "Authorization": "Bearer ${env:ARGOLINK_API_KEY}" }
    }
  }
}
VS Code
In
.vscode/mcp.json
:
json
Copy
{
  "servers": {
    "argolink": {
      "type": "http",
      "url": "https://argolink.io/mcp",
      "headers": { "Authorization": "Bearer ${env:ARGOLINK_API_KEY}" }
    }
  }
}
Any other client that speaks Streamable HTTP takes the same URL and header, or signs in if it supports OAuth.
Can I try a model before writing code?
Yes. Sign in and open the Playground in the console to run text, image and video models on your balance, at the same prices as the API. See
Using the website
.
Is there a subscription? What is the minimum top-up?
There is no subscription and no monthly fee: you top up, and each request is charged at its price. The minimum by card is $5; for crypto it depends on the coin.
Am I charged when a request fails?
A request that is refused, or fails before the model produces anything, is not charged; neither is an image or video task that fails or expires. See
Pricing & billing
.
How long are generated images and videos kept?
Videos stay downloadable for 30 days after they finish and images for 7, under Generation Tasks in the console. Download what you want to keep to your own storage.
API, webhooks or MCP: which should I use?
The API to build it into your product; webhooks on top if you make videos and don't want to poll; MCP to use it inside an AI app such as Claude or ChatGPT. See
Ways to connect
.
How do I get an invoice or a refund?
Both are on the console's Wallet page: issue an invoice per top-up from the order list, or request a refund on the order. See
Pricing & billing
.
Requests return 401.
The key is missing, mistyped or paused. Send it as
Authorization: Bearer YOUR_API_KEY
, check it on the API Keys page, and make sure you copied it whole.
Requests return 403 INSUFFICIENT_BALANCE.
The available balance is zero or below. Top up in the console; requests work again as soon as the payment is credited.
The answer says the model does not exist or does not support this endpoint.
The model ID is misspelled, the model has been retired, or the model works on another endpoint (an image model sent to
/v1/chat/completions
, for example). Use the exact ID from the
Models
page or
GET /v1/models
, and an endpoint the model's page lists.
Requests return 429.
You sent more than 500 model requests in a minute, or the key's quota is used up. Wait for the
Retry-After
seconds, or raise the key's quota. See
Limits
.
How do I show my ArgoLink balance in my own admin panel?
Create a read-only key and call
GET /v1/account/balance
from your backend. See
Account balance
.
Can I limit what one key spends?
Yes: give it a quota in USD on the API Keys page. Its requests stop when the quota is used up, while your other keys keep working.
Image requests time out.
Some image models take several minutes. Set the client timeout to at least 600 seconds. Videos never time out a request: they run as tasks you poll.
My top-up has not arrived.
Check the order on the console's Wallet page. If it stays pending after you paid, contact support with the order number.
Where are a model's parameters, limits and prices?
On its model page, linked from the
Models
page. It shows the fields the model takes, their accepted values and a complete request.
On this page

## ArgoLink — Privacy Policy

Source: https://argolink.io/en/privacy

ArgoLink is operated by HAPPYTOKEN TECHNOLOGY LIMITED (樂詞科技有限公司), a company registered in Hong Kong with its registered address at Room 704, 7/F, Tower A, New Mandarin Plaza, 14 Science Museum Road, Tsim Sha Tsui, Hong Kong (“we” or “us”). This policy explains how we handle information while providing accounts, API access, usage, and billing features.
Information we process
We process account email and username, session and security metadata, and usage, billing, and payment-status records. If you save a card, we also keep our payment processor’s reference to it, its brand, type, issuing country, last four digits and expiry date, and a record of your consent; we never receive the full card number.
Account identity
Account identity and credentials are processed to authenticate you, protect access, and recover your account.
How information is used
Information is used to create and protect accounts, issue local sessions, provide API service, record usage, settle charges, prevent abuse, and meet necessary security and legal obligations.
Security and abuse prevention
To protect the service and enforce our Terms of Service, we keep a record of each request: the account and API key used, the IP address, the time and the model, plus the parameters and links in image and video requests. We use these records to detect and stop fraud, attacks, abuse of bonuses and referral rewards, and prohibited content. When we find a violation, the related records are kept until the matter is resolved and for as long as the law requires.
Analytics and how you found us
When you arrive from another website or from a link we published, we record the page you landed on, the referring site and the campaign tags in the address, with a random identifier kept in a first-party cookie (promotion_visitor, for up to 400 days). After you sign in, that browser is linked to your account so we can see which channels bring customers. Page views are also counted by our self-hosted analytics and, on public pages, by Ahrefs Web Analytics. We do not sell this information or share it with advertisers.
Sharing and retention
We do not sell personal information. Information is processed only as needed for hosting, payment, security, or legal compliance, and retained only for operational, security, accounting, and legal needs.
Your choices
To request access, correction, or deletion of account data, contact customer support by email:
support@argolink.io
.

## ArgoLink — Terms of Service

Source: https://argolink.io/en/terms

These terms are an agreement between you and HAPPYTOKEN TECHNOLOGY LIMITED (樂詞科技有限公司), a company registered in Hong Kong with its registered address at Room 704, 7/F, Tower A, New Mandarin Plaza, 14 Science Museum Road, Tsim Sha Tsui, Hong Kong, which operates ArgoLink (“we” or “us”). By using ArgoLink, you agree to these terms.
Service scope and regional restriction
This service is offered to users outside Mainland China. In this section, “Mainland China” does not include the Hong Kong SAR, the Macao SAR, or Taiwan. The service is not open to individuals, organizations, or other entities located in, resident in, operating from, or acting on behalf of Mainland China, and they may not register an account, top up, call the API, use model services, or resell or share an account. No user may bypass this restriction through a VPN, a proxy, false registration details, registration or payment by another party, or any other technical or contractual arrangement. You confirm at registration and on each use that you are not a restricted user. We may check that eligibility using the account, billing, security, and abuse-prevention information we already process, and this section is not a guarantee that the service remains available in any region. If we find or reasonably suspect a breach, we may refuse registration, restrict features, suspend or terminate the account, and handle the related orders, balance, and refunds under applicable law and the rules of the payment provider. Nothing in this section excludes liability that applicable law does not allow us to exclude; where it conflicts with mandatory law or an upstream provider’s terms, those rules prevail.
Accounts and credentials
Provide accurate account information and protect sessions, passwords, and API keys. Accounts and keys may not be sold, leased, or used for unauthorized access.
Acceptable use
Do not use the service unlawfully, infringe the rights of others, distribute malware, or interfere with other users or upstream services. You also may not:
Attack or try to attack the service, its infrastructure or the model providers behind it, including by probing internal or private addresses through reference file links, scanning, injecting code, flooding it with traffic, or accessing systems you are not authorized to use.
Forge or tamper with payment notifications, orders or callbacks, or obtain credits in any other way without paying for them.
Exploit bugs in billing, balances, credits, rate limits or any other part of the service. If you find one, report it to customer support right away instead of using it.
Abuse sign-up bonuses, promo codes or referral rewards, including by creating multiple accounts, using disposable or false identities, referring yourself, or registering accounts in bulk.
Get around access controls, usage limits, content checks or account restrictions, including by opening a new account after one has been suspended or closed.
Prohibited content
Do not use the service to create or edit:
Sexual content: nudity, sexual acts, pornographic, erotic or fetish material, or undressing a person.
Any sexual content involving a minor.
Realistic gore, or content that shows, encourages, or gives instructions for self-harm or suicide.
Hate symbols, extremist propaganda, or content that demeans people for their race, ethnicity, nationality, religion, gender, sexual orientation, or disability.
Instructions for making weapons, explosives, or illegal drugs.
We may check requests and the images attached to them before anything is generated, and we refuse requests that break these rules. Creating or trying to create prohibited content, sexual content in particular, or trying to get around these checks can lead to the account being closed once it is confirmed. Any sexual content involving a minor leads to immediate closure once it is confirmed and may be reported to the authorities.
Suspension and termination
We may suspend or permanently close an account that breaks these terms, without notice. Creating or trying to create prohibited content, attacking or trying to attack the service, abusing bonuses, promo codes or referral rewards, and exploiting bugs can all lead to closure, even if the attempt fails.
When we close an account for breaking these terms:
Bonus, promotional and referral credits are forfeited, as is any balance obtained through abuse or by exploiting a bug.
Anything owed as a result of exploiting a bug, including a negative balance, remains payable.
Other accounts we reasonably believe are run by the same person or for the same purpose are closed too.
The account’s remaining balance, paid credits included, is not refunded, except where the law requires otherwise.
We may report the activity to payment providers, upstream providers or the relevant authorities.
If you believe we closed your account by mistake, email customer support to appeal. If we find it was a mistake, we restore the account or refund its remaining paid balance.
If we close an account for any other reason, we refund its remaining paid balance within 30 days.
Usage and billing
Billing is based on ArgoLink records of requests, tokens, models, rates, and applicable multipliers.
Top-ups and credits
Top-ups are one-time purchases of prepaid API credits. They do not renew automatically unless you turn on automatic top-up, described below. The amount and credits are shown before payment. Credits are non-transferable and have no cash value except where required by law.
Saved cards and automatic top-up
Saving a card is optional. When you pay for a top-up by card, you can choose to save the card for later top-ups:
Your bank may ask you to verify the payment that saves a card (3-D Secure). Our payment processor stores the card. We keep only a reference to it, its brand, type, issuing country, last four digits and expiry date, and a record of your consent: when you gave it, the IP address and browser you used, and the version of these terms that applied. We never receive the full card number or security code.
You can top up with a saved card in one click. Each such top-up is a payment you start yourself, for the amount you choose, and your bank may ask you to confirm it.
Automatic top-up stays off until you turn it on and choose a saved card, a balance level and a top-up amount. By turning it on, you authorize us to charge that card the top-up amount, in US dollars and without asking you each time, whenever your balance falls below that level, and to charge it again if one top-up does not bring your balance back above it. We make one charge at a time and email you about each one.
If a charge is declined or not completed, automatic top-up turns off and we email you; we never retry a declined card on our own. If a charge cannot be made for a reason on our side, we try again later.
You can turn off automatic top-up or remove a saved card at any time under Wallet. This stops all future charges, although a charge already under way may still complete. Removing a card deletes our reference to it, so it can no longer be charged.
Every top-up paid with a saved card appears in your Top-up Orders and is a top-up under these terms, including the Top-ups and credits and Refunds sections. If we change how automatic top-up charges your card, we will tell you before the change applies.
Cancellation
Before payment completes, you may leave checkout; an unpaid pending order expires automatically and no credits are added. A completed top-up cannot be cancelled and may only be handled through the refund process below.
Refunds
You can ask for a refund within 24 hours of a completed balance top-up by emailing customer support with the order number. We refund the part of that top-up you have not used: its amount minus the credits used since it was paid, and no more than your balance when you ask. Bonus, promotional and referral credits are not refunded. The refund goes back to the original payment method with no fee deducted and arrives on the payment provider’s timeline. After 24 hours, a top-up cannot be refunded, and cryptocurrency payments are never refunded. If we charged you twice or by mistake, email customer support and we will refund the charge. Accounts closed for breaking these terms are not refunded; see Suspension and termination. These limits do not apply where the law requires otherwise.
Availability
Upstream models and networks can change or fail. ArgoLink may limit or suspend access for security, compliance, maintenance, or abuse risk, while making reasonable efforts to keep records accurate and service available.
Disclaimer of warranties
The service is provided “as is” and “as available,” without express or implied warranties, including merchantability, fitness for a particular purpose, non-infringement, uninterrupted availability, or error-free operation. Third-party model and network availability, performance, and outputs are not guaranteed.
AI output
AI-generated output may be inaccurate, incomplete, or outdated. You are responsible for reviewing output before use; it is not professional, legal, medical, or financial advice.
Limitation of liability
To the maximum extent permitted by law, ArgoLink is not liable for indirect, incidental, special, consequential, exemplary, or punitive damages, or for lost profits, data, goodwill, or business interruption. Aggregate liability arising from the service will not exceed the amount you paid to ArgoLink during the 12 months before the event giving rise to the claim.
Customer support
For billing, refund, account, or service questions, contact customer support by email:
support@argolink.io
.
Changes
Material changes update the effective date on this page. Continued use after a change means acceptance of the updated terms.

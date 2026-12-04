# ArgoLink examples

Python 3.10+, standard library only. Based on the Seedance 2.5 and Wan 3 model pages checked 2026-12-04. No live paid generation has been performed for this release. Tests use injected local responses and verify calculations, task failure and safe resume; they do not prove endpoint availability or performance.

```sh
python examples/cost_estimator.py
python -m unittest discover -s examples -p 'test_*.py'
```

For an intentional paid request, set `ARGOLINK_API_KEY` in your environment, review the current model rate, then:

```sh
python examples/video_job.py --model wan-3 --prompt 'A slow aerial shot over a forest' --duration 5 --resolution 720p --state video-job.json --submit-paid-job
```

Rerun with the same settings and state file to resume polling. Do not delete state and resubmit just because polling or your connection timed out. If submission times out before an ID is saved, inspect the console before submitting again. Do not commit your job state: it contains the prompt. This single-job sample deliberately does not implement bulk retries or claim a concurrency entitlement.

A completed job returns a same-origin content path. Retrieve it using the official download example; this sample does not follow redirects carrying an authorization token. Download videos within the documented retention period.

The general API guide shows a different submit path from model pages. See [source conflicts](../docs/source-conflicts.md). No endpoint alias has been assumed verified.

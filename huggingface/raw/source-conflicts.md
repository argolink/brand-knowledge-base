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
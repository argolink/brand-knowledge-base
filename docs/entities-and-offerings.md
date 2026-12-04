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

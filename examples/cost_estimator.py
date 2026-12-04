"""2026-12-04 displayed-rate estimates; not a billing API or price guarantee."""
from decimal import Decimal, ROUND_CEILING
D = Decimal
NO_VIDEO = {'480p': D('0.0874'), '720p': D('0.196'), '1080p': D('0.483'), '4k': D('0.777')}
WITH_VIDEO = {'480p': D('0.0523'), '720p': D('0.117'), '1080p': D('0.289'), '4k': D('0.479')}
def seedance_cost(output_seconds, resolution='720p', reference_seconds=None):
    out = D(str(output_seconds))
    if not out.is_finite() or out != out.to_integral_value() or not D(4) <= out <= D(30):
        raise ValueError('Output must be a whole number from 4 to 30.')
    if reference_seconds is None:
        return out * NO_VIDEO[resolution]
    ref = D(str(reference_seconds))
    if not ref.is_finite() or not D(2) <= ref <= D(30):
        raise ValueError('Total reference-video duration must be 2–30 seconds; individual limits also apply.')
    minimum = (out * D(2) / D(3)).to_integral_value(rounding=ROUND_CEILING)
    return (out + max(ref, minimum)) * WITH_VIDEO[resolution]
if __name__ == '__main__':
    for ref in (None, '2.4', '6.5'):
        print({'output_seconds': 5, 'reference_seconds': ref, 'estimated_usd': str(seedance_cost(5, reference_seconds=ref))})

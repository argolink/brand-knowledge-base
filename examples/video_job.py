"""Bounded single-job example. No paid request was run to validate this release."""
import argparse, json, os, time
from pathlib import Path
from urllib.request import Request, build_opener, HTTPRedirectHandler
from urllib.parse import quote

BASE = 'https://argolink.io'
class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None  # Never forward a bearer token to another origin.

def request(method, path, key, payload=None):
    body = json.dumps(payload).encode() if payload is not None else None
    req = Request(BASE + path, data=body, method=method,
                  headers={'Authorization': 'Bearer ' + key, 'Content-Type': 'application/json'})
    with build_opener(NoRedirect).open(req, timeout=60) as response:
        return json.load(response)

def run(payload, key, state_path, timeout=900, interval=10, transport=request,
        sleep=time.sleep, clock=time.monotonic):
    state_path = Path(state_path)
    if state_path.exists():
        state = json.loads(state_path.read_text())
        if state['payload'] != payload:
            raise ValueError('Existing state belongs to different settings; use a new state file.')
        request_id = state['request_id']
    else:
        # A submission timeout is ambiguous. Never automatically retry a POST.
        job = transport('POST', '/v1/videos/generations', key, payload)
        request_id = job.get('request_id')
        if not isinstance(request_id, str) or not request_id:
            raise ValueError('Submission returned no request_id; inspect console before resubmitting.')
        state = {'request_id': request_id, 'payload': payload}
        state_path.write_text(json.dumps(state, indent=2))
    deadline = clock() + timeout
    path = '/v1/videos/' + quote(request_id, safe='')
    while clock() < deadline:
        status = transport('GET', path, key)
        value = status.get('status')
        if value == 'done':
            return {'request_id': request_id, 'status': value, 'content_path': path + '/content'}
        if value in ('failed', 'expired'):
            raise RuntimeError('Task ' + request_id + ' ended: ' + value)
        if value != 'pending':
            raise RuntimeError('Unrecognized task status; inspect saved request ID before retrying.')
        sleep(interval)
    raise TimeoutError('Polling stopped; rerun with the same state file to resume, without a new POST.')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--model', choices=['seedance-2.5', 'wan-3'], required=True)
    parser.add_argument('--prompt', required=True)
    parser.add_argument('--duration', type=int, default=5)
    parser.add_argument('--resolution', choices=['480p', '720p', '1080p'], default='720p')
    parser.add_argument('--state', default='video-job.json')
    parser.add_argument('--submit-paid-job', action='store_true')
    args = parser.parse_args()
    if not args.submit_paid_job:
        parser.error('A new job can incur charges; explicitly pass --submit-paid-job after checking rates.')
    if not (4 if args.model == 'seedance-2.5' else 2) <= args.duration <= 30:
        parser.error('Duration is outside this model’s documented range.')
    payload = {'model': args.model, 'prompt': args.prompt, 'duration': args.duration,
               'resolution': args.resolution, 'aspect_ratio': '16:9'}
    print(json.dumps(run(payload, os.environ['ARGOLINK_API_KEY'], args.state)))

"""Evaluate synthetic fixtures against the installed local model only."""
import datetime
import json
import sys
import urllib.request
from pathlib import Path
from offline_experiment import CASES, prepare

MODEL = 'apertus:8b-q4'


def main():
    destination = Path(sys.argv[1])
    with destination.open('x', encoding='utf-8') as output:
        with urllib.request.urlopen('http://127.0.0.1:11434/api/tags', timeout=10) as response:
            models = json.load(response)['models']
        installed = next(item for item in models if item['name'] == MODEL)
        cases = list(CASES) + [
            {'id': 'SYNTH-ZERO', 'quantity': 0, 'status': 'Completed', 'expected': 'NO_RULE_FLAG'},
            {'id': 'SYNTH-RETURN', 'quantity': -999, 'status': 'Returned', 'expected': 'NO_RULE_FLAG'},
        ]
        for case in cases:
            prepared = prepare(case)
            prompt = ('Apply only this rule: REVIEW if quantity < 0 AND status is Completed; otherwise NO_RULE_FLAG. '
                      'Reply with exactly one label, no explanation. '
                      f'Quantity={case["quantity"]}; Status={case["status"]}.')
            payload = {'model': MODEL, 'prompt': prompt, 'stream': False,
                       'options': {'temperature': 0, 'seed': 42, 'num_predict': 32, 'num_ctx': 2048}}
            request = urllib.request.Request('http://127.0.0.1:11434/api/generate', data=json.dumps(payload).encode(), headers={'Content-Type': 'application/json'})
            try:
                with urllib.request.urlopen(request, timeout=240) as response:
                    result = json.load(response)
                record = {'case': case, 'model': MODEL, 'digest': installed['digest'], 'prompt': prompt,
                          'options': payload['options'], 'timestamp_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
                          'response': result.get('response'), 'done': result.get('done'), 'done_reason': result.get('done_reason'),
                          'total_duration_ns': result.get('total_duration'), 'baseline': prepared['baseline'],
                          'exact_match': result.get('done') is True and result.get('response', '').strip() == prepared['baseline'],
                          'human_rating': None, 'scope': 'LOCAL_SYNTHETIC_RULE_CLASSIFICATION_ONLY'}
            except Exception as exc:
                record = {'case_id': case['id'], 'status': 'EXECUTION_FAILED', 'error': type(exc).__name__ + ': ' + str(exc)}
                output.write(json.dumps(record) + '\n')
                output.flush()
                raise
            output.write(json.dumps(record) + '\n')
            output.flush()
            print(case['id'], record['exact_match'], flush=True)


if __name__ == '__main__':
    main()

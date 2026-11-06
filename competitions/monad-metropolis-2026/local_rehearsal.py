"""Replay synthetic decisions; never a real approval or chain receipt."""
import json
from offline_feedback import prepare_feedback

records = []
for rule in ('NEGATIVE_COMPLETED_QUANTITY', 'MISSING_ORDER_ID'):
    evidence = {'event_id': 'SYNTH-' + rule, 'rule': rule, 'synthetic': True}
    for decision in ('approve', 'reject'):
        record = prepare_feedback(evidence, decision)
        assert len(record['evidence_sha256']) == 64
        assert record['mode'] == 'LOCAL_UNSIGNED_DRAFT'
        records.append({'fixture': evidence, 'decision_source': 'SYNTHETIC_TEST_NOT_HUMAN_APPROVAL', 'result': record})
assert records[0]['result']['evidence_sha256'] == records[1]['result']['evidence_sha256']
assert records[0]['result']['evidence_sha256'] != records[2]['result']['evidence_sha256']
print(json.dumps(records, indent=2))

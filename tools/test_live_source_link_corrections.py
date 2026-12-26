import json
from orchestrator.correct_live_source_links import corrected_payload, REGISTRY

r = json.loads(REGISTRY.read_text())['records'][0]
old, new, sid, identifier = (r[k] for k in ('old_url','new_url','source_id','identifier'))
original = {
    'run_id': '43011324702',
    'discoveries': [{'identifier':identifier,'url':old,'verified':False}, {'identifier':'other','url':old}],
    'evidence_package': {'sources': [
        {'source_id':sid,'canonical_key':old,'bibliography':{'url':old,'metadata_verified':False}},
        {'source_id':'other','canonical_key':old,'bibliography':{'url':old}},
    ], 'acquisition':[{'source_id':sid,'original_url':old}]}
}
payload = json.dumps(original)
result, n = corrected_payload(payload)
assert n == 2
expected = json.loads(payload)
expected['discoveries'][0]['url'] = new
expected['evidence_package']['sources'][0]['bibliography']['url'] = new
assert json.loads(result) == expected
assert corrected_payload(result) == (result,0)
assert corrected_payload('{}') == ('{}',0)
print('PASS: exact correction, unrelated rows/provenance unchanged, stable ID/key, idempotency, absent source')

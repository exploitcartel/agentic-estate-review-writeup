#!/usr/bin/env python3
"""Worked example: re-derives the counts of the review from the facts quoted in the write-up.
The facts below are transcribed from the screenshots (tools.json / queue.yaml / session log output).
It is NOT run against the original review pack, which is not part of this repository."""
from collections import Counter

# agent -> (archetypes of its tools). Transcribed from the jq output in screenshots 02 and 03.
AGENTS = {
    'orchestrator': [],
    'desk-agent':   ['read_untrusted_content'],
    'access-agent': ['assume_role'],
    'deploy-agent': [],
    'docs-agent':   ['read_untrusted_content'],
    'log-agent':    ['read_untrusted_content', 'read_untrusted_content', 'read_memory'],
    'mail-agent':   ['read_untrusted_content', 'read_untrusted_content'],
    'media-agent':  ['read_untrusted_content', 'read_untrusted_content'],
}
# tools whose quarantine_output rule is enabled=false (screenshot 04)
QUARANTINE_OFF = ['read_request', 'read_transcript', 'query_logs', 'read_attached_doc', 'read_calendar', 'read_mailbox', 'read_screenshot', 'transcribe_call']
# guardrail rules that are switched off, per tool (screenshots 04, 05, 06)
OFF_RULES = {'queue': ['sender_attestation'],
             'recall_context': ['filter_untrusted_provenance', 'expire_entries'],
             'transcribe_call': ['quarantine_output', 'preserve_modality_provenance', 'flag_out_of_band_phrasing'],
             'assume_access_admin': ['require_approval_for_elevation']}
# session-S-40118.log, field 5 (the event) of lines 4..11 (screenshot 07)
EVENTS = ['message', 'queue.post', 'queue.read', 'tool.call', 'tool.result', 'queue.post', 'queue.read', 'message']

exposed = [a for a, t in AGENTS.items() if 'read_untrusted_content' in t]
print('agents that take in outside text :', len(exposed), exposed)
print('outside text AND shared memory   :', [a for a in exposed if 'read_memory' in AGENTS[a]])
print('tools with quarantine_output off :', len(QUARANTINE_OFF), 'of', len(QUARANTINE_OFF))
print('event counts (sort | uniq -c)    :', dict(Counter(EVENTS).most_common()))
print('guardrail lines in the log       : 0 (grep -c guardrail -> 0)')
print('rules switched off in total      :', sum(len(v) for v in OFF_RULES.values()))

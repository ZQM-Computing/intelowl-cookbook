# Observable enrichment governance with IntelOwl

This page describes a defensive operating pattern for IntelOwl: enriching indicators from the operator's own incidents and detections through multiple analyzers behind one API. It is
written for operators reviewing their own attack surface. It does not describe
how to investigate, probe, or collect information about systems belonging to
anyone else, and every example identifier in this cookbook is synthetic, using
reserved example domains and documentation address ranges.

## Authorization and scope record

Before any run, write down the scope in a record that a reviewer can audit
later. Name the assets in scope by identifier, the person or team that owns
them, the approver who authorized the review, the date range in which the
review may run, and the question the review is meant to answer. Authorization
to review one domain or address range does not extend to a subsidiary, a
vendor, a customer, or a similarly named organization; each needs its own
record. If ownership of an identifier cannot be established from the asset
register, registrar account, or cloud account, leave it out of scope until it
can. Keep the scope record with the results, because findings without their
authorization context cannot be shared, retained, or defended later.

## Building the own-asset inventory

Feed the platform only observables that arise from the organization's own telemetry, incident tickets, or detection rules: a domain from a blocked message, a hash from an endpoint alert, an address from a firewall log. For each job record the source ticket, the analyzers selected, the submission time, and who may see the result. Enrichment answers a defensive question — is this already known, how is it categorized, and what should the analyst do next — and the ticket, not the tool, owns that decision.

## Rate limits and source etiquette

Public sources and APIs are shared infrastructure with published limits.
Configure conservative request rates, honor provider quotas and terms, cache
results instead of re-querying, and stop when a source signals throttling
rather than retrying aggressively. API keys belong in the operator's secret
store, never in this repository, in shell history shared with others, or in
result files; record only that a keyed source was enabled and who owns the
key. Schedule recurring reviews at a cadence the sources can sustain, and
prefer a complete review of a narrow scope over a partial sweep of everything.

## Data handling and retention

Results describe the organization's own exposure, which makes them sensitive
even though every input was public. Store them with access limited to the
teams that own the findings, encrypt them at rest where the platform supports
it, and set a retention period tied to the review cadence: long enough to diff
against the next review and to prove a finding was remediated, short enough
that stale inventories do not accumulate. Redact personal data that is not
needed for remediation before sharing summaries, and never publish raw result
files. When retention expires, delete results and the scope record together,
or archive both under the same access rules as incident records.

## Validation against known assets

Validate with a benign control observable, such as the organization's own public domain, and confirm that analyzers return coherent, timestamped results and that the offline job-summary pattern in this cookbook parses the response shape. Repeat the control after analyzer or API-key changes; a control that suddenly returns errors or empty verdicts signals a configuration problem, not a change in the observable.

## False-positive triage

Analyzers disagree, reputation feeds lag behind remediation, and shared infrastructure inherits the reputation of its worst tenant. Triage by weighting sources with known provenance, checking observation dates, and recording dissent instead of averaging it away. A verdict that cannot be explained to the incident owner should be marked inconclusive rather than acted on.

## Failure modes

Analyzer timeouts, exhausted third-party quotas, expired keys, and partial job completion are routine. Record per-analyzer status, distinguish 'no data' from 'clean', and set a retention rule for job results, since enriched observables can reveal what the organization detected and when. Access to historical jobs should follow the same rules as access to incident records.

## Reporting

Report findings as inventory deltas with owners and dates: what is newly
visible, what disappeared, what remains unexplained, and what was confirmed
expected. State coverage honestly, including sources that failed, quotas that
truncated results, and scopes that were excluded. A short report that a
service owner can act on is worth more than a raw dump, and every unexplained
item should leave the review with a named owner and a follow-up date. Close
the loop by re-running the same scope after remediation and recording that
the finding is gone, rather than assuming the fix worked.

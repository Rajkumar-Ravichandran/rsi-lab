# Gate rules

## `gate-round` decisions

| Decision | Meaning |
|----------|---------|
| `ship` | All practice requirements satisfied |
| `hold` | Structural gap, weak link, checkable evidence, or eval regression |
| `abstain_review` | Valid rhythm but missing `capability_delta.evidence_url` (claim-only) |

### Required for `ship`

- `weak_link.decision` (≥ 8 characters)
- `weak_link.falsifier` (≥ 12 characters)
- `capability_delta.evidence_url` (http(s) or repo-relative)
- `capability_delta.evidence_kind` when evidence is present
- No required `eval_verdict` evaluator in `fail`, `error`, or `inconclusive`

### Eval sub-gate

When `eval_verdict` is present, failures add `eval_gate: hold` to the receipt even if narrative fields look complete.

## `gate-index`

- Non-empty `metrics`
- Unique metric `id` values

## Chain validator

- Every `retention.parent_run_id` must reference another round in the same directory
- Parent ISO week must be strictly before child week
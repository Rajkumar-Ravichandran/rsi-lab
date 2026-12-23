# Discover audit bridge (Phase 3)

Phase 3 may emit **portable eval summaries** (for example per-evaluator harness verdict rollups) compatible with downstream discover importers in your portfolio. This repo does not run sandboxes or shell evaluators.

Planned steps:

1. Extend round schema with optional `benchmark_export` (path to portable JSON).  
2. Document field mapping in this file once a stable importer contract exists.  
3. Keep gates in **rsi-lab** independent of external services (offline pytest remains the default).

Until Phase 3 lands, use `capability_delta.evidence_url` for human-checkable proof only.
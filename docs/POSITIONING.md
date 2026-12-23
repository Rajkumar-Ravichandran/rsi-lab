# Positioning

**rsi-lab** occupies the **practice** layer of recursive self-improvement:

- **In scope:** Multi-week retention chains, declarative `eval_verdict` blocks with portable export, documented weekly rounds, falsifiable weak-link blocks, automation artifacts, local gates with pytest, and versioned capability index snapshots.
- **Out of scope:** Curated bibliographies, sandbox benchmark harnesses, world-model training loops, and undocumented “vibes” progress.

Design principles:

1. **Checkable evidence** — `capability_delta.evidence_url` must be http(s) or a repo-relative path before `ship`.  
2. **Weak links explicit** — `weak_link.decision` and `weak_link.falsifier` are mandatory for `ship`.  
3. **Claim-only rounds** — valid structure without evidence → `abstain_review`, not `ship`.  
4. **No network in default gates** — CI validates fixtures offline.

If you need large-scale eval loops or model self-training, use a full benchmark or research stack elsewhere. If you need a reading list, use a survey maintained by others. **rsi-lab** is where you prove each week compounded.
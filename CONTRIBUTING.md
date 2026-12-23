# Contributing

1. Add or change round rules in `src/rsi_lab/round_gate.py` with matching pytest in `tests/`.  
2. Every new gate behavior needs a sketch JSON under `examples/rounds/`.  
3. Do not commit private week logs or secrets in `evidence_url` fields.  
4. Run `./scripts/weekly_tick.sh` before opening a PR.

PRs that only add external bibliographies or copied documentation will be closed; extend **validators, schemas, or fixtures** instead.
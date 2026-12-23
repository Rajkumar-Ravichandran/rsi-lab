# Mapping economic RSI channels to practice rounds

[Anthropic Institute Working Paper 2026-04](https://www.anthropic.com/research/working-papers/2026-04/recursive-self-improvement-and-the-pace-of-ai-progress.pdf) describes four forces on capability growth. This repo maps them to **weekly round fields** (not a macro forecast).

| Channel | Meaning in the paper | Field in `rsi_week_round` |
|---------|----------------------|-----------------------------|
| Research inputs | People and compute pushing ideas | `capability_delta` (+ optional future benchmark export) |
| Automation | Better tools doing more of the research work | `automation_delta` |
| Ideas get harder (β) | Later progress is costly | Monthly `capability_index` + `retire_after` on metrics |
| Weak links (η) | Slowest subtask caps progress | `weak_link` (required for `ship`) |

**Pacing:** The paper discusses deliberate slowdown of frontier inputs. In practice rounds, pacing is “no ship without falsifier” and monthly metric retirement—not infinite ingestion without production.
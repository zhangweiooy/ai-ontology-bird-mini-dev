# AI·Ontology

**Ant International**

AI·Ontology uses an ontology to connect natural-language questions with database concepts and generate SQL across dialects.

## BIRD Mini-Dev (500)

Locally evaluated execution accuracy (EX) on the [BIRD Mini-Dev development set](https://huggingface.co/datasets/birdsql/bird_mini_dev/tree/5b256b5a9c17478f06ed6912612e9a14d17065c8) (2026 update, 500 aligned questions per dialect).

| Dialect | Correct | Total | EX |
| --- | ---: | ---: | ---: |
| SQLite | 412 | 500 | 82.40% |
| MySQL | 396 | 500 | 79.20% |
| PostgreSQL | 395 | 500 | 79.00% |
| **Overall** | **1,203** | **1,500** | **80.20%** |

[Summary](results/summary.json) · [Per-question scores](results/per_question.csv)

## Evaluation

This local development-set evaluation uses the E5 run, selected by SQLite accuracy. E5 retained 486 predictions from E0 and retried 14 questions after an empty or all-null result, an interruption, or no delivery. AI·Ontology compiled the same plans for all three dialects. We used the public development questions during debugging.

We compared exact result sets on SQLite 3.54.1, MySQL 8.4.0 and PostgreSQL 14.12. Predictions had a 60-second limit per statement. Reference queries had a separate 120-second limit. Missing predictions and failed executions scored zero. SQLite had three missing predictions. Each server dialect had five. PostgreSQL question 156 timed out. MySQL question 486 matched the reference within the prediction limit while the reference query took about 85 seconds.

## Predictions

[Templates and bindings](predictions/) and [BIRD-format predictions](predictions_official/) each cover all 500 questions per dialect. A null template corresponds to a blank prediction. The [export script](export_official.py) generates the literal SQL files.

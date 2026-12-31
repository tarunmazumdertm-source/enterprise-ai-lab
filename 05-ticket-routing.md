# Multilingual enterprise service desk routing

**Type:** Educational portfolio prototype | **Business owner:** Service desk lead

## Business problem

Assign incoming English and German tickets to a suitable support team; send uncertain tickets to manual triage.

## Data and scope

36 hand-authored training messages and 16 distinct held-out test messages, four ticket categories.

## Architecture and implementation

Character n-gram TF-IDF supports spelling variation; logistic regression proposes a support queue. Low confidence abstains.

```
Business input → Data preparation / retrieval → Model or workflow → Validated output → Human decision
```

Source: [ticket_routing.py](ticket_routing.py)

## Run

From the repository root:

```bash
python workbench.py tickets
```

## Evaluation

Macro F1 1.00 on only 16 hand-written examples; not a meaningful production-level generalization guarantee.

These results reflect simulated inputs only, not a production benchmark.

## Decision support and limitations

Service desk can confirm or change the suggested queue; unsupported requests go to human triage.

## Path to production

Collect anonymized real tickets, more languages, out-of-domain examples, confidence calibration and queue-level performance.

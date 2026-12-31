# Subscription retention churn propensity

**Type:** Educational portfolio prototype | **Business owner:** Customer success / subscription business

## Business problem

Find which subscriptions may benefit from proactive support before cancellation.

## Data and scope

4,200 fictional subscription records, no personal identifiers; features such as tenure, support tickets and usage change.

## Architecture and implementation

Standardized logistic regression; stratified train/validation/test; validate threshold for recall and review capacity.

```
Business input → Data preparation / retrieval → Model or workflow → Validated output → Human decision
```

Source: [churn_prediction.py](churn_prediction.py)

## Run

From the repository root:

```bash
python workbench.py churn
```

## Evaluation

ROC AUC 0.756; recall 69.1%; precision 32.4% on 840 test records. Ranking is imperfect.

These results reflect simulated inputs only, not a production benchmark.

## Decision support and limitations

Customer-success team reviews risk patterns; no automatic exclusion, penalties or eligibility decisions.

## Path to production

Test on actual opt-in customer records, temporal splits, calibration, explainability, randomized retention experiments and privacy checks.

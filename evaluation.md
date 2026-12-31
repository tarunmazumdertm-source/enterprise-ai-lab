# Offline evaluation record

Run with Python 3.12.16, NumPy 2.3.5, pandas 2.2.3, scikit-learn 1.8.0.

All eight demos ran successfully; seven unittest test methods passed. All reported metrics are on synthetic data or tiny constructed examples. LLM modes were not integration tested. Grounding and tool controls were tested with mocks.

## Predictive maintenance — industrial equipment

```json
{
  "threshold": 0.44999999999999996,
  "accuracy": 0.6958333333333333,
  "precision": 0.33066666666666666,
  "recall": 0.7515151515151515,
  "f1": 0.45925925925925926,
  "roc_auc": 0.7883514389174766,
  "average_precision": 0.4552580749925722,
  "test_count": 960,
  "positive_rate": 0.171875
}
```

## Demand forecasting — retail replenishment

```json
{
  "one_day_ahead_mae_units": 10.29835474787479,
  "seasonal_naive_mae_units": 14.30952380952381,
  "relative_mae_change_percent": 28.031464324335914,
  "wape_percent": 8.326709007810976,
  "test_days": 84
}
```

## Invoice anomaly detection — accounts payable

```json
{
  "average_precision": 0.5873184950704426,
  "precision": 0.4777777777777778,
  "recall": 0.8431372549019608,
  "review_rate": 0.1125,
  "test_count": 800
}
```

## Customer churn — subscription retention

```json
{
  "threshold": 0.175,
  "accuracy": 0.7107142857142857,
  "precision": 0.32432432432432434,
  "recall": 0.6906474820143885,
  "f1": 0.4413793103448276,
  "roc_auc": 0.7556727798930614,
  "average_precision": 0.42933972805229076,
  "test_count": 840,
  "positive_rate": 0.16547619047619047
}
```

## Service desk ticket routing — NLP

```json
{
  "macro_f1": 1.0,
  "test_count": 16,
  "class_order": [
    "application",
    "billing",
    "identity",
    "network"
  ],
  "confusion_matrix": [
    [
      4,
      0,
      0,
      0
    ],
    [
      0,
      4,
      0,
      0
    ],
    [
      0,
      0,
      4,
      0
    ],
    [
      0,
      0,
      0,
      4
    ]
  ]
}
```

## Procurement contract intelligence — LLM structured extraction

```json
{
  "field_exact_match": 1.0,
  "field_count": 15,
  "document_count": 3
}
```

## Enterprise knowledge assistant — RAG

```json
{
  "retrieval_top1_accuracy": 1.0,
  "retrieval_hit_at_3": 1.0,
  "out_of_scope_abstention_rate": 1.0,
  "question_count": 9
}
```

## Incident triage copilot — agentic AI

```json
{
  "routing_correct": 3,
  "known_incidents": 3,
  "unknown_incident_escalated": true,
  "changes_executed": 0,
  "max_tool_steps": 3
}
```


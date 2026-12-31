# Industrial predictive maintenance

**Type:** Educational portfolio prototype | **Business owner:** Maintenance manager / plant operations

## Business problem

Predict the risk of a failure-related telemetry pattern and prioritize inspections before unnecessary downtime.

## Data and scope

Synthetic readings for 180 assets, with operating hours, load, vibration, temperature and pressure; artificial labels generated probabilistically.

## Architecture and implementation

Random forest; group-based train/validation/test splits by asset avoid leaking the same asset across splits. Threshold set on validation for recall.

```
Business input → Data preparation / retrieval → Model or workflow → Validated output → Human decision
```

Source: [predictive_maintenance.py](predictive_maintenance.py)

## Run

From the repository root:

```bash
python workbench.py maintenance
```

## Evaluation

ROC AUC 0.788; recall 75.2%; precision 33.1% (960 held-out readings). Low precision means many unnecessary inspections; assess inspection cost.

These results reflect simulated inputs only, not a production benchmark.

## Decision support and limitations

Technician receives an inspection queue and context, not a shutdown instruction.

## Path to production

Use time-aligned labeled failure history, test across machinery types, quantify downtime and inspection costs, drift-test sensor readings.

# Retail demand forecasting

**Type:** Educational portfolio prototype | **Business owner:** Inventory planner / retail operations

## Business problem

Estimate tomorrow’s product demand to reduce overstock and stockouts.

## Data and scope

730 synthetic daily observations with promotions, weekly/annual seasonality and noise; known promo assumption.

## Architecture and implementation

HistGradientBoosting; lag and rolling features use only past observations; final 84 days evaluated chronologically against last-week same-day demand.

```
Business input → Data preparation / retrieval → Model or workflow → Validated output → Human decision
```

Source: [demand_forecasting.py](demand_forecasting.py)

## Run

From the repository root:

```bash
python workbench.py forecast
```

## Evaluation

One-day-ahead MAE 10.30 units vs 14.31 seasonal baseline; 28.0% lower MAE in the simulation. WAPE 8.33%.

These results reflect simulated inputs only, not a production benchmark.

## Decision support and limitations

Forecast supports replenishment decisions; safety stock, lead time and stock availability are not modeled.

## Path to production

Use SKU/store history, account for stockouts and scheduled promotions, compare rolling backtests, estimate service levels; not a multi-week forecast.

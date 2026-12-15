# Executive Dashboard

**Summary:** a one-screen monthly dashboard for a manager, with KPIs, targets, alerts and comments.
November 2026 (simulated): revenue is almost on target, but churn (5.6% vs 4%) and margin (19.4% vs 22%) need action.

![Dashboard](dashboard.png)

## Files
`kpis.csv` (data), `build.py` (builds the page), `dashboard.html`, `dashboard.png`.

## Status rules
| Status | Meaning |
|---|---|
| ✔ On target | Meets or beats the target |
| ▲ Watch | Up to 5% worse than target |
| ✖ Alert | More than 5% worse than target |

For churn, lower is better.

## Choices
- Five KPIs only, so the manager can read them quickly.
- Status uses a symbol and words as well as colour.
- Two charts show the trend behind revenue and churn.
- Each action names an owner.

## Recommendations
Find out why customers are leaving, and review discounts and supplier costs.

## Limitations
The data and targets are invented. KPI cards update from the CSV, but the headline, alerts, comments and month title are written by hand. The data does not show why churn rose.

## Next time
Generate alerts from the status rules and add a month selector.

## Run
`python build.py`

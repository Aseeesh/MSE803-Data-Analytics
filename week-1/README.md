# Week 1: Retail Sales Analysis

Python and pandas analysis of six months (January to June) of sales data for a New Zealand retail company.

## Files

| File | Contents |
| --- | --- |
| `sales_analysis.py` | Calculations for Parts A and B |
| `results.txt` | Output from running the script |
| `requirements.txt` | Package versions |

## Part C: Business Interpretation

### Key findings

1. Revenue rose 62.50% from January (NZD 80,000) to June (NZD 130,000).
2. Growth was not consistent: revenue fell 3.53% in March.
3. Growth was strongest from April to June, rising more than 15% each month.

### What is driving the growth?

Both. Between January and June, products sold rose 37.50% and average revenue per product rose 18.18%. Sales volume rose more. This shows an association, not the cause.

### Recommendations

1. Find out which activities worked from April to June, then repeat them to sell more products.
2. Use product bundles and upselling to increase revenue per product.

## Run

From this folder:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python sales_analysis.py
```

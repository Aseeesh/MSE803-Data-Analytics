# Week 1: Retail Sales Analysis

Python and pandas analysis of six months (January to June) of sales data for a New Zealand retail company.

## Files

| File | Contents |
| --- | --- |
| `sales_analysis.py` | Calculations for Parts A and B, and the Part C breakdown of revenue growth |
| `results.txt` | Output from running the script |
| `requirements.txt` | Package versions |

## Part C: Business Interpretation

### Key findings

1. **Sales grew strongly over the half year.** Revenue rose from NZD 80,000 in January to NZD 130,000 in June (+62.50%), for a six-month total of NZD 582,000 and a monthly average of NZD 97,000. June was the highest month and January the lowest.
2. **Growth was not consistent.** March revenue fell by NZD 3,000 (-3.53%) compared with February, and products sold fell from 420 to 410. Revenue then rose in April, May and June.
3. **Momentum was much stronger in the second quarter.** Revenue was NZD 247,000 for January-March and NZD 335,000 for April-June (+35.63%). The month-on-month increases were 15.85% in April, 15.79% in May and 18.18% in June.

### What is driving the growth: both volume and revenue per product

From January to June, products sold rose 37.50% (400 to 550) and average revenue per product rose 18.18% (NZD 200.00 to NZD 236.36). Of the NZD 50,000 increase, 60.0% comes from higher volume, 29.1% from higher revenue per product and 10.9% from the two combined. Volume is therefore the larger driver. Revenue per product was not a steady rise: it fell from NZD 202.38 in February to NZD 200.00 in March before increasing.

This is an association only. The data does not show why either measure rose. Higher revenue per product could come from price increases, a shift towards more expensive products, or fewer discounts. Six months of data with no earlier year also cannot show whether the pattern is seasonal.

### Recommendations

1. **Increase sales volume by repeating what worked from April to June.** First check which promotions, products, channels or stores changed in that period, and what happened in March. Then test the strongest activities again, measure the results monthly, and make sure stock and staffing can meet higher demand.
2. **Increase revenue per product** through upselling, product bundles and featuring higher-value items. Before expanding this, collect product-level price, cost and discount data to find out what raised the average and to confirm that profit, not only revenue, is improving.

## Run

From this folder:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python sales_analysis.py
```

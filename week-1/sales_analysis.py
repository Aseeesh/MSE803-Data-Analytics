"""Sales analysis for a New Zealand retail company, January to June.

Run from the week-1 folder:
    python sales_analysis.py
"""

import pandas as pd

# ---------------------------------------------------------------------------
# Dataset
# ---------------------------------------------------------------------------
sales = pd.DataFrame(
    {
        "Month": ["January", "February", "March", "April", "May", "June"],
        "Revenue": [80_000, 85_000, 82_000, 95_000, 110_000, 130_000],
        "Products_Sold": [400, 420, 410, 450, 500, 550],
    }
)


def percent_change(start, end):
    """Return the percentage change from start to end."""
    return (end - start) / start * 100


# ---------------------------------------------------------------------------
# Part A: Data analysis
# ---------------------------------------------------------------------------
total_revenue = sales["Revenue"].sum()
average_revenue = sales["Revenue"].mean()
highest = sales.loc[sales["Revenue"].idxmax()]
lowest = sales.loc[sales["Revenue"].idxmin()]
total_products = sales["Products_Sold"].sum()

# Average revenue earned for each product sold, month by month.
sales["Revenue_per_Product"] = sales["Revenue"] / sales["Products_Sold"]

# Index by month so single values can be looked up by name.
by_month = sales.set_index("Month")
jan = by_month.loc["January"]
jun = by_month.loc["June"]
revenue_growth = percent_change(jan["Revenue"], jun["Revenue"])

print("PART A: DATA ANALYSIS")
print(f"1. Total revenue:             NZD {total_revenue:,.2f}")
print(f"2. Average monthly revenue:   NZD {average_revenue:,.2f}")
print(f"3. Highest revenue month:     {highest['Month']} (NZD {highest['Revenue']:,.2f})")
print(f"4. Lowest revenue month:      {lowest['Month']} (NZD {lowest['Revenue']:,.2f})")
print(f"5. Total products sold:       {total_products:,}")
print("6. Average revenue per product by month (NZD):")
print(
    sales[["Month", "Revenue_per_Product"]].to_string(
        index=False, float_format="{:,.2f}".format
    )
)
print(f"7. Revenue increase, Jan-Jun: {revenue_growth:.2f}%")

# ---------------------------------------------------------------------------
# Part B: Identifying trends
# ---------------------------------------------------------------------------
# diff() and pct_change() compare each month with the month before it.
# January has no previous month, so its values are NaN.
sales["Revenue_Change"] = sales["Revenue"].diff()
sales["Revenue_Change_Pct"] = sales["Revenue"].pct_change() * 100

# dropna() removes January so it is not counted as a failed increase.
increased_every_month = (sales["Revenue_Change"].dropna() > 0).all()
declines = sales[sales["Revenue_Change"] < 0]

march = sales.loc[sales["Month"] == "March"].iloc[0]

products_growth = percent_change(jan["Products_Sold"], jun["Products_Sold"])
price_growth = percent_change(jan["Revenue_per_Product"], jun["Revenue_per_Product"])

print("\nPART B: IDENTIFYING TRENDS")
print("Month-on-month revenue change:")
print(
    sales[["Month", "Revenue", "Revenue_Change", "Revenue_Change_Pct"]].to_string(
        index=False, float_format="{:,.2f}".format, na_rep="-"
    )
)

print(
    "\n1. Did revenue increase every month? "
    f"{'Yes' if increased_every_month else 'No'}"
)
print(f"2. Month(s) with a decline: {', '.join(declines['Month'])}")
print(
    f"3. February to March: NZD {march['Revenue_Change']:,.2f} "
    f"({march['Revenue_Change_Pct']:.2f}%)"
)
print(
    f"4. Products sold, Jan to Jun: "
    f"{'increased' if products_growth > 0 else 'did not increase'} from "
    f"{jan['Products_Sold']:.0f} to {jun['Products_Sold']:.0f} "
    f"({products_growth:+.2f}%)"
)
print(
    f"5. Revenue per product, Jan to Jun: "
    f"{'increased' if price_growth > 0 else 'did not increase'} from "
    f"NZD {jan['Revenue_per_Product']:,.2f} to "
    f"NZD {jun['Revenue_per_Product']:,.2f} ({price_growth:+.2f}%)"
)

# ---------------------------------------------------------------------------
# Part C: Business interpretation
# ---------------------------------------------------------------------------
# Split the January-to-June revenue increase into its sources:
#   volume   = extra products sold, valued at January's revenue per product
#   value    = higher revenue per product, applied to January's volume
#   combined = the part that needs both changes happening together
extra_products = jun["Products_Sold"] - jan["Products_Sold"]
extra_value = jun["Revenue_per_Product"] - jan["Revenue_per_Product"]

volume_effect = extra_products * jan["Revenue_per_Product"]
value_effect = extra_value * jan["Products_Sold"]
combined_effect = extra_products * extra_value
total_increase = jun["Revenue"] - jan["Revenue"]

print("\nPART C: SOURCES OF REVENUE GROWTH (January to June)")
for label, amount in [
    ("Higher sales volume", volume_effect),
    ("Higher revenue per product", value_effect),
    ("Both combined", combined_effect),
    ("Total increase", total_increase),
]:
    print(f"{label:<28} NZD {amount:>10,.2f}  ({amount / total_increase:.1%})")

# KEY FINDINGS
#
# 1. Sales grew strongly over the half year. Revenue rose from NZD 80,000 in
#    January to NZD 130,000 in June (+62.50%), for a six-month total of
#    NZD 582,000 and a monthly average of NZD 97,000. June was the highest
#    month and January the lowest.
#
# 2. Growth was not consistent. March revenue fell by NZD 3,000 (-3.53%)
#    compared with February, and products sold fell from 420 to 410. Revenue
#    then rose in April, May and June.
#
# 3. Momentum was much stronger in the second quarter. Revenue was
#    NZD 247,000 for January-March and NZD 335,000 for April-June (+35.63%).
#    The month-on-month increases were 15.85% in April, 15.79% in May and
#    18.18% in June.
#
# WHAT IS DRIVING THE GROWTH: BOTH VOLUME AND REVENUE PER PRODUCT
#
# From January to June, products sold rose 37.50% (400 to 550) and average
# revenue per product rose 18.18% (NZD 200.00 to NZD 236.36). Of the
# NZD 50,000 increase, 60.0% comes from higher volume, 29.1% from higher
# revenue per product and 10.9% from the two combined. Volume is therefore the
# larger driver. Revenue per product was not a steady rise: it fell from
# NZD 202.38 in February to NZD 200.00 in March before increasing.
#
# This is an association only. The data does not show why either measure rose.
# Higher revenue per product could come from price increases, a shift towards
# more expensive products, or fewer discounts. Six months of data with no
# earlier year also cannot show whether the pattern is seasonal.
#
# RECOMMENDATIONS
#
# 1. Increase sales volume by repeating what worked from April to June. First
#    check which promotions, products, channels or stores changed in that
#    period, and what happened in March. Then test the strongest activities
#    again, measure the results monthly, and make sure stock and staffing can
#    meet higher demand.
#
# 2. Increase revenue per product through upselling, product bundles and
#    featuring higher-value items. Before expanding this, collect product-level
#    price, cost and discount data to find out what raised the average and to
#    confirm that profit, not only revenue, is improving.

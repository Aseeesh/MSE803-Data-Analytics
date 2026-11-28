"""Sales analysis for a New Zealand retail company, January to June.

Run from the week-1 folder:
    python sales_analysis.py
"""

import pandas as pd

SALES_DATA = {
    "Month": ["January", "February", "March", "April", "May", "June"],
    "Revenue": [80_000, 85_000, 82_000, 95_000, 110_000, 130_000],
    "Products_Sold": [400, 420, 410, 450, 500, 550],
}


def percent_change(start, end):
    """Return the percentage change from start to end."""
    return (end - start) / start * 100


def format_table(table):
    """Return a DataFrame as text with two decimal places and no index."""
    return table.to_string(index=False, float_format="{:,.2f}".format, na_rep="-")


def describe_change(value):
    """Return wording that says whether a change was an increase."""
    return "increased" if value > 0 else "did not increase"


class SalesAnalyzer:
    """Analyse monthly sales data. Rows must be in date order."""

    def __init__(self, data):
        self.sales = pd.DataFrame(data)
        self._add_calculated_columns()

    def _add_calculated_columns(self):
        """Add revenue per product and month-on-month revenue changes."""
        self.sales["Revenue_per_Product"] = (
            self.sales["Revenue"] / self.sales["Products_Sold"]
        )
        # diff() and pct_change() compare each month with the month before it.
        # The first month has no previous month, so its values are NaN.
        self.sales["Revenue_Change"] = self.sales["Revenue"].diff()
        self.sales["Revenue_Change_Pct"] = self.sales["Revenue"].pct_change() * 100

    def get_month(self, month):
        """Return the row of data for one month."""
        return self.sales.loc[self.sales["Month"] == month].iloc[0]

    @property
    def first_month(self):
        return self.sales.iloc[0]

    @property
    def last_month(self):
        return self.sales.iloc[-1]

    # ----- Part A: data analysis -------------------------------------------

    def total_revenue(self):
        return self.sales["Revenue"].sum()

    def average_revenue(self):
        return self.sales["Revenue"].mean()

    def highest_revenue_month(self):
        return self.sales.loc[self.sales["Revenue"].idxmax()]

    def lowest_revenue_month(self):
        return self.sales.loc[self.sales["Revenue"].idxmin()]

    def total_products_sold(self):
        return self.sales["Products_Sold"].sum()

    def growth(self, column):
        """Return the percentage change from the first to the last month."""
        return percent_change(self.first_month[column], self.last_month[column])

    # ----- Part B: identifying trends --------------------------------------

    def increased_every_month(self):
        # dropna() removes the first month so it is not counted as a failure.
        return (self.sales["Revenue_Change"].dropna() > 0).all()

    def declining_months(self):
        return self.sales.loc[self.sales["Revenue_Change"] < 0, "Month"].tolist()

    # ----- Part C: sources of revenue growth -------------------------------

    def growth_sources(self):
        """Split the revenue increase from the first to the last month.

        volume   = extra products sold, valued at the first revenue per product
        value    = higher revenue per product, applied to the first volume
        combined = the part that needs both changes happening together
        """
        first, last = self.first_month, self.last_month
        extra_products = last["Products_Sold"] - first["Products_Sold"]
        extra_value = last["Revenue_per_Product"] - first["Revenue_per_Product"]

        return {
            "Higher sales volume": extra_products * first["Revenue_per_Product"],
            "Higher revenue per product": extra_value * first["Products_Sold"],
            "Both combined": extra_products * extra_value,
            "Total increase": last["Revenue"] - first["Revenue"],
        }

    # ----- Reports ---------------------------------------------------------

    def print_part_a(self):
        highest = self.highest_revenue_month()
        lowest = self.lowest_revenue_month()

        print("PART A: DATA ANALYSIS")
        print(f"1. Total revenue:             NZD {self.total_revenue():,.2f}")
        print(f"2. Average monthly revenue:   NZD {self.average_revenue():,.2f}")
        print(
            f"3. Highest revenue month:     {highest['Month']} "
            f"(NZD {highest['Revenue']:,.2f})"
        )
        print(
            f"4. Lowest revenue month:      {lowest['Month']} "
            f"(NZD {lowest['Revenue']:,.2f})"
        )
        print(f"5. Total products sold:       {self.total_products_sold():,}")
        print("6. Average revenue per product by month (NZD):")
        print(format_table(self.sales[["Month", "Revenue_per_Product"]]))
        print(f"7. Revenue increase, Jan-Jun: {self.growth('Revenue'):.2f}%")

    def print_part_b(self):
        first, last = self.first_month, self.last_month
        march = self.get_month("March")
        products_growth = self.growth("Products_Sold")
        value_growth = self.growth("Revenue_per_Product")

        print("\nPART B: IDENTIFYING TRENDS")
        print("Month-on-month revenue change:")
        print(
            format_table(
                self.sales[
                    ["Month", "Revenue", "Revenue_Change", "Revenue_Change_Pct"]
                ]
            )
        )
        print(
            "\n1. Did revenue increase every month? "
            f"{'Yes' if self.increased_every_month() else 'No'}"
        )
        print(f"2. Month(s) with a decline: {', '.join(self.declining_months())}")
        print(
            f"3. February to March: NZD {march['Revenue_Change']:,.2f} "
            f"({march['Revenue_Change_Pct']:.2f}%)"
        )
        print(
            f"4. Products sold, Jan to Jun: {describe_change(products_growth)} from "
            f"{first['Products_Sold']} to {last['Products_Sold']} "
            f"({products_growth:+.2f}%)"
        )
        print(
            f"5. Revenue per product, Jan to Jun: {describe_change(value_growth)} "
            f"from NZD {first['Revenue_per_Product']:,.2f} to "
            f"NZD {last['Revenue_per_Product']:,.2f} ({value_growth:+.2f}%)"
        )

    def print_part_c(self):
        sources = self.growth_sources()
        total_increase = sources["Total increase"]

        print("\nPART C: SOURCES OF REVENUE GROWTH (January to June)")
        for label, amount in sources.items():
            print(
                f"{label:<28} NZD {amount:>10,.2f}  ({amount / total_increase:.1%})"
            )


def main():
    """Run the analysis and print the results."""
    analyzer = SalesAnalyzer(SALES_DATA)
    analyzer.print_part_a()
    analyzer.print_part_b()
    analyzer.print_part_c()


if __name__ == "__main__":
    main()

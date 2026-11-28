import pandas as pd


class SalesAnalysis:
    def __init__(self):
        self.df = pd.DataFrame({
            "Month": ["January", "February", "March", "April", "May", "June"],
            "Revenue": [80000, 85000, 82000, 95000, 110000, 130000],
            "Products": [400, 420, 410, 450, 500, 550],
        })
        self.df["Per_Product"] = self.df["Revenue"] / self.df["Products"]
        self.df["Change"] = self.df["Revenue"].diff()
        self.df["Change_Percent"] = self.df["Revenue"].pct_change() * 100

    def percent_increase(self, column):
        """Percentage change from January to June."""
        start = self.df[column].iloc[0]
        end = self.df[column].iloc[-1]
        return (end - start) / start * 100

    def part_a(self):
        df = self.df
        print("PART A: DATA ANALYSIS")
        print("Total revenue:", df["Revenue"].sum())
        print("Average monthly revenue:", df["Revenue"].mean())
        print("Highest revenue month:", df.loc[df["Revenue"].idxmax(), "Month"])
        print("Lowest revenue month:", df.loc[df["Revenue"].idxmin(), "Month"])
        print("Total products sold:", df["Products"].sum())
        print("Average revenue per product:")
        print(df[["Month", "Per_Product"]].round(2).to_string(index=False))
        print("Revenue increase (%):", round(self.percent_increase("Revenue"), 2))

    def part_b(self):
        df = self.df
        # January has no previous month, so start from February.
        every_month = (df["Change"].iloc[1:] > 0).all()
        march = df.iloc[2]

        print("\nPART B: IDENTIFYING TRENDS")
        print("Increased every month:", "Yes" if every_month else "No")
        print("Month with a decline:", ", ".join(df.loc[df["Change"] < 0, "Month"]))
        print("February to March change (NZD):", march["Change"])
        print("February to March change (%):", round(march["Change_Percent"], 2))
        print("Products sold change (%):", round(self.percent_increase("Products"), 2))
        print("Revenue per product change (%):",
              round(self.percent_increase("Per_Product"), 2))


def main():
    sales = SalesAnalysis()
    sales.part_a()
    sales.part_b()


if __name__ == "__main__":
    main()

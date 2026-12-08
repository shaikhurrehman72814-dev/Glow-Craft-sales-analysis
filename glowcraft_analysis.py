"""
GlowCraft - Monthly Sales Consolidation and Analysis
Reads one Excel workbook per month, fixes the merged-cell layout, checks every row,
builds one clean table, and produces KPIs and charts.

Run:   pip install pandas openpyxl matplotlib
       python python/glowcraft_analysis.py --input data/raw --out output
Input: files like "Jan_26_Sales.xlsx" (header row, then Date / Sub Category /
       Product Name / Customer Location / Units Sold / Sales)
"""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

COLS = ["Date", "Sub Category", "Product Name", "Customer Location", "Units Sold", "Sales"]
CITY_RELIABLE_FROM = 1          # every block carries its own city label, so all months are used (set to 3 to analyse Mar-Jul only)
NAVY, ROSE, GREY = "#1F2A44", "#D4577B", "#9AA3B2"


def read_workbook(path: Path) -> pd.DataFrame:
    raw = pd.read_excel(path, header=None, dtype=object)
    start = raw.index[raw.iloc[:, 0].astype(str).str.strip().eq("Date")][0]    # find the header row
    df = raw.iloc[start + 1:, :6].copy()
    df.columns = COLS
    df = df.dropna(how="all")
    df["Source_File"] = path.name
    return df


def clean(frames: list):
    df = pd.concat(frames, ignore_index=True)
    log = {"rows_read": len(df)}
    df[["Sub Category", "Product Name", "Customer Location"]] = df[["Sub Category", "Product Name", "Customer Location"]].ffill()  # merged cells
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    for c in ["Units Sold", "Sales"]:
        df[c] = pd.to_numeric(df[c], errors="coerce")
    log["bad_dates_or_numbers"] = int(df[["Date", "Units Sold", "Sales"]].isna().any(axis=1).sum())
    df = df.dropna(subset=["Date", "Units Sold", "Sales"])
    log["duplicate_rows_removed"] = int(df.duplicated(["Date", "Product Name", "Customer Location", "Units Sold"]).sum())
    df = df.drop_duplicates(["Date", "Product Name", "Customer Location", "Units Sold"])

    price = (df["Sales"] / df["Units Sold"]).groupby(df["Product Name"]).agg(lambda s: s.round().mode().iat[0])   # list price per product
    df["List_Price"] = df["Product Name"].map(price)
    expected = df["Units Sold"] * df["List_Price"]
    df["Sales_Corrected"] = df["Sales"].ne(expected)
    log["sales_not_equal_units_x_price"] = int(df["Sales_Corrected"].sum())
    df["Sales_Reported"] = df["Sales"]
    df["Sales"] = expected                                  # corrected value; original kept in Sales_Reported

    df["Month"] = df["Date"].dt.to_period("M").dt.to_timestamp()
    df["City_Reliable"] = df["Month"].dt.month >= CITY_RELIABLE_FROM
    df["Month_End_Date"] = df["Date"].eq(df["Date"] + pd.offsets.MonthEnd(0))
    log["rows_dated_on_last_day_of_month"] = int(df["Month_End_Date"].sum())
    log["rows_clean"] = len(df)
    df = df.rename(columns={"Sub Category": "Category", "Product Name": "Product", "Customer Location": "City", "Units Sold": "Units"})
    return df.sort_values("Date").reset_index(drop=True), pd.Series(log)


def charts(df, out: Path):
    m = df.groupby("Month")["Sales"].sum() / 1000
    fig, ax = plt.subplots(figsize=(9, 4.5))
    ax.bar(m.index.strftime("%b %y"), m.values, color=NAVY)
    for i, v in enumerate(m.values):
        ax.text(i, v + 8, f"{v:,.0f}K", ha="center", fontsize=9)
    ax.set(title="Monthly sales (₹ thousands)", ylabel="Sales (₹ K)")
    fig.tight_layout(); fig.savefig(out / "monthly_sales.png", dpi=150); plt.close(fig)

    p = (df.groupby("Product")["Sales"].sum() / df["Sales"].sum() * 100).sort_values()
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.barh(p.index, p.values, color=[ROSE if i == len(p) - 1 else NAVY for i in range(len(p))])
    ax.set(title="Share of sales by product (%)", xlabel="% of total sales")
    fig.tight_layout(); fig.savefig(out / "product_share.png", dpi=150); plt.close(fig)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", default="data/raw")
    ap.add_argument("--out", default="output")
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(exist_ok=True)
    files = sorted(Path(a.input).glob("*.xlsx"))
    df, log = clean([read_workbook(f) for f in files])
    df.drop(columns=["Month_End_Date"]).to_csv(out / "GlowCraft_Sales_Consolidated.csv", index=False)
    log.to_csv(out / "cleaning_log.csv", header=["value"])
    print("\n== CLEANING LOG ==\n", log.to_string())

    monthly = df.groupby("Month").agg(Rows=("Units", "size"), Units=("Units", "sum"), Sales=("Sales", "sum"))
    monthly["MoM_%"] = (monthly["Sales"].pct_change() * 100).round(1)
    print("\n== MONTHLY ==\n", monthly.to_string())
    prod = df.groupby(["Category", "Product"]).agg(Units=("Units", "sum"), Sales=("Sales", "sum")).sort_values("Sales", ascending=False)
    prod["Share_%"] = (100 * prod["Sales"] / prod["Sales"].sum()).round(1)
    print("\n== PRODUCTS ==\n", prod.to_string())
    city = df[df["City_Reliable"]].groupby("City").agg(Units=("Units", "sum"), Sales=("Sales", "sum"))
    city["Share_%"] = (100 * city["Sales"] / city["Sales"].sum()).round(1)
    print("\n== CITY ==\n", city.sort_values("Sales", ascending=False).to_string())
    monthly.to_csv(out / "monthly_summary.csv"); prod.to_csv(out / "product_summary.csv"); city.to_csv(out / "city_summary.csv")
    charts(df, out)
    print(f"\nDone. Files saved in {out.resolve()}")


if __name__ == "__main__":
    main()

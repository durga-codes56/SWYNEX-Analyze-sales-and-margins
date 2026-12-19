#!/usr/bin/env python3
"""Reproducible SWYNEX Task 2 sales and margin analysis."""
from pathlib import Path
import argparse
import pandas as pd
import numpy as np

REQUIRED = ["order_id", "date", "region", "category", "quantity",
            "unit_price", "unit_cost", "returned"]

def clean_and_analyze(frame):
    missing = [c for c in REQUIRED if c not in frame.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    x = frame.copy().drop_duplicates()
    x["date_parsed"] = pd.to_datetime(x["date"], errors="coerce")
    x["category"] = x["category"].astype("string").str.strip().str.title()
    x["region"] = x["region"].astype("string").str.strip().str.title()
    valid = (
        x["order_id"].notna() & x["date_parsed"].notna() &
        x["region"].notna() & x["region"].ne("") &
        x["category"].notna() & x["category"].ne("") &
        x["quantity"].notna() & x["unit_price"].notna() & x["unit_cost"].notna() &
        x["returned"].isin([0, 1]) & (x["quantity"] > 0) &
        (x["unit_price"] >= 0) & (x["unit_cost"] >= 0) &
        (x["unit_cost"] <= x["unit_price"])
    )
    y = x.loc[valid].copy()
    y["month"] = y["date_parsed"].dt.to_period("M").astype(str)
    y["net_sales"] = np.where(y["returned"].eq(0), y["quantity"] * y["unit_price"], 0.0)
    y["cost_of_goods_sold"] = np.where(y["returned"].eq(0), y["quantity"] * y["unit_cost"], 0.0)
    y["gross_profit"] = y["net_sales"] - y["cost_of_goods_sold"]
    return y

def summarize(clean, by):
    result = clean.groupby(by).agg(
        valid_transactions=("order_id", "size"),
        returned_transactions=("returned", "sum"),
        net_sales=("net_sales", "sum"),
        cost_of_goods_sold=("cost_of_goods_sold", "sum"),
        gross_profit=("gross_profit", "sum")
    ).reset_index()
    result["margin_pct"] = np.where(result.net_sales != 0,
                                    result.gross_profit / result.net_sales, np.nan)
    result["return_rate"] = result.returned_transactions / result.valid_transactions
    return result

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input_csv", help="Path to supplied retail sales CSV")
    parser.add_argument("--output-dir", default="analysis_output")
    args = parser.parse_args()
    source = Path(args.input_csv)
    out = Path(args.output_dir)
    out.mkdir(parents=True, exist_ok=True)

    raw = pd.read_csv(source)
    cleaned = clean_and_analyze(raw)
    cleaned.to_csv(out / "cleaned_retail_sales.csv", index=False)
    for label, keys in {
        "monthly_summary": ["month"],
        "category_summary": ["category"],
        "region_summary": ["region"],
        "month_category_summary": ["month", "category"],
        "month_region_category_summary": ["month", "region", "category"],
    }.items():
        summarize(cleaned, keys).to_csv(out / f"{label}.csv", index=False)

    sales = cleaned.net_sales.sum()
    profit = cleaned.gross_profit.sum()
    margin = profit / sales if sales else None
    rate = cleaned.returned.sum() / len(cleaned) if len(cleaned) else None
    print(f"Valid rows: {len(cleaned)}")
    print(f"Net sales: {sales:,.2f}")
    print(f"Gross profit: {profit:,.2f}")
    print(f"Gross margin: {'N/A' if margin is None else f'{margin:.2%}'}")
    print(f"Return rate: {'N/A' if rate is None else f'{rate:.2%}'}")
    print(f"Output folder: {out.resolve()}")

if __name__ == "__main__":
    main()

"""Exploratory data analysis of retail orders.

Reconstructed from the bachelor's minor project report. The report's
Results chapter (Figures 8.1-8.3) grouped a transactions table
``df_new`` by customer/country to count orders and sum spend, and by
month to show order volume over time. Those three analyses are
implemented here as small, testable functions.

One correction versus the report: orders are counted as distinct
invoices (``nunique``) rather than invoice rows (``count``), because a
single invoice can contain many line items.
"""

from __future__ import annotations

import pandas as pd

# Map common retail-export column names onto the report's column names.
COLUMN_ALIASES = {
    "CustomerID": "cust_id",
    "Customer ID": "cust_id",
    "cust_id": "cust_id",
    "Country": "country",
    "country": "country",
    "InvoiceNo": "invoice_num",
    "Invoice": "invoice_num",
    "invoice_num": "invoice_num",
    "InvoiceDate": "invoice_date",
    "invoice_date": "invoice_date",
    "amount_spent": "amount_spent",
}

REQUIRED_COLUMNS = ["cust_id", "country", "invoice_num", "invoice_date"]


def load_and_clean(path: str) -> pd.DataFrame:
    """Load a retail orders CSV and normalize it to the report's schema."""
    df = pd.read_csv(path)
    df = df.rename(columns={c: COLUMN_ALIASES[c] for c in df.columns if c in COLUMN_ALIASES})

    if "amount_spent" not in df.columns:
        if {"Quantity", "UnitPrice"}.issubset(df.columns):
            df["amount_spent"] = df["Quantity"] * df["UnitPrice"]
        elif {"quantity", "unit_price"}.issubset(df.columns):
            df["amount_spent"] = df["quantity"] * df["unit_price"]

    missing = [c for c in REQUIRED_COLUMNS + ["amount_spent"] if c not in df.columns]
    if missing:
        raise ValueError(f"Dataset is missing required columns: {missing}")

    df = df.copy()
    df["invoice_date"] = pd.to_datetime(df["invoice_date"], errors="coerce")
    df["amount_spent"] = pd.to_numeric(df["amount_spent"], errors="coerce")
    df = df.dropna(subset=REQUIRED_COLUMNS + ["amount_spent"])
    return df


def orders_per_customer(df: pd.DataFrame) -> pd.DataFrame:
    """Figure 8.1: number of orders for each customer (by country)."""
    return (
        df.groupby(by=["cust_id", "country"], as_index=False)["invoice_num"]
        .nunique()
        .rename(columns={"invoice_num": "num_orders"})
        .sort_values("num_orders", ascending=False)
        .reset_index(drop=True)
    )


def money_spent(df: pd.DataFrame) -> pd.DataFrame:
    """Figure 8.2: total money spent by each customer (by country)."""
    return (
        df.groupby(by=["cust_id", "country"], as_index=False)["amount_spent"]
        .sum()
        .sort_values("amount_spent", ascending=False)
        .reset_index(drop=True)
    )


def monthly_orders(df: pd.DataFrame) -> pd.DataFrame:
    """Figure 8.3: number of orders per month (chronological)."""
    monthly = (
        df.assign(month=df["invoice_date"].dt.to_period("M").dt.to_timestamp())
        .groupby("month")["invoice_num"]
        .nunique()
        .rename("num_orders")
        .reset_index()
        .sort_values("month")
        .reset_index(drop=True)
    )
    return monthly


def summarize(df: pd.DataFrame) -> str:
    """Short text summary: shape, range, missing values, key totals."""
    lines = [
        f"Rows: {len(df)}",
        f"Customers: {df['cust_id'].nunique()}",
        f"Countries: {df['country'].nunique()}",
        f"Distinct invoices: {df['invoice_num'].nunique()}",
        f"Date range: {df['invoice_date'].min()} to {df['invoice_date'].max()}",
        f"Total amount spent: {df['amount_spent'].sum():,.2f}",
        "",
        "Missing values per column:",
        df.isna().sum().to_string(),
        "",
        "amount_spent descriptive statistics:",
        df["amount_spent"].describe().to_string(),
    ]
    return "\n".join(lines)

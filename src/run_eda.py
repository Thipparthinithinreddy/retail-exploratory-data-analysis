"""Run the retail EDA pipeline and save tables + charts.

Examples:
    python3 src/run_eda.py --demo
    python3 src/run_eda.py --input data/orders.csv --output-dir outputs
"""

from __future__ import annotations

import argparse
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

from eda import load_and_clean, money_spent, monthly_orders, orders_per_customer, summarize  # noqa: E402


def demo_frame() -> pd.DataFrame:
    """Tiny synthetic dataset for smoke-testing only (not original data)."""
    rows = [
        # cust_id, country, invoice_num, invoice_date, amount_spent
        (101, "United Kingdom", "INV1", "2011-01-05", 50.0),
        (101, "United Kingdom", "INV1", "2011-01-05", 25.0),  # 2nd line, same invoice
        (101, "United Kingdom", "INV2", "2011-02-11", 80.0),
        (102, "France", "INV3", "2011-02-20", 120.0),
        (103, "United Kingdom", "INV4", "2011-03-02", 40.0),
        (103, "United Kingdom", "INV5", "2011-03-15", 60.0),
        (103, "United Kingdom", "INV6", "2011-11-25", 200.0),
    ]
    df = pd.DataFrame(
        rows, columns=["cust_id", "country", "invoice_num", "invoice_date", "amount_spent"]
    )
    df["invoice_date"] = pd.to_datetime(df["invoice_date"])
    return df


def save_charts(orders, spent, monthly, output_dir: str) -> None:
    plt.figure(figsize=(10, 4))
    plt.plot(orders["cust_id"].astype(str), orders["num_orders"])
    plt.title("Number of Orders for different Customers")
    plt.xlabel("Customers ID")
    plt.ylabel("Number of Orders")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "orders_per_customer.png"), dpi=150)
    plt.close()

    plt.figure(figsize=(10, 4))
    plt.plot(spent["cust_id"].astype(str), spent["amount_spent"])
    plt.title("Money Spent by Customer")
    plt.xlabel("Customers ID")
    plt.ylabel("Money spent")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "money_spent.png"), dpi=150)
    plt.close()

    plt.figure(figsize=(10, 4))
    labels = monthly["month"].dt.strftime("%b_%y")
    plt.bar(labels, monthly["num_orders"])
    plt.title("Number of orders for different Months")
    plt.xlabel("Month and Year")
    plt.ylabel("Number of Orders")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "monthly_orders.png"), dpi=150)
    plt.close()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", help="Path to orders CSV")
    parser.add_argument("--output-dir", default="outputs")
    parser.add_argument("--demo", action="store_true", help="Run on synthetic demo data")
    args = parser.parse_args()

    if args.demo:
        df = demo_frame()
        print("Using synthetic demo data (not the original dataset).")
    elif args.input:
        df = load_and_clean(args.input)
    else:
        parser.error("Provide --input <csv> or --demo")

    os.makedirs(args.output_dir, exist_ok=True)
    orders = orders_per_customer(df)
    spent = money_spent(df)
    monthly = monthly_orders(df)

    orders.to_csv(os.path.join(args.output_dir, "orders_per_customer.csv"), index=False)
    spent.to_csv(os.path.join(args.output_dir, "money_spent.csv"), index=False)
    monthly.to_csv(os.path.join(args.output_dir, "monthly_orders.csv"), index=False)
    with open(os.path.join(args.output_dir, "summary.txt"), "w") as f:
        f.write(summarize(df) + "\n")
    save_charts(orders, spent, monthly, args.output_dir)

    print(summarize(df))
    print(f"\nWrote tables, summary, and charts to {args.output_dir}/")


if __name__ == "__main__":
    main()

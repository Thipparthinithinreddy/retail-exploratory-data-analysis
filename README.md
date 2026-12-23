# Explanatory Data Analysis — Retail Orders

A bachelor's minor project (2024) applying Exploratory Data Analysis (EDA) to a retail orders dataset: how many orders each customer places, how much each customer spends, and how order volume changes month to month.

> **About this repository:** This is a clean, reconstructed version built from the original project report. The report's Results chapter contained the three core pandas analyses and their charts, which are re-implemented here faithfully. The original dataset, notebook, and full analysis code were not in the report, so this repo provides a tidy, runnable pipeline that works on any CSV with the columns described below, plus a small synthetic demo dataset for smoke-testing. It is not claimed to be the original code. See `docs/original-report-notes.md` and the limitations below.

## Problem / objective

Before any modelling, understand the data: distributions, patterns, outliers, and trends. For this retail dataset the project asked three concrete questions:

1. How many orders does each customer place (by customer and country)?
2. How much money does each customer spend in total?
3. How does the number of orders vary by month?

## Approach

- Load and clean the transactions table (parse invoice dates, drop rows missing key fields, coerce numeric columns).
- **Orders per customer:** group by `cust_id` and `country`, count invoices.
- **Money spent:** group by `cust_id` and `country`, sum `amount_spent`.
- **Monthly analysis:** extract month from `invoice_date`, count orders per month.
- Visualize each result with matplotlib line/bar charts, matching the report's Figures 8.1–8.3.
- Also produce a quick dataset summary (shape, missing values, descriptive statistics) — the standard first EDA step described in the report's abstract.

One deliberate correction: the report counted invoice rows with `.count()`. This implementation counts **distinct invoices** (`nunique`) for "number of orders", since one invoice can span multiple line items. The grouping and intent are unchanged.

## Tech stack

- Python, pandas, matplotlib
- Report context also discusses NumPy, Seaborn, Plotly, Tableau/Power BI as EDA tools; the implemented analyses use pandas + matplotlib (`df_new`, `plt.plot` in the report).

## Dataset

The report does not name the dataset or its source. From the results chapter, the table (`df_new`) has at least these columns:

| Column | Meaning |
|---|---|
| `cust_id` | Customer ID |
| `country` | Customer country |
| `invoice_num` | Invoice / order number |
| `invoice_date` | Invoice date |
| `amount_spent` | Amount spent on the line/order |

The monthly chart is titled "Number of orders for different Months (1st Dec 2010 – 9th Dec 2011)", so the data covers roughly December 2010 to December 2011. No dataset is committed to this repo; place your CSV at `data/orders.csv` (see `data/README.md`). Common retail-export column names (e.g. `CustomerID`, `InvoiceNo`, `InvoiceDate`, `Country`) are mapped automatically if present, and `amount_spent` is derived from `Quantity * UnitPrice` when those columns exist instead.

## Results (as reported)

- **Orders per customer (Figure 8.1):** most customers place relatively few orders, with a small number of very high-volume customers (spikes up to roughly 8,000 counted invoice rows for the top customer in the chart).
- **Money spent (Figure 8.2):** total spend per customer is similarly skewed — a few customers account for very large totals (chart axis up to about 250,000 dollars), while most spend far less.
- **Monthly orders (Figure 8.3):** order volume rises through autumn 2011, peaking in November 2011 (roughly 2,600+ orders on the chart), with December 2011 lower because the data ends on 9 December.

These are readings of the report's charts; exact underlying numbers were not tabulated in the report, so no precise metrics are claimed here. Re-running the pipeline on the original dataset will produce the exact tables.

## Repository structure

```text
.
├── src/
│   ├── eda.py        # Cleaning + the three analyses + plotting helpers
│   └── run_eda.py    # CLI: run on a CSV, or --demo on synthetic data
├── tests/
│   └── test_eda.py
├── data/
│   └── README.md     # Expected columns; dataset itself is not committed
├── outputs/          # Generated charts/tables go here (git-ignored)
├── requirements.txt
└── .gitignore
```

## How to run

```bash
pip install -r requirements.txt

# Smoke test on a small synthetic dataset (not the original data):
python3 src/run_eda.py --demo

# On the real dataset:
python3 src/run_eda.py --input data/orders.csv --output-dir outputs

# Tests:
python3 -m unittest discover -s tests -v
```

Outputs: `orders_per_customer.csv`, `money_spent.csv`, `monthly_orders.csv`, `summary.txt`, and three PNG charts in the output directory.

## Limitations and future work

- Original dataset and notebook are missing; results above are chart readings, not recomputed values.
- Customer-level line plots over thousands of IDs are hard to read; top-N bar charts, distributions (histograms/box plots), cohort/RFM segmentation, and country-level breakdowns would communicate the same findings better.
- Natural next steps: RFM segmentation, repeat-purchase/cohort analysis, outlier treatment for wholesale-scale customers, and a forecasting baseline for monthly orders.

## Project context

- Bachelor's minor project, CSE (AI & ML), MLRITM, affiliated to JNTU Hyderabad
- Team project by T. Nithin Reddy and Ch. Sathvik, guided by Mrs. Keerthi
- Period: May – July 2024 (per report certificate)
- Note: the report title uses "Explanatory Data Analysis"; the standard term, used in the report body, is Exploratory Data Analysis.

# GlowCraft Sales Analysis

![Python](https://img.shields.io/badge/Python-pandas-3776AB?logo=python&logoColor=white)
![Excel](https://img.shields.io/badge/Source-Excel-217346?logo=microsoftexcel&logoColor=white)
![Dashboard](https://img.shields.io/badge/Dashboard-HTML%2FCSS%2FJavaScript-E34F26?logo=html5&logoColor=white)
![Data](https://img.shields.io/badge/Data-Synthetic%20sample-lightgrey)

A sales analytics project that consolidates seven monthly Excel workbooks into one validated dataset and an interactive dashboard. The project explores sales performance, product mix, category trends and city-level results for a fictional beauty and personal-care brand.

[🚀 **Open Live Interactive Dashboard**](https://shaikhurrehman72814-dev.github.io/Glow-Craft-sales-analysis/GlowCraft_Dashboard.html)

## Project at a glance

| Metric | Result |
|---|---:|
| Reporting period | 1 Jan – 31 Jul 2026 |
| Transactions | 713 |
| Products | 10 |
| Categories | 4 |
| Cities | 4 |
| Units sold | 12,139 |
| Total sales | ₹62,19,761 (₹6.22M) |
| Sales growth, January to July | 35.5% |

> **Data note:** GlowCraft is a fictional business. The dataset is synthetic sample data, not actual company or customer information.

## Business problem

The source data was split across seven Excel workbooks. Category, product and city labels appeared only on the first row of each block, leaving blank cells that made filtering and aggregation unreliable. The goal was to consolidate the files, validate the records, answer the business brief and present the results in an accessible dashboard.

The original analysis brief focused on:
1. Sales by product and city.
2. Units sold by sub-category.
3. The top three selling products.

## Interactive dashboard

[🚀 **Open GlowCraft Live Dashboard**](https://shaikhurrehman72814-dev.github.io/Glow-Craft-sales-analysis/GlowCraft_Dashboard.html)

The dashboard is also available as [`GlowCraft_Dashboard.html`](GlowCraft_Dashboard.html) in this repository. For local viewing, download the file and open it in a modern browser. The dashboard contains the transaction data, so it can be used locally without a server or installation.

Dashboard features:
- Filters for month, category, city and product, including chart-based filtering.
- KPI cards for units, average sale, transactions, leading product and leading city.
- Monthly sales trend and month-on-month change.
- Category and product sales visualisations.
- City comparison, category trends and product-by-city heatmap.
- Top-three product ranking.
- Searchable, sortable transaction table with filtered CSV export.
- Responsive layout for desktop and mobile screens.

## Technical workflow

```text
7 monthly Excel workbooks
        ↓
Read each workbook and identify its header
        ↓
Combine records and fill down grouped labels
        ↓
Validate dates, values, duplicates and totals
        ↓
Create consolidated dataset and summary tables
        ↓
Build charts and interactive HTML dashboard
```

The data preparation and analysis are implemented in [`python/glowcraft_analysis.py`](python/glowcraft_analysis.py).

## Tools and technologies

| Technology | Purpose |
|---|---|
| Excel (.xlsx) | Source workbooks |
| Python, pandas, openpyxl | Data ingestion, cleaning and validation |
| matplotlib | Static charts |
| HTML, CSS, JavaScript | Interactive dashboard and SVG charts |

## Data preparation and validation

- Combined seven monthly workbooks into 713 transaction records.
- Filled down missing category, product and city labels within each workbook.
- Checked that each product maps to one category.
- Corrected two January sales values to match units multiplied by list price; retained the reported values for traceability.
- Checked for duplicate records, invalid dates and invalid numeric values; none were removed.
- Reconciled monthly, product and city summaries against the same overall total.

The detailed checks are recorded in [`data/cleaning_log.csv`](data/cleaning_log.csv). The consolidated dataset is available at [`data/GlowCraft_Sales_Consolidated.csv`](data/GlowCraft_Sales_Consolidated.csv).

## Key findings

| Area | Finding |
|---|---|
| Sales trend | Sales increased from ₹772K in January to ₹1.05M in July (+35.5%). |
| Category mix | Skincare 32.6%; Hair Care 29.6%; Makeup 29.3%; Body Care 8.5% of sales. |
| Top products | Sunscreen SPF 50, Hair Serum 50ml and Foundation Beige together generated 39.4% of sales. |
| Units by category | Skincare 3,806; Hair Care 3,597; Makeup 3,409; Body Care 1,327. |
| City mix | Delhi contributed 34.1% of sales, followed by Mumbai (26.3%), Bangalore (23.0%) and Pune (16.7%). |
| Average transaction value | ₹8,723 overall; Pune was lowest at ₹8,162 and Bangalore highest at ₹9,041. |

## Business recommendations

These are hypotheses to investigate, not proven causes:
1. Monitor stock availability for the three leading products, which account for 39.4% of sales.
2. Investigate the large difference in Hair Serum sales between Delhi and Mumbai before changing local marketing or inventory.
3. Test relevant product bundles to increase the value of transactions containing lower-priced, high-volume items.
4. Explore cross-selling opportunities in Pune, where average transaction value is the lowest among the four cities.
5. Review the Body Care range, which currently represents 8.5% of sales and contains one product in this dataset.

## Repository structure

```text
Glow-Craft-sales-analysis/
├── README.md
├── GlowCraft_Dashboard.html
├── data/
│   ├── raw/
│   ├── GlowCraft_Sales_Consolidated.csv
│   ├── monthly_summary.csv
│   ├── product_summary.csv
│   ├── city_summary.csv
│   └── cleaning_log.csv
├── python/
│   ├── glowcraft_analysis.py
│   └── requirements.txt
└── images/
    ├── dashboard_preview.png
    ├── monthly_sales.png
    └── product_share.png
```

## Run the analysis

Clone the repository and install the listed dependencies:

```bash
git clone https://github.com/shaikhurrehman72814-dev/Glow-Craft-sales-analysis.git
cd Glow-Craft-sales-analysis
pip install -r python/requirements.txt
python python/glowcraft_analysis.py --input data/raw --out output
```

To view the dashboard, open `GlowCraft_Dashboard.html` directly in your browser.

## Limitations and next steps

- The dataset is synthetic and should be treated as an illustrative portfolio project.
- The seven-month period is too short to assess seasonality.
- The dataset does not include costs, margins, returns or customer-level information; profitability and repeat-purchase analysis are therefore out of scope.
- January contains an unusual concentration of records dated 31 January, so its daily trend is not reliable.
- Future work could add margin analysis, quarterly forecasting and a Power BI version of the dashboard.

## Skills demonstrated

Data cleaning and validation · Python/pandas data wrangling · Exploratory data analysis · KPI development · Sales and product analysis · Data visualisation · Interactive dashboard development · Business insight communication

## Author

**Abdul Rehman Shaikh**  
GitHub: [shaikhurrehman72814-dev](https://github.com/shaikhurrehman72814-dev)

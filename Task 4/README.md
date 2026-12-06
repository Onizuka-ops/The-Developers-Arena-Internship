# E-Commerce Sales Data Analysis (Week 4 Capstone Project)

## 1. Project Overview
This project implements a complete, production-style Python data analysis and visualization pipeline for **E-Commerce Sales Data (Option 4)**.
- **Goals & Objectives:** Load raw sales transactions, validate schema integrity, clean anomalies (duplicates, missing values, negative prices), compute key performance indicators (KPIs), generate three distinct Matplotlib visualizations (Bar, Line, Pie), and compile an automated analytical report with actionable business insights.

---

## 2. Setup Instructions
### Prerequisites
- Python 3.9 or higher
- `pip` package manager

### Installation & Execution
1. Clone or extract the repository and navigate to the project root:
   ```bash
   cd ecommerce_sales_analysis
   ```
2. Install required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the end-to-end analysis pipeline or open the interactive notebook:
   ```bash
   python main.py
   # or
   jupyter notebook analysis.ipynb
   ```
4. Run automated validation tests:
   ```bash
   python main.py --test
   ```

---

## 3. Code Structure
```text
ecommerce_sales_analysis/
├── data/
│   ├── raw_ecommerce_sales.csv       # Raw input transaction records (with anomalies)
│   └── cleaned_ecommerce_sales.csv   # Validated & enriched dataset produced by pipeline
├── visualizations/
│   ├── sales_by_category_bar.png     # Bar chart comparing revenue across categories
│   ├── monthly_revenue_trend_line.png# Line chart tracking monthly revenue & Q4 spike
│   └── regional_share_pie.png        # Pie chart showing regional revenue distribution
├── report/
│   └── analysis_report.md            # Complete generated report with metrics & insights
├── main.py                           # Modular ETL, analysis, charting & test script
├── analysis.ipynb                    # Executed Jupyter Notebook with embedded charts
├── requirements.txt                  # Python dependencies
└── README.md                         # Project documentation & submission guide
```

---

## 4. Visual Documentation
The pipeline automatically exports high-resolution (300 DPI) charts into `visualizations/`:
- **Bar Chart (`sales_by_category_bar.png`):** Compares total revenue across 5 product categories with direct value annotations.
- **Line Chart (`monthly_revenue_trend_line.png`):** Tracks revenue across all 12 months with shaded area fill to highlight Q4 seasonal growth.
- **Pie Chart (`regional_share_pie.png`):** Illustrates percentage revenue contribution by region with an exploded leader slice.

*(See `report/analysis_report.md` for embedded visual outputs and full commentary.)*

---

## 5. Technical Details
- **Architecture:** Modular 4-stage pipeline (`load_data` -> `clean_data` -> `analyze_data` -> `create_visualizations` / `generate_report`) with structured `logging` and exception handling (`FileNotFoundError`, `ValueError`).
- **Data Structures & Algorithms:**
  - Uses `pandas.DataFrame` for vectorized filtering, deduplication (`drop_duplicates`), null removal (`dropna`), datetime period extraction (`dt.to_period('M')`), and `groupby` hash-table aggregations ($O(N)$ time complexity).
  - Uses `matplotlib.pyplot` object-oriented `Figure` and `Axes` APIs for deterministic styling and memory-safe rendering (`plt.close()`).

---

## 6. Testing Evidence
Running `python main.py --test` executes automated assertions against synthetic edge-case records (duplicate `order_id`, negative `unit_price`, and valid transactions):
```text
2026-12-06 11:17:00 [INFO] Cleaned dataset: 2 valid records remaining.
2026-12-06 11:17:00 [INFO] All validation tests passed successfully!
```
Full dataset execution (`python main.py`) verified:
- **Raw Records Loaded:** 502
- **Cleaning Summary:** 2 duplicates removed, 2 null rows removed, 1 negative-price row removed -> **497 clean orders** processed.

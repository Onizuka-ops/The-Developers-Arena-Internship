import os
import sys
import logging
import pandas as pd
import matplotlib.pyplot as plt

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)


def load_data(filepath: str) -> pd.DataFrame:
    """Load dataset from CSV with file and schema validation."""
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Dataset not found at: {filepath}")
    df = pd.read_csv(filepath)
    if df.empty:
        raise ValueError("Loaded dataset is empty.")

    required_cols = {"order_id", "order_date", "category", "region", "quantity", "unit_price"}
    missing_cols = required_cols - set(df.columns)
    if missing_cols:
        raise ValueError(f"Missing required columns: {missing_cols}")

    logging.info(f"Loaded {len(df)} raw records from {filepath}")
    return df


def clean_data(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Clean missing values, duplicates, invalid entries, and engineer features."""
    stats = {"initial_rows": len(df)}

    df = df.drop_duplicates(subset=["order_id"]).copy()
    stats["duplicates_removed"] = stats["initial_rows"] - len(df)

    before_na = len(df)
    df = df.dropna(subset=["order_date", "category", "quantity", "unit_price"])
    stats["null_rows_removed"] = before_na - len(df)

    before_valid = len(df)
    df = df[(df["quantity"] > 0) & (df["unit_price"] > 0)]
    stats["invalid_rows_removed"] = before_valid - len(df)

    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    df = df.dropna(subset=["order_date"])
    df["month"] = df["order_date"].dt.to_period("M").astype(str)
    df["total_revenue"] = (df["quantity"] * df["unit_price"]).round(2)

    stats["clean_rows"] = len(df)
    logging.info(f"Cleaned dataset: {stats['clean_rows']} valid records remaining.")
    return df, stats


def analyze_data(df: pd.DataFrame) -> dict:
    """Calculate summary KPIs and category/monthly/regional aggregations."""
    total_rev = df["total_revenue"].sum()
    total_orders = len(df)
    avg_order_value = df["total_revenue"].mean()

    category_sales = df.groupby("category")["total_revenue"].sum().sort_values(ascending=False)
    monthly_sales = df.groupby("month")["total_revenue"].sum().sort_index()
    region_sales = df.groupby("region")["total_revenue"].sum().sort_values(ascending=False)

    print(f"Total Revenue: ${total_rev:,.2f}")
    print(f"Total Orders: {total_orders}")
    print(f"Average Order Value (AOV): ${avg_order_value:,.2f}")

    return {
        "total_revenue": total_rev,
        "total_orders": total_orders,
        "avg_order_value": avg_order_value,
        "category_sales": category_sales,
        "monthly_sales": monthly_sales,
        "region_sales": region_sales,
    }


def create_visualizations(results: dict, output_dir: str = "visualizations") -> list[str]:
    """Generate Bar, Line, and Pie charts using Matplotlib."""
    os.makedirs(output_dir, exist_ok=True)
    saved_files = []

    # 1. Bar Chart: Sales by Product Category
    cat_data = results["category_sales"]
    plt.bar(cat_data.index, cat_data.values)
    plt.title("Sales by Product Category (2026)")
    plt.xlabel("Category")
    plt.ylabel("Revenue ($)")
    bar_path = os.path.join(output_dir, "sales_by_category_bar.png")
    plt.savefig(bar_path)
    plt.close()
    saved_files.append(bar_path)

    # 2. Line Chart: Monthly Revenue Trend
    monthly = results["monthly_sales"]
    plt.plot(monthly.index, monthly.values, marker="o")
    plt.title("Monthly Revenue Trend (2026)")
    plt.xlabel("Month")
    plt.ylabel("Revenue ($)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    line_path = os.path.join(output_dir, "monthly_revenue_trend_line.png")
    plt.savefig(line_path)
    plt.close()
    saved_files.append(line_path)

    # 3. Pie Chart: Regional Revenue Share
    reg = results["region_sales"]
    plt.pie(reg.values, labels=reg.index, autopct="%1.1f%%")
    plt.title("Revenue Share by Region (2026)")
    pie_path = os.path.join(output_dir, "regional_share_pie.png")
    plt.savefig(pie_path)
    plt.close()
    saved_files.append(pie_path)

    logging.info(f"Saved {len(saved_files)} charts to {output_dir}/")
    return saved_files


def run_tests() -> None:
    """Built-in unit & validation tests for pipeline integrity."""
    sample = pd.DataFrame({
        "order_id": ["T1", "T1", "T2", "T3"],
        "order_date": ["2026-05-01", "2026-05-01", "2026-05-02", "2026-05-03"],
        "category": ["Electronics", "Electronics", "Apparel", "Sports"],
        "region": ["North", "North", "South", "East"],
        "quantity": [2, 2, 1, 3],
        "unit_price": [100.0, 100.0, -10.0, 50.0]
    })
    cleaned, stats = clean_data(sample)
    assert len(cleaned) == 2, f"Expected 2 clean rows, got {len(cleaned)}"
    assert stats["duplicates_removed"] == 1
    assert stats["invalid_rows_removed"] == 1
    assert cleaned["total_revenue"].sum() == 350.0
    logging.info("All validation tests passed successfully!")


def main():
    if "--test" in sys.argv:
        run_tests()
        return

    try:
        raw_df = load_data("data/raw_ecommerce_sales.csv")
        clean_df, _ = clean_data(raw_df)
        clean_df.to_csv("data/cleaned_ecommerce_sales.csv", index=False)
        results = analyze_data(clean_df)
        create_visualizations(results, "visualizations")
        logging.info("Pipeline completed successfully.")
    except Exception as e:
        logging.error(f"Pipeline execution failed: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
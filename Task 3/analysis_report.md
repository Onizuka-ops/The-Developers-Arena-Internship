
# Sales Data Analysis Report

## 1. Project Overview

This project analyzes sales data using Python and Pandas.
The objective is to calculate important sales metrics,
identify the best-selling product, and generate useful insights.

## 2. Dataset Information

- Original Records: 100
- Records After Cleaning: 100
- Total Columns: 7
- Missing Values Initially: 0
- Duplicate Records Initially: 0

## 3. Data Cleaning

The following cleaning operations were performed:

- Converted the Date column into datetime format.
- Converted Quantity and Price into numeric values.
- Removed rows with missing essential information.
- Removed duplicate records.
- Replaced missing categorical values with 'Unknown'.
- Removed records with negative quantities or prices.
- Recalculated Total_Sales using Quantity * Price.

## 4. Sales Metrics

| Metric | Result |
|---|---:|
| Total Revenue | Rs. 12,365,048.00 |
| Total Quantity Sold | 478 |
| Average Transaction Value | Rs. 123,650.48 |
| Maximum Sale | Rs. 373,932.00 |
| Minimum Sale | Rs. 6,540.00 |
| Best Selling Product | Tablet |

## 5. Key Findings

- Total revenue generated was Rs. 12,365,048.00.
- A total of 478 units were sold.
- The average transaction value was Rs. 123,650.48.
- Tablet was the most frequently purchased product.

## 6. Conclusion

The analysis provides an overview of sales performance,
including revenue, quantity sold, and product popularity.

Pandas was used for data loading, cleaning, analysis,
and calculating the required metrics.

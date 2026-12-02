
# Global Superstore BI Dashboard

## 1. Project Overview

Global Superstore BI Dashboard is an interactive
Business Intelligence application designed to analyze
retail sales, profitability, products, customers,
and regional performance.

The dashboard helps users explore business data
and identify important trends and insights.

## 2. Dataset

**Dataset Name:** Global Superstore

**Source:** Kaggle

**Dataset Link:**
https://www.kaggle.com/datasets/apoorvaappz/global-super-store-dataset

The dataset contains information about:
- Customer orders
- Products and categories
- Sales and profit
- Regions and markets
- Shipping information
- Customer segments

## 3. Technologies Used

- Python
- Pandas
- NumPy
- Streamlit
- Plotly

## 4. Dashboard Features

### Interactive Filters
- Order Date Range
- Region
- Product Categories
- Customer Segment
- Market

### KPI Cards
- Total Sales
- Total Profit
- Total Orders
- Units Sold
- Profit Margin

### Interactive Visualizations
- Monthly Sales Trend
- Monthly Profit Trend
- Sales by Product Category
- Top 10 Regions by Sales
- Product Sales vs Profit Relationship
- Product Category Drill-Down

### Additional Features
- Automated Business Insights
- Previous Period Comparison
- Filtered CSV Download
- Empty Filter Handling
- Custom Dashboard Theme

## 5. Project Structure

```text
Global_Superstore_Dashboard/
│
├── app.py
├── clean_data.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   ├── Global_Superstore2.csv
│   └── global_superstore_cleaned.csv
│
├── screenshots/
│   ├── dashboard_overview.png
│   ├── sales_trends.png
│   ├── category_region_analysis.png
│   ├── product_relationship.png
│   ├── category_drilldown.png
│   └── business_insights_download.png
│
└── .streamlit/
    └── config.toml
```

## 6. Installation

Install the required libraries:

```bash
python -m pip install -r requirements.txt
```

## 7. Run the Application

Run the following command:

```bash
python -m streamlit run app.py
```

## 8. Dashboard Screenshots

### Dashboard Overview

![Dashboard Overview](screenshots/dashboard_overview.png)

### Sales Trends

![Sales Trends](screenshots/sales_trends.png)

### Category and Region Analysis

![Category and Region Analysis](screenshots/category_region_analysis.png)

### Product Relationship

![Product Relationship](screenshots/product_relationship.png)

### Category Drill-Down

![Category Drill-Down](screenshots/category_drilldown.png)

### Business Insights and Download

![Business Insights](screenshots/business_insights_download.png)

## 9. Business Recommendations

Based on the analysis of the dataset:

1. Review the Tables sub-category pricing,
discounts and shipping costs because it generates
sales but has an overall negative profit.

2. Focus on Technology products because this
category contributes significantly to total sales
and profitability.

3. Strengthen customer retention strategies for
the Consumer segment because it represents
the largest contribution to sales and profit.

## 10. Live Dashboard

**Streamlit Application URL:**
t
[To be added after deploymen.](https://global-superstore-bi-dashboard-kue4sqyrpk4qkrr3rekpwn.streamlit.app/)

## 11. Project Conclusion

This project demonstrates how Business Intelligence
tools can transform retail transaction data into
interactive visualizations, performance indicators,
and actionable business insights.

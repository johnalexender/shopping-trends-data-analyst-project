# 🛍️ Shopping Mall Customer Behavior Analysis

Analyzes mall shopping trends and customer behavior using **Python (Pandas)** in Google Colab for data cleaning, **PostgreSQL** for storage and SQL analysis, and **Power BI** dashboards to visualize demographics, product categories, sales, and payment methods, supporting retail decision-making.

---

## 📌 Project Overview

The goal of this project is to transform raw shopping transaction data into meaningful business insights. The workflow covers the full analytics pipeline:

1. **Data Cleaning & Transformation**: Google Colab, Python, Pandas
2. **Database Management & SQL Analysis**: PostgreSQL, pgAdmin
3. **Interactive Visualization**: Microsoft Power BI

The analysis helps identify customer behavior patterns, popular product categories, purchasing trends, and business opportunities that can support shopping mall management.

---

## 🧰 Tech Stack

| Stage | Tool |
|-------|------|
| Data cleaning & EDA | Python, Pandas, Google Colab |
| Storage & querying | PostgreSQL 14, pgAdmin |
| Dashboarding | Microsoft Power BI |
| Source data | `Shopping_Trends.csv` |

---

## 🗂️ Repository Structure

```
├── data/
│   ├── Shopping_Trends.csv            # Raw dataset
│   └── shopping_trends_clean.csv      # Cleaned dataset
├── notebooks/
│   └── Shopping_Mall_Data_Clean.ipynb # Cleaning & preprocessing (Colab)
├── sql/
│   └── shopping_trends_queries.sql    # PostgreSQL analysis queries
├── dashboard/
│   └── Customer_Behavior_Dashboard.pbix
├── images/
│   ├── dashboard.png
│   ├── sql_query.png
│   └── colab_notebook.png
└── README.md
```

---

## 📊 Dataset

The dataset contains shopping transaction records with the following fields:

| Column | Description |
|--------|-------------|
| Customer ID | Unique customer identifier |
| Age / Gender | Customer demographics |
| Item Purchased / Category | Product and its category (e.g., Clothing, Footwear, Accessories) |
| Purchase Amount (USD) | Transaction value |
| Location | Customer's state |
| Size / Color | Product attributes |
| Season / Seasonal Trends | Season of purchase and shopping occasion |
| Review Rating | Customer rating of the product |
| Payment Method / Preferred Payment Method | Payment preferences |
| Shipping Type | Delivery option (Express, Free Shipping, Next Day Air, etc.) |
| Previous Purchases | Number of prior purchases |
| Frequency of Purchases | Weekly, Fortnightly, Annually, etc. |
| Customer Segmentation | New, Returning, Loyal, VIP |
| Delivery Time | Delivery duration |
| Number of Items Purchased | Items per order |

---

## ⚙️ Project Workflow

### 1. Data Cleaning with Python (Google Colab)
- Mounted Google Drive and loaded the dataset with Pandas
- Inspected structure using `head()`, `info()`, and summary statistics
- Handled missing values and duplicates
- Standardized column names (lowercase, underscores) and data types
- Created derived columns such as `age_group` (Young Adult, Adult, Middle-aged, Senior)
- Exported the cleaned dataset for database import

### 2. Database & SQL Analysis (PostgreSQL + pgAdmin)
- Created the `shopping_trends` database and imported the cleaned CSV
- Wrote SQL queries using aggregations, CTEs, and window functions (e.g., `ROW_NUMBER() OVER (PARTITION BY ...)`)
- Example analyses:
  - Top 3 most purchased products per category
  - Customer count by segment (Loyal, Returning, New)
  - Revenue by category, age group, and season
  - Payment method and shipping type preferences

### 3. Dashboard with Power BI
Connected Power BI to PostgreSQL and built an interactive **Customer Behavior Dashboard** featuring:
- **KPI cards:** Number of Customers, Average Purchase Amount, Average Review Rating
- **Slicers:** Gender, Category, Shipping Type
- **Charts:** Revenue by Age Group, Sales by Age Group, Revenue by Category, Sales by Category, Customers by Season (donut chart)

---

## 🖼️ Screenshots

### Power BI Dashboard
![Customer Behavior Dashboard](images/dashboard.png)

### SQL Analysis in pgAdmin
![SQL Query](images/sql_query.png)

### Data Cleaning in Google Colab
![Colab Notebook](images/colab_notebook.png)

---

## 🔍 Key Insights

> Update these with your final findings.

- Customer segments are dominated by **Loyal** customers, followed by **Returning** and **New**
- Spending and sales vary across age groups, with some groups contributing noticeably higher revenue
- Purchases are spread across all four seasons, with Summer and Winter among the strongest
- Certain categories and products consistently rank highest in order volume

---

## 🚀 How to Run

1. **Clone the repository**
   ```bash
   git clone https://github.com/johnalexender/shopping-trends-data-analyst-project.git
   ```
2. **Clean the data:** open `notebooks/Shopping_Mall_Data_Clean.ipynb` in Google Colab, update the file path to your dataset, and run all cells.
3. **Load into PostgreSQL:** create a database named `shopping_trends`, then import the cleaned CSV into a table with pgAdmin.
4. **Run the SQL queries** in `sql/shopping_trends_queries.sql`.
5. **Open the dashboard:** open the `.pbix` file in Power BI Desktop and update the PostgreSQL connection to your server.

---

## 📈 Future Improvements

- Add customer clustering (e.g., RFM or K-Means segmentation)
- Build predictive models for purchase amount or customer churn
- Automate the pipeline with scheduled data refresh

---

## 👤 Author

**Your Name**
[GitHub](https://github.com/johnalexender) · [LinkedIn](https:linkedin.com/in/buhary-mohamed-asfaq-104a42253/)

---

## 📄 License

This project is licensed under the MIT License.

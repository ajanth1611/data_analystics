# Olist Brazilian E-Commerce — End-to-End Data Analytics Project

An end-to-end data analytics project built on the **Olist Brazilian E-Commerce** dataset, covering the full workflow from raw data cleaning and exploratory analysis in **Python**, to business querying in **PostgreSQL**, to interactive **Power BI** executive reporting.

---

## Project Overview

The goal of this project is to analyze e-commerce operations across four core pillars:
1. **Sales & Revenue Performance** — tracking revenue, order volume, payment methods, and top-performing product categories.
2. **Customer Behavior & Satisfaction** — evaluating customer counts, review scores across categories, and purchasing patterns.
3. **Delivery Operations & SLAs** — measuring on-time vs. late delivery rates, delay buckets, and regional fulfillment performance.
4. **Executive Reporting** — consolidating insights into a clean, navigable 3-page Power BI dashboard built for decision-makers.

---

## Tech Stack

* **Data Cleaning & EDA:** Python (`Pandas`, `NumPy`, `Matplotlib`, `Seaborn`)
* **Database & SQL Analysis:** PostgreSQL (Joins, Aggregations, CTEs, Subqueries, Window Functions)
* **BI & Visualization:** Power BI Desktop, DAX
* **Version Control:** Git & GitHub

---

## Workflow

### 1. Data Preparation & EDA (Python)
* Cleaned and merged raw Olist tables (orders, order items, customers, payments, reviews, products, sellers).
* Handled missing values, standardized date/timestamp formats, and removed anomalies.
* Conducted exploratory data analysis using `Matplotlib` and `Seaborn` to identify initial distributions, outliers, and trends.

### 2. Business Analysis (PostgreSQL)
* Loaded the cleaned dataset into PostgreSQL.
* Wrote structured SQL queries using **joins, aggregations, CTEs, subqueries, and window functions** to answer key business questions on:
  * Monthly and yearly revenue/order trends
  * Top revenue-generating product categories and seller hubs
  * Payment type distribution
  * Delivery delay patterns and customer review correlations

### 3. Interactive Dashboarding (Power BI & DAX)
Built a cohesive **3-page Power BI dashboard** with a unified navigation sidebar, synced slicers, and custom DAX measures:

* **Page 1 — Olist Business Dashboard:**
  * KPI cards for **Total Revenue**, **Avg. Monthly Revenue**, **Total Orders**, and **Total Customers**.
  * Monthly order trends, average review scores by category, top 10 product performance table with conditional data bars, and category order breakdown.
* **Page 2 — Olist Delivery Dashboard:**
  * KPI cards for **Delivered Orders**, **Late Delivery %**, **Average Review Score**, and **Avg. Delivery Days / On-Time %**.
  * Late orders by state, On-Time vs. Late order split, late delivery % by product category, Brazil-focused geographic map, and bucketed delivery delay analysis.
* **Page 3 — Olist Executive Overview:**
  * Yearly order growth, payment-type revenue breakdown, geographic seller summary table, and concise, data-backed recommendations.

---

## Key Insights

* **Payment Concentration:** Credit cards drive the majority of platform revenue, followed by boleto.
* **Delivery & Fulfillment:** Late deliveries are heavily concentrated in high-volume states (such as SP and RJ) and directly impact customer review scores.
* **Actionable Tracking:** Grouping delays into discrete buckets (e.g., *On Time*, *1–3 Days Late*, *4–7 Days Late*, *8–14 Days Late*, *15+ Days Late*) and tracking **average** review scores provides far clearer operational visibility than ungrouped totals.

---

## Repository Structure

```text
data_analystics/
├── notebooks/        # Python data cleaning & EDA notebooks
├── sql/              # PostgreSQL analysis queries (CTEs, joins, window functions)
├── dashboard/        # Power BI (.pbix) file and dashboard screenshots
└── README.md         # Project documentation

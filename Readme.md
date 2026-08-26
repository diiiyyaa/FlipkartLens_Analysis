# 🛍️ FlipKartLens

### E-Commerce Data Analytics & Business Intelligence Platform

FlipKartLens is an interactive e-commerce analytics platform built to analyze a Flipkart product catalogue and generate meaningful business insights from product pricing, discounts, categories, brands, and ratings.

The project combines **Python, Pandas, SQL, Streamlit, and Power BI** to transform raw e-commerce data into an interactive analytics experience.

---

## 🚀 Live Application

🔗 **Live Demo:** Add your Streamlit deployment link here

---

## 🎯 Project Objective

The objective of FlipKartLens is to analyze e-commerce product data and identify useful patterns related to:

- Product pricing
- Discounts and offers
- Product categories
- Brand presence
- Customer ratings
- Price distribution
- Category performance
- Product-level information

The project provides both **visual analytics** and an **AI-powered dataset analyst** to make the data easier to explore.

---

## ✨ Key Features

### 📊 Interactive Analytics Dashboard

Explore important metrics and visualizations including:

- Total products
- Average product rating
- Average discount
- Median selling price
- Products by category
- Top brands
- Selling price distribution

---

### 💡 Business Insights

The Insights section provides analytical information about:

- Minimum and maximum prices
- Median price
- Average and highest discounts
- Most represented product categories
- Leading brands

These insights can help understand product catalogue structure and pricing strategies.

---

### 🤖 AI Analyst

FlipKartLens includes a dataset-aware AI Analyst that allows users to ask questions about the catalogue using natural language.

Example questions:

> Which category has the most products?

> Which brand has the most products?

> What is the average selling price?

> What is the highest discount?

> What is the average rating?

> How many products are there?

> Give me a summary of the dataset.

The AI Analyst generates responses using the currently selected dataset and filters.

---

### 🔎 Product Explorer

The Product Explorer allows users to:

- Search products
- Search by brand
- Search by category
- View product prices
- View discounts
- View ratings
- Explore filtered results

---

### 🎯 Interactive Filters

Users can filter the catalogue based on:

- Category
- Brand
- Selling price
- Discount percentage

The dashboard dynamically updates based on the selected filters.

---

### 📁 Dataset Analysis

The Dataset section provides:

- Dataset preview
- Number of products
- Number of columns
- Missing-value analysis
- Unique-value analysis
- Data-type information

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Pandas | Data manipulation |
| NumPy | Numerical analysis |
| Streamlit | Interactive web application |
| SQL | Database analysis |
| SQLite | Local database |
| Power BI | Business intelligence dashboard |
| Matplotlib | Data visualization |

---

## 📂 Project Structure

```text
FlipKartLens/
│
├── dashboard/
│   └── Flipkart_Product_Analysis_Dashboard.pbix
│
├── data/
│   ├── flipkart_cleaned.csv
│   └── flipkart_products.csv
│
├── images/
│   ├── category_average_discount.png
│   ├── category_average_price.png
│   └── price_distribution.png
│
├── sql/
│   ├── analysis_queries.sql
│   ├── create_database.sql
│   ├── flipkart.db
│   ├── run_queries.py
│   │
│   └── results/
│       ├── above_category_average_price.csv
│       ├── average_discount_by_category.csv
│       ├── average_price_by_category.csv
│       ├── best_value_products.csv
│       ├── brand_performance.csv
│       ├── category_product_ranking.csv
│       ├── discount_categories.csv
│       ├── highest_discount_category.csv
│       ├── highest_discount_products.csv
│       ├── price_vs_rating.csv
│       ├── products_by_category.csv
│       ├── top_rated_products.csv
│       └── total_products.csv
│
├── src/
│   ├── app.py
│   ├── clean_data.py
│   ├── eda.py
│   └── interactive_eda.py
│
├── .streamlit/
│   └── config.toml
│
├── requirements.txt
└── README.md

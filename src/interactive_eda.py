import pandas as pd
import plotly.express as px

# Load cleaned data
df = pd.read_csv("data/flipkart_cleaned.csv")

# --------------------------------------------------
# 1. Category-wise Product Count
# --------------------------------------------------

category_count = (
    df["category"]
    .value_counts()
    .head(10)
    .reset_index()
)

category_count.columns = ["category", "product_count"]

fig1 = px.bar(
    category_count,
    x="product_count",
    y="category",
    orientation="h",
    title="Top 10 Product Categories",
    text="product_count",
    template="plotly_dark"
)

fig1.update_layout(
    yaxis=dict(categoryorder="total ascending"),
    hovermode="y"
)

fig1.show()


# --------------------------------------------------
# 2. Average Selling Price by Category
# --------------------------------------------------

avg_price = (
    df.groupby("category")["discounted_price"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig2 = px.bar(
    avg_price,
    x="discounted_price",
    y="category",
    orientation="h",
    title="Top 10 Categories by Average Selling Price",
    text_auto=".2f",
    template="plotly_dark"
)

fig2.update_layout(
    xaxis_title="Average Selling Price (₹)",
    yaxis_title="Category"
)

fig2.show()


# --------------------------------------------------
# 3. Average Discount by Category
# --------------------------------------------------

avg_discount = (
    df.groupby("category")["discount_percentage"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig3 = px.bar(
    avg_discount,
    x="discount_percentage",
    y="category",
    orientation="h",
    title="Top 10 Categories by Average Discount",
    text_auto=".1f",
    template="plotly_dark"
)

fig3.update_layout(
    xaxis_title="Average Discount (%)",
    yaxis_title="Category"
)

fig3.show()


# --------------------------------------------------
# 4. Price vs Discount Relationship
# --------------------------------------------------

sample_df = df.sample(
    min(3000, len(df)),
    random_state=42
)

fig4 = px.scatter(
    sample_df,
    x="retail_price",
    y="discounted_price",
    size="discount_percentage",
    hover_data=[
        "product_name",
        "brand",
        "category",
        "discount_percentage"
    ],
    title="Retail Price vs Selling Price",
    template="plotly_dark",
    opacity=0.65
)

fig4.update_layout(
    xaxis_title="Retail Price (₹)",
    yaxis_title="Selling Price (₹)"
)

fig4.show()


# --------------------------------------------------
# 5. Price Distribution
# --------------------------------------------------

price_df = df[
    df["discounted_price"] <=
    df["discounted_price"].quantile(0.99)
]

fig5 = px.histogram(
    price_df,
    x="discounted_price",
    nbins=50,
    title="Distribution of Selling Prices",
    template="plotly_dark"
)

fig5.update_layout(
    xaxis_title="Selling Price (₹)",
    yaxis_title="Number of Products"
)

fig5.show()


# --------------------------------------------------
# 6. Top Brands
# --------------------------------------------------

top_brands = (
    df["brand"]
    .value_counts()
    .head(15)
    .reset_index()
)

top_brands.columns = ["brand", "product_count"]

fig6 = px.bar(
    top_brands,
    x="product_count",
    y="brand",
    orientation="h",
    title="Top 15 Brands by Product Count",
    text="product_count",
    template="plotly_dark"
)

fig6.update_layout(
    yaxis=dict(categoryorder="total ascending")
)

fig6.show()


print("\nInteractive EDA completed successfully!")
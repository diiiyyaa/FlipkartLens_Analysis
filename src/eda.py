import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset
df = pd.read_csv("data/flipkart_cleaned.csv")

print("Dataset shape:", df.shape)

# --------------------------------------------------
# 1. Basic Statistics
# --------------------------------------------------

print("\nBasic Statistics:")
print(df[[
    "retail_price",
    "discounted_price",
    "discount_amount",
    "discount_percentage"
]].describe())

# --------------------------------------------------
# 2. Top Product Categories
# --------------------------------------------------

print("\nTop 10 Categories:")
print(df["category"].value_counts().head(10))

# --------------------------------------------------
# 3. Average Price by Category
# --------------------------------------------------

avg_price = (
    df.groupby("category")["discounted_price"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Categories by Average Selling Price:")
print(avg_price)

# --------------------------------------------------
# 4. Average Discount by Category
# --------------------------------------------------

avg_discount = (
    df.groupby("category")["discount_percentage"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Categories by Average Discount:")
print(avg_discount)

# --------------------------------------------------
# 5. Top Brands
# --------------------------------------------------

top_brands = (
    df["brand"]
    .value_counts()
    .head(10)
)

print("\nTop 10 Brands:")
print(top_brands)

# --------------------------------------------------
# 6. Most Expensive Products
# --------------------------------------------------

expensive_products = (
    df[
        ["product_name", "brand", "category", "discounted_price"]
    ]
    .sort_values(
        "discounted_price",
        ascending=False
    )
    .head(10)
)

print("\nTop 10 Most Expensive Products:")
print(expensive_products)

# --------------------------------------------------
# 7. Highest Discount Products
# --------------------------------------------------

highest_discount = (
    df[
        [
            "product_name",
            "brand",
            "category",
            "retail_price",
            "discounted_price",
            "discount_percentage"
        ]
    ]
    .sort_values(
        "discount_percentage",
        ascending=False
    )
    .head(10)
)

print("\nTop 10 Highest Discount Products:")
print(highest_discount)

# --------------------------------------------------
# 8. Products with Ratings
# --------------------------------------------------

rated_products = df[
    df["product_rating"].notna()
]

print("\nProducts with ratings:", len(rated_products))

if len(rated_products) > 0:

    print("\nAverage Product Rating:")
    print(rated_products["product_rating"].mean())

# --------------------------------------------------
# 9. Price Distribution
# --------------------------------------------------

plt.figure(figsize=(10, 6))

sns.histplot(
    df["discounted_price"],
    bins=50
)

plt.title("Distribution of Flipkart Selling Prices")
plt.xlabel("Selling Price")
plt.ylabel("Number of Products")

plt.tight_layout()

plt.savefig(
    "images/price_distribution.png"
)

plt.show()

# --------------------------------------------------
# 10. Category Price Analysis
# --------------------------------------------------

plt.figure(figsize=(10, 6))

avg_price.sort_values().plot(kind="barh")

plt.title("Top Categories by Average Selling Price")
plt.xlabel("Average Selling Price")
plt.ylabel("Category")

plt.tight_layout()

plt.savefig(
    "images/category_average_price.png"
)

plt.show()

# --------------------------------------------------
# 11. Category Discount Analysis
# --------------------------------------------------

plt.figure(figsize=(10, 6))

avg_discount.sort_values().plot(kind="barh")

plt.title("Top Categories by Average Discount")
plt.xlabel("Average Discount (%)")
plt.ylabel("Category")

plt.tight_layout()

plt.savefig(
    "images/category_average_discount.png"
)

plt.show()

print("\nEDA completed successfully!")
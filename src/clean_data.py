import pandas as pd
import ast
import re

# ==========================================================
# FLIPKARTLENS - DATA CLEANING
# ==========================================================

INPUT_FILE = "data/flipkart_products.csv"
OUTPUT_FILE = "data/flipkart_cleaned.csv"

# ----------------------------------------------------------
# 1. LOAD DATA
# ----------------------------------------------------------

df = pd.read_csv(INPUT_FILE)

print("=" * 60)
print("FLIPKARTLENS - DATA CLEANING")
print("=" * 60)

print(f"\nOriginal dataset shape: {df.shape}")

# ----------------------------------------------------------
# 2. REMOVE UNNECESSARY COLUMNS
# ----------------------------------------------------------

columns_to_drop = [
    "uniq_id",
    "product_url",
    "pid",
    "image",
    "description",
    "product_specifications"
]

df = df.drop(
    columns=columns_to_drop,
    errors="ignore"
)

# ----------------------------------------------------------
# 3. CLEAN PRICE COLUMNS
# ----------------------------------------------------------

df["retail_price"] = pd.to_numeric(
    df["retail_price"],
    errors="coerce"
)

df["discounted_price"] = pd.to_numeric(
    df["discounted_price"],
    errors="coerce"
)

# ----------------------------------------------------------
# 4. CLEAN RATINGS
# ----------------------------------------------------------

df["product_rating"] = pd.to_numeric(
    df["product_rating"],
    errors="coerce"
)

df["overall_rating"] = pd.to_numeric(
    df["overall_rating"],
    errors="coerce"
)

# ----------------------------------------------------------
# 5. CLEAN BRAND
# ----------------------------------------------------------

df["brand"] = (
    df["brand"]
    .astype("string")
    .str.strip()
)

df["brand"] = df["brand"].replace(
    ["", "nan", "None", "<NA>"],
    pd.NA
)

df["brand"] = df["brand"].fillna("Unknown")

# ----------------------------------------------------------
# 6. EXTRACT MAIN CATEGORY
# ----------------------------------------------------------

def extract_category(value):

    if pd.isna(value):
        return "Unknown"

    value = str(value).strip()

    # Try parsing list-like format
    try:

        parsed = ast.literal_eval(value)

        if isinstance(parsed, list) and len(parsed) > 0:

            category_path = str(parsed[0])

            main_category = category_path.split(" >> ")[0].strip()

            if main_category:
                return main_category

    except Exception:
        pass

    # Fallback method
    value = re.sub(
        r"[\[\]\"']",
        "",
        value
    )

    main_category = value.split(" >> ")[0].strip()

    if main_category:
        return main_category

    return "Unknown"


df["category"] = (
    df["product_category_tree"]
    .apply(extract_category)
)

# ----------------------------------------------------------
# 7. CLEAN CATEGORY
# ----------------------------------------------------------

df["category"] = (
    df["category"]
    .astype(str)
    .str.strip()
)

df["category"] = df["category"].replace(
    ["", "nan", "None"],
    "Unknown"
)

# ----------------------------------------------------------
# 8. REMOVE MISSING PRICES
# ----------------------------------------------------------

df = df.dropna(
    subset=[
        "retail_price",
        "discounted_price"
    ]
)

# ----------------------------------------------------------
# 9. REMOVE INVALID PRICES
# ----------------------------------------------------------

df = df[
    (df["retail_price"] > 0) &
    (df["discounted_price"] > 0)
]

# ----------------------------------------------------------
# 10. CALCULATE DISCOUNT AMOUNT
# ----------------------------------------------------------

df["discount_amount"] = (
    df["retail_price"] -
    df["discounted_price"]
)

# ----------------------------------------------------------
# 11. CALCULATE DISCOUNT PERCENTAGE
# ----------------------------------------------------------

df["discount_percentage"] = (
    df["discount_amount"] /
    df["retail_price"]
) * 100

# ----------------------------------------------------------
# 12. REMOVE INVALID DISCOUNTS
# ----------------------------------------------------------

df = df[
    (df["discount_percentage"] >= 0) &
    (df["discount_percentage"] <= 100)
]

# ----------------------------------------------------------
# 13. REMOVE DUPLICATES
# ----------------------------------------------------------

df = df.drop_duplicates()

# ----------------------------------------------------------
# 14. CLEAN TIMESTAMP
# ----------------------------------------------------------

df["crawl_timestamp"] = pd.to_datetime(
    df["crawl_timestamp"],
    errors="coerce"
)

# ----------------------------------------------------------
# 15. SORT DATA
# ----------------------------------------------------------

df = df.sort_values(
    "discounted_price",
    ascending=False
)

# ----------------------------------------------------------
# 16. SAVE CLEAN DATA
# ----------------------------------------------------------

df.to_csv(
    OUTPUT_FILE,
    index=False
)

# ----------------------------------------------------------
# 17. PRINT SUMMARY
# ----------------------------------------------------------

print("\nCleaning completed successfully!")

print("\nFinal dataset shape:")
print(df.shape)

print("\nFinal columns:")
for column in df.columns:
    print(" -", column)

print("\nMissing values:")
print(df.isnull().sum())

print("\nTop categories:")
print(
    df["category"]
    .value_counts()
    .head(15)
)

print("\nTop brands:")
print(
    df["brand"]
    .value_counts()
    .head(10)
)

print("\nCleaned dataset saved to:")
print(OUTPUT_FILE)

print("\n" + "=" * 60)
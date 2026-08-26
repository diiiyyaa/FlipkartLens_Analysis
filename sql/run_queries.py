import sqlite3
import pandas as pd
import os

DB_PATH = "sql/flipkart.db"
OUTPUT_DIR = "sql/results"

os.makedirs(OUTPUT_DIR, exist_ok=True)

conn = sqlite3.connect(DB_PATH)

queries = {
    "total_products": """
        SELECT COUNT(*) AS total_products
        FROM products;
    """,

    "products_by_category": """
        SELECT
            category,
            COUNT(*) AS product_count
        FROM products
        GROUP BY category
        ORDER BY product_count DESC;
    """,

    "average_price_by_category": """
        SELECT
            category,
            ROUND(AVG(retail_price), 2) AS avg_retail_price,
            ROUND(AVG(discounted_price), 2) AS avg_discounted_price
        FROM products
        GROUP BY category
        ORDER BY avg_retail_price DESC;
    """,

    "average_discount_by_category": """
        SELECT
            category,
            ROUND(AVG(discount_percentage), 2) AS avg_discount_percentage
        FROM products
        GROUP BY category
        ORDER BY avg_discount_percentage DESC;
    """,

    "top_rated_products": """
        SELECT
            product_name,
            category,
            brand,
            overall_rating,
            discounted_price
        FROM products
        WHERE overall_rating IS NOT NULL
        ORDER BY overall_rating DESC
        LIMIT 10;
    """,

    "highest_discount_products": """
        SELECT
            product_name,
            category,
            retail_price,
            discounted_price,
            discount_percentage
        FROM products
        WHERE discount_percentage > 0
        ORDER BY discount_percentage DESC
        LIMIT 10;
    """,

    "brand_performance": """
        SELECT
            brand,
            COUNT(*) AS product_count,
            ROUND(AVG(overall_rating), 2) AS avg_rating,
            ROUND(AVG(discount_percentage), 2) AS avg_discount
        FROM products
        WHERE brand != 'Unknown'
        GROUP BY brand
        HAVING COUNT(*) >= 5
        ORDER BY avg_rating DESC;
    """,

    "price_vs_rating": """
        SELECT
            category,
            ROUND(AVG(discounted_price), 2) AS avg_price,
            ROUND(AVG(overall_rating), 2) AS avg_rating
        FROM products
        WHERE overall_rating IS NOT NULL
        GROUP BY category
        ORDER BY avg_rating DESC;
    """,

    "discount_categories": """
        SELECT
            product_name,
            category,
            discount_percentage,
            CASE
                WHEN discount_percentage >= 50 THEN 'High Discount'
                WHEN discount_percentage >= 20 THEN 'Medium Discount'
                ELSE 'Low Discount'
            END AS discount_category
        FROM products
        ORDER BY discount_percentage DESC;
    """,

    "best_value_products": """
        SELECT
            product_name,
            category,
            brand,
            discounted_price,
            overall_rating,
            discount_percentage
        FROM products
        WHERE overall_rating IS NOT NULL
          AND discounted_price IS NOT NULL
        ORDER BY overall_rating DESC,
                 discount_percentage DESC
        LIMIT 20;
    """,

    "highest_discount_category": """
        SELECT
            category,
            ROUND(AVG(discount_percentage), 2) AS avg_discount
        FROM products
        GROUP BY category
        ORDER BY avg_discount DESC
        LIMIT 1;
    """,

    "above_category_average_price": """
        SELECT
            product_name,
            category,
            discounted_price
        FROM products p
        WHERE discounted_price >
        (
            SELECT AVG(discounted_price)
            FROM products
            WHERE category = p.category
        )
        ORDER BY discounted_price DESC
        LIMIT 20;
    """,

    "category_product_ranking": """
        SELECT
            product_name,
            category,
            overall_rating,
            discounted_price,
            RANK() OVER (
                PARTITION BY category
                ORDER BY overall_rating DESC
            ) AS category_rank
        FROM products
        WHERE overall_rating IS NOT NULL;
    """
}

for name, query in queries.items():
    try:
        df = pd.read_sql_query(query, conn)

        output_file = os.path.join(OUTPUT_DIR, f"{name}.csv")
        df.to_csv(output_file, index=False)

        print(f"\n{'=' * 60}")
        print(f"{name.upper()}")
        print(f"{'=' * 60}")
        print(df.head(10).to_string(index=False))
        print(f"\nSaved → {output_file}")

    except Exception as e:
        print(f"\nERROR in {name}: {e}")

conn.close()

print("\n" + "=" * 60)
print("ALL SQL QUERIES EXECUTED")
print("=" * 60)
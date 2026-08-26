#Total number of products
SELECT COUNT(*) AS total_products
FROM products;

#Products by Category
SELECT
    category,
    COUNT(*) AS product_count
FROM products
GROUP BY category
ORDER BY product_count DESC;


#Average price by Category
SELECT
    category,
    ROUND(AVG(retail_price), 2) AS avg_retail_price,
    ROUND(AVG(discounted_price), 2) AS avg_discounted_price
FROM products
GROUP BY category
ORDER BY avg_retail_price DESC;

#Average Discount by Category
SELECT
    category,
    ROUND(AVG(discount_percentage), 2) AS avg_discount_percentage
FROM products
GROUP BY category
ORDER BY avg_discount_percentage DESC;

#Top rated prodcuts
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

#Highest discounted products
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

#Brand Performance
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

#Price Vs Rating
SELECT
    category,
    ROUND(AVG(discounted_price), 2) AS avg_price,
    ROUND(AVG(overall_rating), 2) AS avg_rating
FROM products
WHERE overall_rating IS NOT NULL
GROUP BY category
ORDER BY avg_rating DESC;

#Discount Category using CASE statement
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

#Best Value Products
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

#Category with the highest average discount
SELECT
    category,
    ROUND(AVG(discount_percentage), 2) AS avg_discount
FROM products
GROUP BY category
ORDER BY avg_discount DESC
LIMIT 1;

#Products priced above their category average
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

#Rank products within each category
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
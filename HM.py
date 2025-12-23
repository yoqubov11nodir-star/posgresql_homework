#1) SELECT
#     p.product_name,
#     SUM(od.quantity) AS total_quantity,
#     p.unit_price
# FROM products p
# JOIN order_details od ON p.product_id = od.product_id
# GROUP BY p.product_name, p.unit_price
# HAVING p.unit_price < 20
# ORDER BY total_quantity DESC;

# 2) SELECT COUNT(*) AS company_count
# FROM customers c
# JOIN orders o ON c.customer_id = o.customer_id
# WHERE c.city = 'London'
# GROUP BY c.customer_id
# HAVING COUNT(o.order_id) < 5;

# 3) SELECT
#     c.category_name,
#     p.product_name,
#     p.unit_price
# FROM categories c
# JOIN products p ON c.category_id = p.category_id
# WHERE p.unit_price = (
#     SELECT MAX(p2.unit_price)
#     FROM products p2
#     WHERE p2.category_id = c.category_id
# );


# 4) SELECT
#     c.company_name,
#     COUNT(o.order_id) AS total_orders
# FROM customers c
# JOIN orders o ON c.customer_id = o.customer_id
# GROUP BY c.company_name
# ORDER BY total_orders DESC
# LIMIT 10;

# 5) SELECT
#     p.product_name,
#     SUM(od.quantity) AS total_sold
# FROM products p
# JOIN order_details od ON p.product_id = od.product_id
# GROUP BY p.product_name
# ORDER BY total_sold ASC
# LIMIT 10;

# 6) SELECT
#     SUM(od.unit_price * od.quantity * (1 - od.discount)) AS total_sum
# FROM orders o
# JOIN order_details od ON o.order_id = od.order_id
# WHERE EXTRACT(YEAR FROM o.order_date) = 1996;

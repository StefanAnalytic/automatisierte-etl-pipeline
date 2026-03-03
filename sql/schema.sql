-- DDL für Redshift/Postgres (Gold Layer)

CREATE TABLE IF NOT EXISTS dim_customers (
    customer_id VARCHAR(50) PRIMARY KEY,
    segment VARCHAR(50)
);

CREATE TABLE IF NOT EXISTS dim_products (
    product_id VARCHAR(50) PRIMARY KEY,
    price DECIMAL(10,2)
);

CREATE TABLE IF NOT EXISTS fct_sales (
    order_id VARCHAR(50) PRIMARY KEY,
    customer_id VARCHAR(50),
    product_id VARCHAR(50),
    order_date DATE,
    quantity INT,
    total_amount DECIMAL(10,2),
    processed_at TIMESTAMP
);
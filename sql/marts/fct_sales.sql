-- Upsert-Logik für die Fact-Table (z.B. aus einer Staging-Tabelle)
-- Hier simuliert als einfaches INSERT für das Repo
INSERT INTO fct_sales (order_id, customer_id, product_id, order_date, quantity, total_amount, processed_at)
SELECT 
    order_id, 
    customer_id, 
    product_id, 
    order_date, 
    quantity, 
    total_amount, 
    processed_at
FROM stg_sales_silver
ON CONFLICT (order_id) DO UPDATE SET 
    quantity = EXCLUDED.quantity,
    total_amount = EXCLUDED.total_amount;
-- Bronze: raw files loaded incrementally with Auto Loader.
-- Expectations only warn, so no rows are dropped here; cleaning happens in silver.

CREATE OR REFRESH STREAMING TABLE orders (
  CONSTRAINT order_id_not_null EXPECT (order_id IS NOT NULL),
  CONSTRAINT order_date_not_null EXPECT (order_date IS NOT NULL),
  CONSTRAINT order_customer_id_not_null EXPECT (order_customer_id IS NOT NULL)
)
AS SELECT
  *,
  _metadata.file_path AS _source_file,
  current_timestamp() AS _loaded_at
FROM STREAM read_files(
  '/Volumes/retail_dev/landing/raw/orders/',
  format => 'csv',
  header => true,
  schemaHints => 'order_id INT, order_date TIMESTAMP, order_customer_id INT, order_status STRING'
);

CREATE OR REFRESH STREAMING TABLE order_items (
  CONSTRAINT order_item_id_not_null EXPECT (order_item_id IS NOT NULL),
  CONSTRAINT order_item_order_id_not_null EXPECT (order_item_order_id IS NOT NULL),
  CONSTRAINT order_item_product_id_not_null EXPECT (order_item_product_id IS NOT NULL)
)
AS SELECT
  *,
  _metadata.file_path AS _source_file,
  current_timestamp() AS _loaded_at
FROM STREAM read_files(
  '/Volumes/retail_dev/landing/raw/order_items/',
  format => 'csv',
  header => true,
  schemaHints => 'order_item_id INT, order_item_order_id INT, order_item_product_id INT, order_item_quantity INT, order_item_subtotal DECIMAL(10,2), order_item_product_price DECIMAL(10,2)'
);

CREATE OR REFRESH STREAMING TABLE customers (
  CONSTRAINT customer_id_not_null EXPECT (customer_id IS NOT NULL)
)
AS SELECT
  *,
  _metadata.file_path AS _source_file,
  current_timestamp() AS _loaded_at
FROM STREAM read_files(
  '/Volumes/retail_dev/landing/raw/customers/',
  format => 'csv',
  header => true,
  schemaHints => 'customer_id INT, customer_zipcode STRING'
);

CREATE OR REFRESH STREAMING TABLE products (
  CONSTRAINT product_id_not_null EXPECT (product_id IS NOT NULL)
)
AS SELECT
  *,
  _metadata.file_path AS _source_file,
  current_timestamp() AS _loaded_at
FROM STREAM read_files(
  '/Volumes/retail_dev/landing/raw/products/',
  format => 'csv',
  header => true,
  schemaHints => 'product_id INT, product_category_id INT, product_price DECIMAL(10,2)'
);

CREATE OR REFRESH STREAMING TABLE categories (
  CONSTRAINT category_id_not_null EXPECT (category_id IS NOT NULL)
)
AS SELECT
  *,
  _metadata.file_path AS _source_file,
  current_timestamp() AS _loaded_at
FROM STREAM read_files(
  '/Volumes/retail_dev/landing/raw/categories/',
  format => 'csv',
  header => true,
  schemaHints => 'category_id INT, category_department_id INT'
);

CREATE OR REFRESH STREAMING TABLE departments (
  CONSTRAINT department_id_not_null EXPECT (department_id IS NOT NULL)
)
AS SELECT
  *,
  _metadata.file_path AS _source_file,
  current_timestamp() AS _loaded_at
FROM STREAM read_files(
  '/Volumes/retail_dev/landing/raw/departments/',
  format => 'csv',
  header => true,
  schemaHints => 'department_id INT'
);

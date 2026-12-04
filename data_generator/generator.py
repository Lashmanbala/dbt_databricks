from glob import glob
import pandas as pd
import os

COLUMNS = {
    "departments": ["department_id", "department_name"],
    "categories": ["category_id", "category_department_id", "category_name"],
    "products": ["product_id", "product_category_id", "product_name",
                 "product_description", "product_price", "product_image"],
    "customers": ["customer_id", "customer_fname", "customer_lname", "customer_email",
                  "customer_password", "customer_street", "customer_city",
                  "customer_state", "customer_zipcode"],
    "orders": ["order_id", "order_date", "order_customer_id", "order_status"],
    "order_items": ["order_item_id", "order_item_order_id", "order_item_product_id",
                    "order_item_quantity", "order_item_subtotal", "order_item_product_price"],
}


source = "data/retail_db"
table = "departments"
dest = 'landing'
path = f"{table}/{table}.csv"
         
def read(source, table):
    files = glob(f"{source}/{table}/part-*")

    if not files:
        raise SystemExit(f"No data files found in {source}/{table}")

    return pd.read_csv(files[0], header=None, names=COLUMNS[table], dtype=str, keep_default_na=False)

def write(df, dest, path):
    data = df.to_csv(index=False, lineterminator="\n").encode("utf-8")

    target = f"{dest}/{path}"
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "wb") as f:
        f.write(data)
    
df = read(source, table)
write(df, dest, path)
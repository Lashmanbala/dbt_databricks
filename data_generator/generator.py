import glob
import pandas as pd
import os
import argparse
from datetime import date
from dotenv import load_dotenv
from databricks.sdk import WorkspaceClient
import io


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

DIMENSIONS = ["departments", "categories", "products", "customers"]

source = os.environ.get("SOURCE")
dest = os.environ.get("DEST")

databricks_client = WorkspaceClient() if dest.startswith("/Volumes/") else None

def read(source, table):
    files = glob.glob(f"{source}/{table}/part-*")

    if not files:
        raise SystemExit(f"No data files found in {source}/{table}")

    return pd.read_csv(files[0], header=None, names=COLUMNS[table], dtype=str, keep_default_na=False)

def write(df, dest, path, databricks_client):
    data = df.to_csv(index=False, lineterminator="\n").encode("utf-8")

    if dest.startswith("/Volumes/"):
        databricks_client.files.create_directory(dest)
        full = f"{dest.rstrip('/')}/{path}"
        databricks_client.files.upload(full, io.BytesIO(data), overwrite=True)

    else:
        target = f"{dest}/{path}"
        os.makedirs(os.path.dirname(target), exist_ok=True)

        with open(target, "wb") as f:
            f.write(data)
 

def main():
    p = argparse.ArgumentParser(description='args', formatter_class=argparse.RawTextHelpFormatter)
    p.add_argument("what", help="'dims', or the day to generate (YYYY-MM-DD)")
    args = p.parse_args()

    if args.what == "dims":
        for table in DIMENSIONS:
            df = read(source, table)
            write(df, dest, f"{table}/{table}.csv")
            print(f"{table}: landed")
        return

    orders = read(source, "orders")
    order_day = pd.to_datetime(orders["order_date"]).dt.date # "2013-07-25 00:00:00.0" -> date

    first, last = order_day.min(), order_day.max()


    day = date.fromisoformat(args.what)

    if not first <= day <= last:
        raise SystemExit(f"No orders for {day}: the data covers {first} to {last}.")
    
    day_orders = orders[order_day == day]

    items = read(source, "order_items")
    day_items = items[items["order_item_order_id"].isin(day_orders["order_id"])]

    write(day_orders, dest, f"orders/orders_{day}.csv")
    write(day_items, dest, f"order_items/order_items_{day}.csv")

    print(f"{day}: {len(day_orders)} orders, {len(day_items)} items")
    
if __name__ == "__main__":
    load_dotenv()
    main()
    
    # print(w.current_user.me().user_name)    # should print your email

    # path = "/Volumes/retail_dev/landing/raw/"
    # w.files.create_directory(path)
    # w.files.upload(f'{path}hello.csv', io.BytesIO(b"a,b\n1,2\n"), overwrite=True)
    # print(f'{path}/{hello.csv}')
import psycopg2

from config import DB_CONFIG


def load_data(df):
    print("Loading data into the STAGING table...")
    conn=psycopg2.connect(**DB_CONFIG)
    cursor=conn.cursor()

    cursor.execute("TRUNCATE TABLE staging;")

    for _,row in df.iterrows():
        cursor.execute(''' insert into staging values(%s,%s,%s,%s,%s,%s)''',(row['order_id'],
                        row['customer_name'],
                        row['product'],
                        row['quantity'],
                        row['price'],
                        row['order_date']))
    conn.commit()
    cursor.close()
    conn.close()

def load_dw():
    print("Loading data into Data Warehouse ...")
    conn=psycopg2.connect(**DB_CONFIG)
    cursor=conn.cursor()
    cursor.execute("TRUNCATE TABLE dw_sales;")

    cursor.execute('''insert into dw_sales select order_id,customer_name,product,quantity,price,order_date,quantity*price astotal_amount from staging''')

    conn.commit()
    cursor.close()
    conn.close()
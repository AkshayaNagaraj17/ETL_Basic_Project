from extract import extract_data
from transform import transform
from load import load_data,load_dw

def pipeline():
    file_path="data/sales_data.xlsx"
    df=extract_data(file_path)
    df=transform(df)
    load_data(df)
    load_dw()
    print("ETL process completed successfully.")

if __name__=="__main__":
    pipeline()
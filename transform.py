def transform (df):
    print("Transforming data...")
    df['Total_amount']=df['quantity']*df['price']
    return df
import pandas as pd

def extract_sales_data(path):
    df = pd.read_csv(path)
    df["data"] = pd.to_datetime(df["data"])
    return df
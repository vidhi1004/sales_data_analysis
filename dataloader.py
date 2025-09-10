import pandas as pd
from config import DATA_PATH, ENCODING

def load_data():
    df = pd.read_csv(DATA_PATH, encoding=ENCODING)
    df['Order Date'] = pd.to_datetime(df['Order Date'], errors='coerce')
    df['Month-Year'] = df['Order Date'].dt.to_period('M')
    df['Profit Margin'] = (df['Profit'] / df['Sales']).round(2)
    return df
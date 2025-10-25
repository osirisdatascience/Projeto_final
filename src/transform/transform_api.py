import pandas as pd

def clean_api_data(df):

    df['data'] = pd.to_datetime(df['data']).dt.strftime('%d-%m-%Y')  
    df['BRL'] = df['BRL'].round(2)
    df['EUR'] = df['EUR'].round(2)

    return df
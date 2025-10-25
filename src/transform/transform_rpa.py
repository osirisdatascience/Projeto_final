import pandas as pd
from unidecode import unidecode

def clean_rpa_data(df1, df2):
    
    raw_dfs = [df1, df2]
    processed_dfs = []
    for df in raw_dfs:

        df = df.dropna(how="all")

        df["categoria_noticia"] = df["categoria_noticia"].astype(str).str.strip()
        df["categoria_noticia"] = df["categoria_noticia"].apply(unidecode)

        df["descricao_noticia"] = df["descricao_noticia"].astype(str).str.strip()
        df["descricao_noticia"] = df["descricao_noticia"].apply(unidecode)

        df = df.drop_duplicates()
        
        processed_dfs.append(df)

    return processed_dfs
    

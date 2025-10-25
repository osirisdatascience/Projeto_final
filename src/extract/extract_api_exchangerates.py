import json
import requests
import pandas as pd
from datetime import date
from dateutil.relativedelta import relativedelta


def construir_dataframe(api_response_str: str) -> pd.DataFrame:

    data = json.loads(api_response_str)

    rates = data.get("rates", {})

    df = pd.DataFrame(rates).T.reset_index()

    df.columns = ["data", "BRL", "EUR"]

    df = df.sort_values("data").reset_index(drop=True)

    return df


def intervalo_tres_meses():

  hoje = date.today()
  inicio = hoje - relativedelta(months=3)
  return inicio.strftime("%Y-%m-%d"), hoje.strftime("%Y-%m-%d")


def collect_api_data():

  start_date, end_date = intervalo_tres_meses()

  symbols = "BRL,EUR"

  url = f"https://api.apilayer.com/exchangerates_data/timeseries?start_date={start_date}&end_date={end_date}&base=USD&symbols={symbols}"

  headers= {
    "apikey": "FGB3twqm7XZNdq2x9JVCRHcmR6oXgOdr"
  }

  response = requests.request("GET", url, headers=headers)

  # status_code = response.status_code
  result = response.text

  df = construir_dataframe(result)

  df.to_parquet('../Projeto_final/data/raw/raw_api_data.parquet', engine = "fastparquet")

  return df
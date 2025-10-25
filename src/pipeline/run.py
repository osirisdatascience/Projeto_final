from src.extract.extract_api_exchangerates import collect_api_data
from src.extract.extract_rpa_infomoney import collect_rpa_data
from src.transform.transform_api import clean_api_data
from src.transform.transform_rpa import clean_rpa_data
from src.load.load_api import load_api_data
from src.load.load_rpa import load_rpa_data
from src.utils.log import get_logger
import time

import pandas as pd

log = get_logger()

def main():

    log.info("PIPELINE INICADO !")
    time.sleep(2)

    # Coleta
    log.info(" --- INICIANDO COLETA ---")
    time.sleep(2)

    log.info("Coletando dados da API de moedas…")
    time.sleep(2)
    df_api_raw = collect_api_data()
    log.info("Dados da api coletados!")
    time.sleep(2)

    log.info("Coletando dados do RPA de notícias…")
    time.sleep(1)
    df_rpa_lastnews_raw, df_rpa_economy_raw = collect_rpa_data()
    log.info("Dados do RPA coletados!")
    time.sleep(1)

    # Transform
    log.info(" --- INICIANDO TRANSFORMAÇÃO ---")
    time.sleep(2)

    log.info("Higienizando dados da API…")
    time.sleep(2)
    df_api = clean_api_data(df_api_raw)
    log.info("Dados da API higienizados!")
    time.sleep(2)

    log.info("Higienizando dados de notícias RPA…")
    time.sleep(1)
    df_rpa_lastnews_cleaned, df_rpa_economy_cleaned = clean_rpa_data(df_rpa_lastnews_raw, df_rpa_economy_raw)
    log.info("Dados do RPA higienizados")
    time.sleep(1)

    # Load
    log.info(" --- INICIANDO CARREGAMENTO ---")
    time.sleep(2)
    
    log.info("Carregando dados da API...")
    time.sleep(2)
    load_api_data(df_api)
    log.info("Dados da api carregados!")
    time.sleep(2)

    log.info("Carregando dados do RPA...")
    time.sleep(1)
    load_rpa_data(df_rpa_lastnews_cleaned, df_rpa_economy_cleaned)
    log.info("Dados do rpa carregados!")
    time.sleep(2)


    log.info("Pipeline finalizado com sucesso.")


if __name__ == "__main__":
    main()

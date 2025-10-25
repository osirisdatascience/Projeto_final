import logging
logging.getLogger('WDM').setLevel(logging.CRITICAL)
logging.getLogger('urllib3').setLevel(logging.CRITICAL)
logging.getLogger('selenium').setLevel(logging.CRITICAL)
import pandas as pd
from time import sleep
from pathlib import Path
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support import expected_conditions as EC

def collect_rpa_data():

    options = Options()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-blink-features=AutomationControlled") 

    service = Service(ChromeDriverManager().install())

    driver = webdriver.Chrome(service=service, options=options)

    sleep(6)

    pages = ["ultimas-noticias", "economia"]
    dfs = []
    for page in pages:
        driver.get(f'https://www.infomoney.com.br/{page}/')
        sleep(2)
        html = driver.page_source

        soup = BeautifulSoup(html, "html.parser")

        divs = soup.find_all("div", class_="basis-1/4 px-6 md:px-0")

        driver.execute_script("window.scrollTo(0, document.body.scrollHeight * 0.6);")
        sleep(2)
        # enquanto tiver menos de 100 divs, clica no botão e recarrega o HTML
        while True:
            qtd = len(divs)
            if qtd >= 40:
                break

            try:
                # tentar clicar no botão "carregar mais"
                WebDriverWait(driver, 10).until(
                                    EC.presence_of_element_located((By.XPATH, "//button"
                        "[contains(@class,'flex') and contains(@class,'rounded-full') "
                        "and contains(@class,'px-6') and contains(@class,'font-bold') "
                        "and contains(@class,'text-center')]"))
                                )
                botao = WebDriverWait(driver, 10).until(
                    EC.element_to_be_clickable((By.XPATH, "//button"
                        "[contains(@class,'flex') and contains(@class,'rounded-full') "
                        "and contains(@class,'px-6') and contains(@class,'font-bold') "
                        "and contains(@class,'text-center')]"))
                                )

                driver.execute_script("arguments[0].scrollIntoView({block:'center'});", botao)
                # driver.execute_script("window.scrollTo(0, document.body.scrollHeight * 0.7);")
                sleep(1)
                botao.click()
                sleep(2)  
                driver.execute_script("arguments[0].scrollIntoView({block:'center'});", botao)
                sleep(2)  
            except Exception:
                # se não conseguir clicar (acabou a paginação ou mudou layout)
                print("Erro no click do botao carregar mais")
                sleep(600)

            # atualiza HTML e reconta
            html = driver.page_source
            soup = BeautifulSoup(html, "html.parser")
            divs = soup.find_all("div", class_="basis-1/4 px-6 md:px-0")

        itens = []  
        for d in divs:

            # 1) primeira tag <a> com o href
            a = d.find("a")
            href = a.get("href", "").strip() if a else ""

            # 2) div class='line-clamp-1' -> categoria
            categoria_div = d.find("div", class_="line-clamp-1")
            categoria = categoria_div.get_text(strip=True) if categoria_div else ""

            # 3) div class='md:line-clamp-3' -> descricao
            desc_div = d.find("div", class_="md:line-clamp-3")
            descricao = desc_div.get_text(strip=True) if desc_div else ""

            # 4) div class='mt-3 text-wl-neutral-500' -> datetime
            datetime_div = d.find("div", class_="mt-3 text-wl-neutral-500")
            datetime = datetime_div.get_text(strip=True) if datetime_div else ""

            itens.append([href, categoria, descricao, datetime])

        colunas = ["url_noticia", "categoria_noticia", "descricao_noticia", "datetime_post"]
        df = pd.DataFrame(itens, columns=colunas)
        dfs.append(df)
        page = page.replace('-','_')
        project_root = Path(__file__).resolve().parents[2]
        raw_file_path = project_root / "data" / "raw" / f'raw_rpa_data_{page}.parquet'
        df.to_parquet(raw_file_path, engine = "fastparquet")
        sleep(2)

    return dfs
# Projeto de ETL com Web Mining/Crawler Scrapping + API

Sistema de extração, transformação e carga (ETL) para análise de dados financeiros, desenvolvido em Python com Pandas e persistência em Parquet e DuckDB. Inclui web scraping do site InfoMoney da aba "Últimas notícias" e também da aba "Economia", além da integração com API Exchange Rates para cotação do dolar em real e euro.

## 🚀 Funcionalidades

### Web Scraping (InfoMoney)
- **Extração Automática**: Web scraping inteligente do InfoMoney com Selenium
- **Carregamento Dinâmico**: Scroll e click em botão para carregar mais notícias
- **Persistência Bruta**: Arquivo Parquet `raw_rpa_data_economia` e `raw_rpa_data_ultimas_noticias`
- **Persistência Processada**: Tabelas `last_news_rpa_data` e `economylast_news_rpa_data`

### Consumo da API (Exchange Rates)
- **Extração de Dados Financeiros**: Integração com API Exchange Rates para cotação do dolar.
- **Análise Técnica**: Granularidade diária, com parâmetro de 3 meses anteriores.
- **Tratamento de Dados**: Alteração da formatação das datas e casas decimais.
- **Persistência Bruta**: Arquivo Parquet `raw_api_data`
- **Persistência Processada**: Tabela `currency_api_data`

## 🛠 Tecnologias

- **Python 3.9+**
- **DuckDB**: Banco de dados analítico
- **Pandas**: Manipulação de dados

### APIs
- **Exchange Rates**: API para dados de cotação de qualquer moeda (Escolhida foi o dólar)
- **Requests**: Cliente HTTP

### Utilitários
- **Fastparquet**: Engine de construção e algoritmo de compressão
- **Python-dotenv**: Gerenciamento de variáveis de ambiente


### 1. Clone o repositório

```bash
git clone <url-do-repositorio>
cd Projeto_final
```

### 2. Crie um ambiente virtual

```bash
python -m venv env
source env/bin/activate  # linux e MacOS
env\Scripts\activate  # Windows
```

### 3. Instalação das dependências

```bash
pip install -r requirements.txt
```

## 🎯 Como Executar

### Execução Básica

```bash/powershell
python -m src.pipeline.run
```
## 📁 Estrutura do Projeto

projeto_web_mining_analitico/
├── README.md                          # Descrição geral do projeto
├── requirements.txt                  # Bibliotecas necessárias
├── .gitignore                        # Ignorar env, __pycache__, logs, etc.
│
├── data/                             # Dados brutos e processados
│   ├── raw/                          # Arquivos brutos (sem tratamento)
│   │   ├── raw_api_data.parquet
│   │   ├── raw_rpa_data_economia.parquet
│   │   └── raw_rpa_data_ultimas_noticias.parquet
│   └── processed/                    # Bancos e arquivos transformados
│       ├── duckdb_api_database.duckdb
│       └── duckdb_rpa_database.duckdb
│
├── logs/                             # Logs do projeto
│   └── log.txt (ou app.log)
│
├── env/                              # Ambiente virtual (ignore no Git)
│
├── src/                              # Código-fonte principal
│   ├── extract/                      # Módulo de extração
│   │   ├── __init__.py
│   │   ├── extract_api_exchangerates.py
│   │   └── extract_rpa_infomoney.py
│   │
│   ├── transform/                    # Módulo de transformação
│   │   ├── __init__.py
│   │   ├── transform_api.py
│   │   └── transform_rpa.py
│   │
│   ├── load/                         # Módulo de carregamento
│   │   ├── __init__.py
│   │   ├── load_api.py
│   │   └── load_rpa.py
│   │
│   ├── pipeline/                     # Execução completa da pipeline
│   │   ├── __init__.py
│   │   └── run.py                    # Script principal que chama extract, transform e load
│   │
│   ├── utils/                        # Funções utilitárias
│   │   ├── __init__.py
│   │   └── log.py                    # Configuração de logging
│
└── notebooks/                        # Contexto do projeto
    └── Projeto da disciplina - Web Mining.ipynb

## 🗄️ Estrutura do Banco de Dados

### Tabela `currency_api_data` (API)

| Campo | Tipo | Descrição |
|-------|------|-----------|
| `data` | DATE | Data da cotação |
| `BRL` | DECIMAL | Valor do Dólar em reais |
| `EUR` | DECIMAL | Valor do Dólar em Euro |

### Tabela `last_news_rpa_data` (RPA)

| Campo | Tipo | Descrição |
|-------|------|-----------|
| `url_noticia` | VARCHAR | Url da notícia |
| `categoria_noticia` | VARCHAR | Categoria da Notícia |
| `descricao_noticia` | VARCHAR | Descrição da Notícia |
| `datetime_post` | DATETIME | Data da notícia |

### Tabela `economy_rpa_data` (RPA)

| Campo | Tipo | Descrição |
|-------|------|-----------|
| `url_noticia` | VARCHAR | Url da notícia |
| `categoria_noticia` | VARCHAR | Categoria da Notícia |
| `descricao_noticia` | VARCHAR | Descrição da Notícia |
| `datetime_post` | DATETIME | Data da notícia |
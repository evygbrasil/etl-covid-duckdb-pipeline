\# 🦠 COVID-19 Data Pipeline com DuckDB



Projeto de Engenharia de Dados construído com Python + DuckDB para ingestão, transformação e exportação de dados públicos da COVID-19 (OWID).



\## 📌 Objetivo



Construir um pipeline de dados modular para:



\- Extrair dados públicos da COVID-19

\- Criar camada RAW

\- Criar camada STAGING

\- Criar Data Marts analíticos

\- Exportar dados prontos para BI



---



\## 🏗 Arquitetura



extract → load → transform → export



Camadas:



\- RAW → ingestão bruta

\- STAGING → padronização e tipagem

\- MART → dados analíticos prontos



---



\## 🛠 Tecnologias



\- Python

\- DuckDB

\- SQL

\- Requests

\- Pandas

\- Parquet



---



\## 🚀 Como executar



```bash

python -m src.extract

python -m src.load

python -m src.transform

python -m src.export




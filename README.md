# Financial Performance & DRE Analytics
Pipeline de dados desenvolvido em Python para processamento de dados financeiros e geração automatizada da Demonstração de Resultado do Exercício (DRE).
Este projeto simula um cenário real de engenharia de dados aplicada a análise financeira, onde dados de vendas são processados por um pipeline ETL (Extract, Transform, Load) para gerar métricas financeiras e indicadores estratégicos de desempenho empresarial.
O objetivo é demonstrar a construção de um pipeline de dados estruturado, capaz de transformar dados brutos em informação analítica para suporte à tomada de decisão.

# Objetivo do Projeto
Este projeto foi desenvolvido com os seguintes objetivos:

>Demonstrar um pipeline de dados em Python
>Simular processamento de dados financeiros
>Automatizar o cálculo da DRE
>Aplicar boas práticas de organização de código
>Demonstrar arquitetura modular de ETL

O projeto também pode ser utilizado como portfólio para áreas de:

>Engenharia de Dados
>Business Intelligence
>Analytics Engineering
>Data Analytics


# Arquitetura do Pipeline
O projeto segue a arquitetura tradicional de pipelines de dados.

Data Source (CSV)
        │
        ▼
Extract Layer
        │
        ▼
Transformation Layer
        │
        ▼
Business Logic Layer
        │
        ▼
Analytical Output

O projeto segue a arquitetura tradicional de pipelines de dados.

Data Source (CSV)
        │
        ▼
Extract Layer
        │
        ▼
Transformation Layer
        │
        ▼
Business Logic Layer
        │
        ▼
Analytical Output


# Estrutura do Projeto
financial-performance-dre-analytics
│
├── main.py
│
├── data
│   └── raw
│       └── vendas.csv
│
├── src
│   ├── etl
│   │   ├── extract.py
│   │   └── transform.py
│   │
│   └── dre
│       └── dre_engine.py
│
├── requirements.txt
│
└── README.md

Descrição dos diretórios:

Diretório	Descrição
data/raw	Dados brutos utilizados no pipeline
src/etl	Camada responsável pela ingestão e transformação
src/dre	Lógica financeira e cálculo da DRE
main.py	Script principal de execução do pipeline
requirements.txt	Dependências do projeto


# Tecnologias Utilizadas

Este projeto utiliza tecnologias amplamente adotadas em projetos de Data Engineering e Analytics.

Principais ferramentas:

>Python 3.10+
>Pandas – Manipulação de dados
>NumPy – Operações numéricas
>Matplotlib – Visualização de dados
>Seaborn – Visualização estatística
>Scikit-Learn – Machine Learning
>Streamlit – Dashboards interativos

# Instalação das dependências:
pip install -r requirements.txt

# Pipeline ETL

O pipeline é dividido em três camadas principais.

1️⃣ Extract Layer

Responsável pela ingestão de dados.

Arquivo:
src/etl/extract.py

Função principal:
extract_sales_data()

Responsabilidades:
>leitura do dataset CSV
>carregamento dos dados em DataFrame
>validação básica dos dados

# Exemplo de uso:
df = extract_sales_data("data/raw/vendas.csv")


2️⃣ Transform Layer

Responsável pela preparação e enriquecimento dos dados.

Arquivo:
src/etl/transform.py

Função principal:
transform_sales_data()

Processamentos realizados:

>limpeza de dados
>padronização de colunas
>criação de métricas financeiras
>cálculo de custos
>cálculo de margens

# Exemplo:
df = transform_sales_data(df)

3️⃣ Business Logic Layer

Responsável pelo cálculo da Demonstração do Resultado do Exercício (DRE).

Arquivo:
src/dre/dre_engine.py

Função principal:
generate_dre()

# Indicadores financeiros calculados:

Métrica ->	Descrição
Receita Bruta ->	Soma total das vendas
Custo dos Produtos	-> Custos diretos
Lucro Bruto ->	Receita - custos
Despesas Marketing ->	Gastos com marketing
Despesas Operacionais ->	Custos administrativos
Lucro Operacional ->Resultado final

# Execução do Projeto
1️⃣ Clonar o repositório
git clone https://github.com/seu-usuario/financial-performance-dre-analytics.git

2️⃣ Acessar o diretório
cd financial-performance-dre-analytics

3️⃣ Instalar dependências
pip install -r requirements.txt

4️⃣ Executar o pipeline
python main.py

#Exemplo de Saída
DRE da empresa

Receita Bruta: 82000
Custo dos Produtos: 31200
Lucro Bruto: 50800
Despesas Marketing: 7300
Despesas Operacionais: 10300
Lucro Operacional: 33200

# Estrutura do Dataset

# Arquivo de entrada:
data/raw/vendas.csv

# Estrutura esperada:
data	cliente	produto	valor_venda	custo
2025-01-01	Empresa A	Produto A	12000	5000
2025-01-02	Empresa B	Produto B	15000	6000

# Aplicações do Projeto
Este pipeline pode ser aplicado em diversos cenários empresariais:

>análise de faturamento
>controle financeiro
>monitoramento de performance
>geração automática de relatórios
>suporte à tomada de decisão

# Evolução do Projeto

Este projeto pode evoluir para uma arquitetura completa de Data Platform.

Possíveis melhorias:

>integração com PostgreSQL
>pipeline orquestrado com Apache Airflow
>API de dados com FastAPI
>dashboards interativos com Streamlit
>containerização com Docker
>ingestão de dados via API
>armazenamento em Data Warehouse

# Arquitetura futura:

Data Sources
      │
      ▼
ETL Pipeline
      │
      ▼
Data Warehouse
      │
      ▼
API Layer
      │
      ▼
Dashboard / Analytics

# Boas Práticas Implementadas

>arquitetura modular
>separação por camadas
>pipeline ETL estruturado
>organização de projeto
>uso de bibliotecas padrão da indústria

# Autor
Projeto desenvolvido por:
Paulo Beni da Silva Filho

# LinkedIn
https://www.linkedin.com/in/paulo-beni-da-silva-filho-6b3859bb/

# Licença
Este projeto é open-source e pode ser utilizado para fins educacionais e profissionais.


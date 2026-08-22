## Dashboard Online

O dashboard está publicado no Streamlit Community Cloud:

https://zanluca-vendas.streamlit.app/

# StreamlitVendas

Dashboard interativo de análise de vendas desenvolvido com Python, Pandas, Plotly e Streamlit.

O projeto utiliza uma base de vendas em formato JSON e realiza o tratamento, agregação e visualização dos dados por meio de um dashboard interativo.

## Funcionalidades

- Visualização do dataset de vendas
- Filtro de dados por ano
- Indicadores de:
  - Faturamento total
  - Quantidade total de vendas
- Receita por estado
- Evolução mensal da receita
- Receita por categoria de produto
- Ranking de vendedores por faturamento
- Ranking de vendedores por quantidade de vendas
- Mapa geográfico de receita por estado

## Tecnologias utilizadas

- Python
- Pandas
- Streamlit
- Plotly
- JSON

## Estrutura do projeto

```text
StreamlitVendas/
│
├── app.py
├── dataset.py
├── graphs.py
├── utils.py
├── requirements.txt
├── data/
│   └── vendas.json
└── README.md
```
## app.py
Responsável pela interface do dashboard, filtros e organização das abas utilizando Streamlit.

## dataset.py
Responsável pelo carregamento e tratamento dos dados e pela criação das agregações utilizadas nas análises.

## graphs.py
Contém as funções responsáveis pela construção dos gráficos utilizando Plotly.

## utils.py
Contém funções e estruturas auxiliares utilizadas pelo projeto, como formatação de números e nomes dos meses.

# Como executar

## Clone o repositório:
git clone https://github.com/znlipe/streamlit_Vendas

## Acesse a pasta do projeto:
cd StreamlitVendas

## Crie um ambiente virtual:
python -m venv .venv

## Ative o ambiente virtual e instale as dependências:
pip install -r requirements.txt

## Execute o Streamlit:
streamlit run app.py

# Sobre os dados:

A base utilizada contém informações de vendas como:
- Produto
- Categoria
- Preço
- Frete
- Data da compra
- Vendedor
- Estado
- Avaliação
- Forma de pagamento
- Quantidade de parcelas
- Latitude
- Longitude

Os dados são carregados a partir de um arquivo JSON e transformados em um DataFrame Pandas para análise.

# Objetivo do projeto

Este projeto foi desenvolvido como parte dos meus estudos em Análise de Dados com Python, com o objetivo de praticar:
- Manipulação e transformação de dados com Pandas
- groupby e Named Aggregation
- Análises temporais
- Desenvolvimento de dashboards interativos com Streamlit
- Visualização de dados com Plotly
- Organização e modularização de projetos Python 


# Status:
🚧 Projeto em desenvolvimento.

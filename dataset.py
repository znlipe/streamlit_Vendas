import json
import pandas as pd
from utils import meses
from pathlib import Path

pasta_atual = Path(__file__).parent
caminho_json = pasta_atual / "data" / "vendas.json"

with open(caminho_json, "r", encoding="utf-8") as file:
    data = json.load(file)

df = pd.DataFrame.from_dict(data)
df['Data da Compra'] = pd.to_datetime(df['Data da Compra'], format='%d/%m/%Y')


# 1- Receitas por estado
def receita_estado(dataframe):
    return (
        dataframe.groupby('Local da compra', as_index=False)
        .agg(
            receita=('Preço', 'sum'),
            latitude=('lat', 'first'),
            longitude=('lon', 'first')
        )
        .sort_values(
            'receita',
            ascending=False
        )
    )


# 2- Receita mensal
def receita_mensal(dataframe):
    df_mensal = (
        dataframe.groupby(
            pd.Grouper(key='Data da Compra', freq='MS')
        )
        .agg(
            receita=('Preço', 'sum')
        )
        .reset_index()
    )

    df_mensal['Ano'] = df_mensal['Data da Compra'].dt.year
    df_mensal['Numero Mes'] = df_mensal['Data da Compra'].dt.month
    df_mensal['Mes'] = df_mensal['Numero Mes'].map(meses)

    return df_mensal


# 3- Receita por categoria de produtos
def receita_categoria(dataframe):
    return (
        dataframe.groupby('Categoria do Produto', as_index=False)
        .agg(
            receita=('Preço', 'sum')
        )
        .sort_values(
            'receita',
            ascending=False,
            ignore_index=True
        )
    )


# 4- Dataframe dos vendedores
def vendedores(dataframe):
    return (
        dataframe.groupby('Vendedor', as_index=False)
        .agg(
            faturamento=('Preço', 'sum')
            , vendas=('Produto', 'size')
        )
    )
import streamlit as st

from dataset import df
from graphs import (
    grafico_map_estado,
    grafico_rec_mensal,
    grafico_rec_estado,
    grafico_rec_categoria,
    grafico_fat_vendedores,
    grafico_ven_vendedores
)
from utils import format_number

st.set_page_config(page_title="Dashboard Vendas", page_icon=":credit_card:", layout="wide")
st.title("Dashboard de Vendas :shopping_cart:", text_alignment="center")

st.sidebar.title("Filtros")

df_filtrado = df.copy()

filtro_ano = st.sidebar.multiselect(
    "Filtro de Ano",
    sorted(df_filtrado['Data da Compra'].dt.year.unique())
)

if filtro_ano:
    df_filtrado = df_filtrado[
        df_filtrado['Data da Compra'].dt.year.isin(filtro_ano)
    ]

tab1, tab2, tab3 = st.tabs(['Dataset', 'Receita', 'Vendedores'])

# Aba 1, dataset
with tab1:
    st.dataframe(df_filtrado)

# Aba 2, Receita
with tab2:
    col1, col2 = st.columns(2)

    # Parte 1
    with col1:
        col1.metric(
            label="Valor total de vendas",
            value=format_number(df_filtrado['Preço'].sum(), 'R$ '),
            border=True
        )

        colA, colB = st.columns(2, border=True)

        # Grafico de receita por estado
        colA.plotly_chart(
            grafico_map_estado(df_filtrado)
        )

        # Grafico de barra receita por estado
        colB.plotly_chart(
            grafico_rec_estado(df_filtrado)
        )

    # Parte 2
    with col2:
        col2.metric(
            label="Quantidade total de vendas",
            value=format_number(df_filtrado.shape[0]),
            border=True
        )

        colA, colB = st.columns(2, border=True)
        # Grafico de receita mensal
        colA.plotly_chart(
            grafico_rec_mensal(df_filtrado)
        )
        # Grafico por categoria
        colB.plotly_chart(
            grafico_rec_categoria(df_filtrado)
        )

with tab3:
    col1, col2 = st.columns(2, border=True)
    # Grafico faturamento vendedores
    col1.plotly_chart(
        grafico_fat_vendedores(df_filtrado)
    )
    # Grafico de vendas por vendedores
    col2.plotly_chart(
        grafico_ven_vendedores(df_filtrado)
    )

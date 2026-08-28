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
from utils import format_number, estados

st.set_page_config(page_title="Dashboard Vendas", page_icon=":credit_card:", layout="wide")
st.title("Dashboard de Vendas :shopping_cart:", text_alignment="center")

st.sidebar.title("Filtros")

df_filtrado = df.copy()

# Filtros
def limpar_filtros():
    st.session_state.filtro_ano = []
    st.session_state.filtro_vendedor = []
    st.session_state.filtro_pagamento = []
    st.session_state.filtro_categoria = []
    st.session_state.filtro_produto = []
    st.session_state.filtro_estado = []

filtro_ano = st.sidebar.multiselect(
    "Filtro de Ano",
    sorted(df_filtrado['Data da Compra'].dt.year.unique()),
    placeholder='Selecione o ano',
    key='filtro_ano'
)

if filtro_ano:
    df_filtrado = df_filtrado[
        df_filtrado['Data da Compra'].dt.year.isin(filtro_ano)
    ]

filtro_vendedor = st.sidebar.multiselect(
    "Filtro de Vendedor",
    sorted(df_filtrado['Vendedor'].unique()),
    placeholder='Selecione o vendedor',
    key='filtro_vendedor'
)

if filtro_vendedor:
    df_filtrado = df_filtrado[
        df_filtrado['Vendedor'].isin(filtro_vendedor)
    ]

filtro_pagamento = st.sidebar.multiselect(
    "Filtro de Tipo de Pagamento",
    sorted(df_filtrado['Tipo de pagamento'].unique()),
    placeholder='Filtre o tipo de pagamento desejado',
    format_func=lambda x: x.replace('_',' ').title(),
    key='filtro_pagamento'
)

if filtro_pagamento:
    df_filtrado = df_filtrado[
        df_filtrado['Tipo de pagamento'].isin(filtro_pagamento)
    ]

filtro_categoria = st.sidebar.multiselect(
    "Filtre a Categoria Desejada",
    sorted(df_filtrado['Categoria do Produto'].unique()),
    placeholder='Selecione uma categoria',
    format_func=str.title,
    key='filtro_categoria'
)

if filtro_categoria:
    df_filtrado = df_filtrado[
        df_filtrado['Categoria do Produto'].isin(filtro_categoria)
    ]

    filtro_produto  = st.sidebar.multiselect(
    "Filtro de Categoria de Produto",
    sorted(df_filtrado['Produto'].unique()),
    placeholder='Selecione um Produto',
    key='filtro_produto'
    )

    if filtro_produto:
        df_filtrado = df_filtrado[
            df_filtrado['Produto'].isin(filtro_produto)
        ]

filtro_estado = st.sidebar.multiselect(
    "Filtro de Estado",
    sorted(df_filtrado['Local da compra'].unique()),
    placeholder='Selecione o estado',
    format_func=lambda x: estados[x],
    key='filtro_estado'
)

if filtro_estado:
    df_filtrado = df_filtrado[
        df_filtrado['Local da compra'].isin(filtro_estado)
    ]

limpar_filtro = st.sidebar.button(
    "Limpar filtros",
    on_click=limpar_filtros
)
# Abas da pagina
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

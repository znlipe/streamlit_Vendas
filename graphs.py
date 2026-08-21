import plotly.express as px
from utils import format_number, meses
from dataset import (
    receita_estado,
    receita_mensal,
    receita_categoria,
    vendedores
)


# Grafico de receita por estado
def grafico_map_estado(df):
    df_rec_estado = receita_estado(df)
    df_mapa = df_rec_estado.assign(
        receita_formatada=df_rec_estado['receita'].apply(
            lambda x: format_number(x, 'R$ ')
        )
    )
    return px.scatter_geo(
        df_mapa,
        lat='latitude',
        lon='longitude',
        scope='south america',
        size='receita',
        template='seaborn',
        hover_name='Local da compra',
        hover_data={
            'receita': False,
            'receita_formatada': True,
            'latitude': False,
            'longitude': False
        },
        labels={
            'receita_formatada': 'Receita'
        },
        title="Receita por estado"
    )


# Grafico de receita mensal
def grafico_rec_mensal(df):
    df_rec_mensal = receita_mensal(df)

    return px.line(
        df_rec_mensal
        , x='Mes'
        , y='receita'
        , range_y=(0, df_rec_mensal['receita'].max())
        , markers=True
        , labels={
            'receita': 'Receita'
            , 'Mes': 'Mês'
            , 'Ano': 'Ano'
        }
        , color='Ano'
        , line_dash='Ano'
        , category_orders={
            'Mes': list(meses.values())
        }
        , title='Receita mensal'
    )


# Grafico de receita por estado
def grafico_rec_estado(df):
    df_rec_estado = receita_estado(df)

    return px.bar(
        df_rec_estado.head(),
        x='Local da compra',
        y='receita',
        labels={'receita': 'Receita', 'Local da compra': 'Estado'},
        text_auto=True,
        title="Top 5 Receita por Estados"
    )


# Grafico de receita por categoria
def grafico_rec_categoria(df):
    df_rec_categoria = receita_categoria(df)

    return px.pie(
        df_rec_categoria.head(),
        names='Categoria do Produto',
        values='receita',
        labels={'receita': 'Receita', 'Categoria do Produto': 'Categoria'},
        # text_auto = True,
        title="Top 5 Categorias com maior Receita"
    )


# Grafico de faturamento por vendedores
def grafico_fat_vendedores(df):
    df_vendedores_fat = vendedores(df)
    df_top_faturamento = (
        df_vendedores_fat
        .sort_values(
            'faturamento'
            , ascending=False
        )
        .head(7)
        .sort_values(
            'faturamento'
            , ascending=True
        )
    )

    return px.bar(
        df_top_faturamento,
        x='faturamento',
        y='Vendedor',
        labels={'faturamento': 'Faturamento', 'vendas': 'Quantidade de vendas'},
        hover_data={'Vendedor': False, 'faturamento': False, 'vendas': True},
        text_auto=True,
        orientation='h',
        color='faturamento',
        title="Top 7 Vendedores por Faturamento"
    )


# Grafico de vendas por vendedores
def grafico_ven_vendedores(df):
    df_vendedores_ven = vendedores(df)
    df_top_vendas = (
        df_vendedores_ven
        .sort_values(
            'vendas'
            , ascending=False
        )
        .head(7)
        .sort_values(
            'vendas'
            , ascending=True
        )
    )

    return px.bar(
        df_top_vendas,
        x='vendas',
        y='Vendedor',
        labels={'faturamento': 'Faturamento', 'vendas': 'Quantidade de vendas'},
        hover_data={'Vendedor': False, 'faturamento': True, 'vendas': False},
        text_auto=True,
        orientation='h',
        title="Top 7 Vendedores por Vendas",
        color='vendas'
    )

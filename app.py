import pandas as pd
import plotly.express as px
from dash import Dash, html, dcc, Input, Output

# --- Gráfico 1: Fluxo de Caixa ---
df_caixa = pd.read_csv('gold_caixa_diario.csv', sep=';')
df_caixa_melt = df_caixa.melt(
    id_vars=['Data_Caixa'], 
    value_vars=['Total_Entradas', 'Total_Saidas', 'Saldo_Caixa_Dia'],
    var_name='Tipo de Movimentação', 
    value_name='Valor (R$)'
)
fig_caixa = px.line(
    df_caixa_melt, 
    x='Data_Caixa', 
    y='Valor (R$)', 
    color='Tipo de Movimentação',
    labels={'Data_Caixa' : 'Data'},
    title='Evolução do Fluxo de Caixa Diário',
    markers=True
)
fig_caixa.update_layout(template='plotly_white', hovermode="x unified")

# --- Gráfico 2: Inadimplência ---
df_inadimplencia = pd.read_csv('gold_inadimplencia_clientes.csv', sep=';')
df_top10_inadimplentes = df_inadimplencia.head(10).copy()
fig_inadimplencia = px.bar(
    df_top10_inadimplentes, 
    x='Valor_Total_Inadimplente',
    y='Nome_Cliente',
    orientation='h',
    title='Top 10 Clientes com Maior Inadimplência',
    labels={'Valor_Total_Inadimplente': 'Valor em Atraso (R$)', 'Nome_Cliente': 'Cliente'},
    text_auto='.2s'
)
fig_inadimplencia.update_layout(
    yaxis={'categoryorder':'total ascending'}, 
    template='plotly_white'
)

# --- Gráfico 3: Despesas por Categoria ---
df_despesas = pd.read_csv('gold_despesas_categoria.csv', sep=';')
df_categoria_total = df_despesas.groupby('Categoria')['Total_Despesas'].sum().reset_index()
df_categoria_total = df_categoria_total.sort_values('Total_Despesas', ascending=False)
fig_despesas = px.bar(
    df_categoria_total, 
    x='Categoria', 
    y='Total_Despesas',
    title='Maiores Gastos por Categoria (Visão Geral)',
    labels={'Total_Despesas': 'Despesa Total (R$)'},
    text_auto='.2s'
)
fig_despesas.update_traces(marker_color='indianred')
fig_despesas.update_layout(template='plotly_white')


app = Dash(__name__)

app.layout = html.Div(
    style={
        'backgroundColor': "#5690e6",
        'fontFamily': 'Arial, sans-serif',
        'padding': '30px',
        'margin': '0px',
        'maxHeight': '100vh'
    },
    children=[        
        html.Div(
            style={
                'maxWidth': '1200px',
                'margin': '0 auto',
            },
            children=[
                # CARD DE CABEÇALHO
                html.Div(
                    style={
                        'backgroundColor': '#ffffff', 
                        'padding': '25px', 
                        'borderRadius': '10px', 
                        'boxShadow': '0 4px 6px rgba(0,0,0,0.05)',
                        'marginBottom': '20px',
                        'textAlign': 'center'
                    },
                    children=[
                        html.H2(
                            'Dashboard Financeiro - Indústria TEKA', 
                            style={'color': '#2c3e50', 'marginTop': '0', 'marginBottom': '10px'}
                        ),
                    ]
                ),

                
                html.Div(
                    style={
                        'display': 'flex',
                        'justify-content': 'space-between',
                    },
                    children=[
                        html.Div(
                            style={
                                'backgroundColor': '#ffffff', 
                                'padding': '20px', 
                                'borderRadius': '10px', 
                                'marginBottom': '20px',
                                'boxShadow': '0 4px 6px rgba(0,0,0,0.05)',
                            },
                            children=[
                                dcc.Graph(figure=fig_inadimplencia, style={'height': '20vh', 'width': '390px'})
                            ]
                        ),
                        
                        html.Div(
                            style={
                                'backgroundColor': '#ffffff', 
                                'padding': '20px', 
                                'borderRadius': '10px', 
                                'marginBottom': '20px',
                                'boxShadow': '0 4px 6px rgba(0,0,0,0.05)',
                            },
                            children=[
                                dcc.Graph(figure=fig_despesas, style={'height': '20vh', 'width': '390px'})
                            ]
                        ),
                    ]
                ),

                html.Div(
                    style={
                        'backgroundColor': '#ffffff', 
                        'padding': '20px', 
                        'borderRadius': '10px', 
                        'marginBottom': '20px',
                        'boxShadow': '0 4px 6px rgba(0,0,0,0.05)'
                    },
                    children=[
                        dcc.Graph(figure=fig_caixa)
                    ]
                ),
            ]
        ),
    ]
)

if __name__ == '__main__':
    app.run(debug=True)
# COMPONENTES
import pandas as pd
import plotly.express as px
from dash import Dash, html, dcc, Input, Output

# TODO 1: # Carregue o arquivo dados_simulados.csv.
df = pd.read_csv('dados_simulados.csv')
# TODO 2: # Converta a coluna timestamp para datetime.
df['timestamp'] = pd.to_datetime(df['timestamp'])
# TODO 3: # Complete a lista com os sensores que poderão ser selecionados.
sensores = ['sensor_temp', 'sensor_pressao', 'sensor_vibracao']

# INSTÂNCIA DO APP
app = Dash(__name__)

# LAYOUT
app.layout = html.Div([
    html.H2('Dashboard Interativo de Sensores'),

    html.P(
        'Selecione um sensor para visualizar seus valores '
        'ao longo do tempo.'
    ),

    html.Label('Sensor:'),

    # TODO 4: Crie um dropdown para selecionar o sensor. Utilize a lista sensores para criar as opções.
    dcc.Dropdown(
        id='dropdown-sensor',
        options=sensores,
        value='sensor_temp'
    ),

    # TODO 5: Crie um gráfico com um componente que receberá o gráfico gerado pelo callback.
    dcc.Graph(id='grafico-sensor')
])

# CALLBACK
@app.callback(
    Output('grafico-sensor', 'figure'),
    Input('dropdown-sensor', 'value')
)
def atualizar_grafico(sensor):

    # TODO 6: Crie o gráfico de linha usando timestamp no eixo X e o sensor selecionado no eixo Y.
    fig = px.line(
        df,
        x='timestamp',
        y=sensor,
        title='Medidas do sensor ao longo do tempo',
        labels= {
            'timestamp': 'Tempo',
            'sensor_temp': 'Temperatura',
            'sensor_pressao': 'Pressão',
            'sensor_vibracao': 'Vibração',
        }
    )

    return fig

# EXECUÇÃO
if __name__ == '__main__':
    app.run(debug=True)

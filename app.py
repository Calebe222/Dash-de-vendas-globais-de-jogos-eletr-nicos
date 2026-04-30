import dash
from dash import html, dcc, Input, Output, State
import dash_bootstrap_components as dbc
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
from dash_bootstrap_templates import ThemeSwitchAIO

# Inicialização do App
app = dash.Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])

# Configurações de Estilo e Cores
tab_card = {'height': '100%'}

main_config = {
    "hovermode": "x unified",
    "legend": {
        "yanchor": "top", 
        "y": 0.9, 
        "xanchor": "left",
        "x": 0.1,
        "title": {"text": None},
        "font": {"color": "white"},
        "bgcolor": "rgba(0,0,0,0.5)"
    },
    "margin": {"l": 10, "r": 10, "t": 20, "b": 10}
}

template_theme1 = "zephyr"
template_theme2 = "solar"
url_theme1 = dbc.themes.ZEPHYR
url_theme2 = dbc.themes.SOLAR

# ========= Carregamento e Tratamento de Dados ========= #
try:
    df = pd.read_csv("vgsales.csv")
    df.dropna(inplace=True)
    
    # Padronização do nome da coluna Rank (alguns datasets usam Rank, outros rank)
    df.columns = [c.flatten()[0] if hasattr(c, 'flatten') else c for c in df.columns]
    cols_lower = {c: c.lower() for c in df.columns}
    if 'rank' in [c.lower() for c in df.columns]:
        col_to_drop = [c for c in df.columns if c.lower() == 'rank'][0]
        df.drop(col_to_drop, axis=1, inplace=True)

    df = df[df['Year'] != 2020]
    df['Year'] = df["Year"].astype('int')
except Exception as e:
    print(f"Erro ao carregar o arquivo: {e}")
    df = pd.DataFrame()

# Lista de gêneros para o RadioItems
global_genres = df['Genre'].unique().tolist() if not df.empty else []
global_genres.sort()
global_genres.insert(0, 'Global')

df_store = df.to_dict('records')

# =========  Layout  =========== #
app.layout = dbc.Container(children=[
    dcc.Store(id='dataset', data=df_store),

    # Row 1: Cabeçalho e Gráfico Principal
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    dbc.Row([
                        dbc.Col([  
                            html.H5("Game Sales Dashboard", style={'font-weight': 'bold'})
                        ], sm=8),
                        dbc.Col([         
                            html.I(className='fa fa-gamepad', style={'font-size': '250%'})
                        ], sm=4, align="center")
                    ]),
                    # Seção do Switch de Tema (Sem textos extras)
                    dbc.Row([
                        dbc.Col([
                            html.P("Alternar Tema:", style={'margin-top': '15px', 'font-size': '90%'}),
                            ThemeSwitchAIO(aio_id="theme", themes=[url_theme1, url_theme2]),
                        ])
                    ]),
                ])
            ], style=tab_card)
        ], sm=4, lg=2),

        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    dcc.Graph(id='graph0', className='dbc', config={"displayModeBar": False})
                ])
            ], style=tab_card)
        ], sm=12, lg=10)
    ], className='g-2 my-auto', style={'margin-top': '7px'}),
    
    # Row 2: Range Slider de Anos
    dbc.Row([
        dbc.Col([
            dbc.Card([                
                dbc.Row([
                    dbc.Col([
                        dcc.RangeSlider(
                            id='rangeslider',
                            marks={int(x): str(x) for x in range(1980, 2018, 5)},
                            step=1,                
                            min=1980,
                            max=2017,
                            value=[1980, 2017],   
                            dots=True,             
                            pushable=3,
                            tooltip={'always_visible': False, 'placement': 'bottom'},
                        )
                    ], sm=12, style={'margin-top': '15px'}),
                ], className='g-1', style={'padding': '10px'}) 
            ], style=tab_card)
        ])
    ], className='g-2 my-auto', style={'margin-top': '7px'}),

    # Row 3: Gráficos de Barras, Linhas e Indicadores
    dbc.Row([
        # Top 10 Games
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H4("Top 10 Vendas Globais (M)"),
                    dcc.Graph(id='graph1', className='dbc', config={"displayModeBar": False})
                ])
            ], style=tab_card)
        ], sm=12, lg=4, style={'margin-top': '7px'}),
        
        # Coluna da Direita (Linha do tempo + Indicadores + Filtro)
        dbc.Col([
            dbc.Row([
                dbc.Col([
                    dbc.Card([
                        dbc.CardBody([
                            dcc.Graph(id='graph2', className='dbc', config={"displayModeBar": False})
                        ])
                    ], style=tab_card)
                ])
            ]),
            dbc.Row([
                # Indicador Publisher
                dbc.Col([
                    dbc.Card([
                        dcc.Graph(id='graph3', className='dbc', config={"displayModeBar": False})
                    ], style=tab_card)
                ], sm=12, lg=4),
                # Indicador Gênero
                dbc.Col([
                    dbc.Card([
                        dcc.Graph(id='graph4', className='dbc', config={"displayModeBar": False})
                    ], style=tab_card)
                ], sm=12, lg=4),
                # Filtro de Gênero
                dbc.Col([
                    dbc.Card([
                        dbc.CardBody([
                            html.H6('Filtro por Gênero'),
                            dbc.RadioItems(
                                id="radio-genre",
                                options=[{"label": x, "value": x} for x in global_genres],
                                value='Global',
                                inline=True,
                                labelCheckedClassName="text-success",
                                inputCheckedClassName="border border-success bg-success",
                                style={'font-size': '85%'}
                            ),
                        ])
                    ], style=tab_card)
                ], sm=12, lg=4)
            ], className='g-2 my-auto', style={'margin-top': '7px'})
        ], sm=12, lg=8)
    ], justify='center', className='g-2 my-auto'),

], fluid=True, style={'height': '100vh'})


# ======== Callbacks ========== #

@app.callback(
    Output('graph0', 'figure'),
    [Input('rangeslider', 'value'),
     Input('radio-genre', 'value'),
     Input(ThemeSwitchAIO.ids.switch("theme"), "value")]
)
def update_pies(date, radio, toggle):
    template = template_theme1 if toggle else template_theme2
    mask = (df['Year'] >= date[0]) & (df['Year'] <= date[1])
    if radio != 'Global':
        mask = mask & (df['Genre'] == radio)
    
    df_f = df.loc[mask]
    fig = make_subplots(rows=1, cols=4, specs=[[{"type": "pie"}]*4], 
                        subplot_titles=("N. América", "Europa", "Japão", "Outros"))

    regions = ['NA_Sales', 'EU_Sales', 'JP_Sales', 'Other_Sales']
    for i, reg in enumerate(regions):
        df_reg = df_f.sort_values(by=reg, ascending=False).head(5)
        fig.add_trace(go.Pie(labels=df_reg['Name'], values=df_reg[reg], hole=.3), row=1, col=i+1)

    fig.update_layout(margin={"l":10, "r":10, "t":40, "b":10}, height=220, template=template)
    return fig

@app.callback(
    Output('graph1', 'figure'),
    [Input('rangeslider', 'value'),
     Input('radio-genre', 'value'),
     Input(ThemeSwitchAIO.ids.switch("theme"), "value")]
)
def update_bar(date, radio, toggle):
    template = template_theme1 if toggle else template_theme2
    mask = (df['Year'] >= date[0]) & (df['Year'] <= date[1])
    if radio != 'Global':
        mask = mask & (df['Genre'] == radio)
    
    df_top = df.loc[mask].sort_values(by='Global_Sales', ascending=False).head(10).iloc[::-1]
    
    fig = go.Figure(go.Bar(x=df_top['Global_Sales'], y=df_top['Name'], orientation='h', text=df_top['Global_Sales'], textposition='auto'))
    fig.update_layout(main_config, height=400, template=template)
    return fig

@app.callback(
    Output('graph2', 'figure'),
    [Input('rangeslider', 'value'),
     Input('radio-genre', 'value'),
     Input(ThemeSwitchAIO.ids.switch("theme"), "value")]
)
def update_line(date, radio, toggle):
    template = template_theme1 if toggle else template_theme2
    mask = (df['Year'] >= date[0]) & (df['Year'] <= date[1])
    if radio != 'Global':
        mask = mask & (df['Genre'] == radio)

    df_anos = df.loc[mask].groupby('Year')['Global_Sales'].sum().reset_index()
    fig = go.Figure(go.Scatter(x=df_anos['Year'], y=df_anos['Global_Sales'], mode='lines+markers', fill='tonexty'))
    fig.update_layout(main_config, height=200, template=template, title="Evolução de Vendas no Tempo")
    return fig

@app.callback(
    [Output('graph3', 'figure'),
     Output('graph4', 'figure')],
    [Input('rangeslider', 'value'),
     Input(ThemeSwitchAIO.ids.switch("theme"), "value")]
)
def update_indicators(date, toggle):
    template = template_theme1 if toggle else template_theme2
    df_filtered = df[(df['Year'] >= date[0]) & (df['Year'] <= date[1])]

    # Melhores de todos os tempos no período
    pub_max = df_filtered.groupby('Publisher')['Global_Sales'].sum().idxmax()
    pub_val = df_filtered.groupby('Publisher')['Global_Sales'].sum().max()
    
    gen_max = df_filtered.groupby('Genre')['Global_Sales'].sum().idxmax()
    gen_val = df_filtered.groupby('Genre')['Global_Sales'].sum().max()

    fig1 = go.Figure(go.Indicator(mode="number", value=pub_val, 
        title={"text": f"<span style='font-size:0.8em'>{pub_max}</span><br><span style='font-size:0.6em'>Top Publisher</span>"}))
    
    fig2 = go.Figure(go.Indicator(mode="number", value=gen_val, 
        title={"text": f"<span style='font-size:0.8em'>{gen_max}</span><br><span style='font-size:0.6em'>Top Gênero</span>"}))

    for f in [fig1, fig2]:
        f.update_layout(main_config, height=250, template=template)

    return fig1, fig2

if __name__ == '__main__':
    app.run(debug=True)
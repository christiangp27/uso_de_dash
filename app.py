import plotly.express as px
from dash import Dash, dcc, html

app = Dash() 

datos = px.data.tips() 
figura = px.pie(datos, names="day", values="tip") 

datos2 = px.data.gapminder()
figura2 = px.bar(datos2, x='year', y='gdpPercap')

app.layout=html.Div([
    html.H1("Gráfico de pastel de boletas vendidas por día"),
    dcc.Graph(figure=figura),
    html.H1("Gráfico de barras de ventas por año"),
    dcc.Graph(figure=figura2)
])

app.run(debug=True, use_reloader=False)
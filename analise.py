import pandas as pd
import plotly.express as px

df = pd.read_csv("dados.csv")
print(f"Média: {df['valor'].mean()}")

fig = px.bar(df, x="nome", y="valor", title="Valores por Mês")
fig.show()
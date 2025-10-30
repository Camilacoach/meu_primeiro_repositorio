import matplotlib.pyplot as plt
import pandas as pd

file = "empresas_desempenho.csv"
df = pd.read_csv(file)
df.head()


#Gráfico de linha
filtro = df["Setor"]== "Comércio"
df_com = df.loc[filtro]
plt.figure(figsize = (8,5))
plt.plot(df_com["Ano"], df_com ["Receita"]) #quando fala q é plot é linha
plt.title("Grafico de Linha Receita x Ano")
plt.xlabel ("Ano")
plt.xlabel ("Receita")
plt.show()


#Gráfico de barras

import matplotlib.pyplot as plt
import pandas as pd

file = "empresas_desempenho.csv"
df = pd.read_csv(file)
df.head()


df_grouped = df.groupby("Setor")["Receita"].sum().reset_index()
plt.figure(figsize = (8,5))
plt.bar(df_grouped["Setor"], df_grouped ["Receita"])
plt.title("Grafico de Barras Setor x Receita")
plt.xlabel ("Setor")
plt.xlabel ("Receita")
plt.show()


#Gráfico de pizza

import matplotlib.pyplot as plt
import pandas as pd

file = "empresas_desempenho.csv"
df = pd.read_csv(file)
df.head()


df_part = df.groupby("Setor")["ParticipacaoMercado"].mean().reset_index()
plt.figure(figsize = (8,5))
plt.pie(df_part["ParticipacaoMercado"], autopct = "%1.1f%%")  # 1.1 é o float e dps 
plt.title("Grafico de Pizza de Participacao do Mercado")
plt.show()





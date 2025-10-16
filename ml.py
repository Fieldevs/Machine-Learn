import pandas as pd
import matplotlib.pyplot as plt

# Lendo o arquivo CSV
df = pd.read_csv("pizzas.csv")

# Exibir as primeiras linhas (opcional, só pra conferir)
print(df.head())

# Gerar o gráfico de dispersão
df.plot(kind="scatter", x="diametro", y="preco")

# Ajustar rótulos e título
plt.title("Relação entre Diâmetro e Preço da Pizza")
plt.xlabel("Diâmetro (cm)")
plt.ylabel("Preço (R$)")
plt.grid(True)
plt.show()

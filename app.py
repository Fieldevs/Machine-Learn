import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression

df = pd.read_csv("pizzas.csv")

modelo = LinearRegression()

x = df[["diametro"]]
y = df[["preco"]]

modelo.fit(x, y)

st.title("Calculando o valor de uma pizza em relação ao seu diâmetro")
st.divider()

diametro = st.number_input("Digite o tamnho do diâmetro da pizza:")

if diametro:
    preco_previsto = modelo.predict([[diametro]])[0][0]
    st.write(f"O valor de um pizza com o diâmetro de {diametro:.2f}cm equivale a R${preco_previsto:.2f}.")




import pandas as pd
import paths
import streamlit as st
#Aqui hago uno de los incisos de imprimir estadisticas
# Inciso 9
route = paths.rank_route # Me traigo la ruta de mi archivo.csv
df_rank= pd.read_csv(route) 
groupo = df_rank.groupby('dif') # Agrupo por dificultad
df_nuevo = groupo.agg(
    cantidad=('cant', 'size'), #Contavilizo la cantidad por cada dificultad
    promedio=('cant', 'mean') # Calculo promedio por dificultad
)
st.subheader("En la siguiente tabla se ve la cantidad de jugadores que eligio cada dificultad")
st.subheader("Y a su vez, el promedio de puntaje por dificultad")
st.dataframe(df_nuevo) # Imprimo mi dataframe
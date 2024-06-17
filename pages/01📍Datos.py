import streamlit as st
from graficos import mapas, barras, tortas, burbujas
import paths
import pandas as pd

st.markdown(
    """ 
    <style>
    .stApp {
        background-color: #5BA8A0;
        color: white;
    }
     .stMarkdown p {
        color: white;
    }
    </style>
    """, 
    unsafe_allow_html=True
)

st.sidebar.markdown("### Seccion Datos")

st.sidebar.markdown("""
   Aquí encontraras la informacion de los datos
   utilizados para el juego. Donde podrás interactuar
   con mapas, graficos y más
""")

st.header("Conociendo nuestros datos")

df_airports = pd.read_csv(paths.airports_route)
df_lakes = pd.read_csv(paths.lakes_route)

mapas.crear_mapas(df_lakes, df_airports)

barras.crear_barra(df_lakes, df_airports)
                    
tortas.crear_torta(df_lakes, df_airports)

burbujas.crear_burbuja(df_lakes, df_airports)

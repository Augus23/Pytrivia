import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import paths
from graficos import mapas, barras, tortas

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


df_airports = pd.read_csv(paths.airports_route)
df_lakes = pd.read_csv(paths.lakes_route)


config = {
    'displayModeBar': False  # Ocultar la barra de herramientas
}

st.header("Conociendo nuestros datos")
st.subheader("Seleccione una elevacion de aeropuerto para mostrar en el mapa")

mapas.crear_mapas()

# grafico de barras elevacion aeropuertos

barras.crear_barra()
                    

# Grafico de torta

tortas.crear_torta()
# Grafico de burbujas


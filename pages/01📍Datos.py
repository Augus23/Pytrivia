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

# creamos los dataframes con los cuales trabajaremos para todos los graficos
df_airports = pd.read_csv(paths.airports_route)
df_lakes = pd.read_csv(paths.lakes_route)


# reemplazo por un nombre mas corto para que se vea mejor en el grafico
df_airports['prov_name'] = df_airports['prov_name'].replace(
    'Tierra del Fuego, Antártida e Islas del Atlántico Sur'
    ,'Tierra del Fuego')

df_airports['prov_name'] = df_airports['prov_name'].replace(
    'Buenos Aires, Ciudad Autónoma de','CABA')

df_lakes['Ubicación'] = df_lakes['Ubicación'].replace(
    'Tierra del Fuego, Antártida e Islas del Atlántico Sur'
    ,'Tierra del Fuego')


mapas.crear_mapas(df_lakes, df_airports)

barras.crear_barra(df_lakes, df_airports)
                    
tortas.crear_torta(df_lakes, df_airports)

burbujas.crear_burbuja(df_lakes, df_airports)

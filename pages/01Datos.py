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

st.subheader("Grafico de burbujas")

opcion_burbujas = st.selectbox("Seleccione la tematica del grafico" , ["Lagos por provincia" , "Aeropuertos por provincia"])

if opcion_burbujas == "Lagos por provincia":
    df_lakes['Ubicación'] = df_lakes['Ubicación'].replace('Tierra del Fuego, Antártida e Islas del Atlántico Sur','Tierra del Fuego')

    df_lakes_bubble = df_lakes.groupby('Ubicación').size().reset_index(name = 'Lagos')

    bubble_charts = px.scatter(df_lakes_bubble,x="Ubicación", y="Lagos",
                    size = 'Lagos',
                    hover_name="Ubicación")

    bubble_charts.update_layout(
        title= "Grafico de Burbujas Interactivo",
        xaxis_title='Provincia',
        yaxis_title='Cantidad de lagos',
        xaxis_tickangle=75,
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(
            family="Arial",
            size=12,
            color="Black"
        ))
    st.plotly_chart(bubble_charts, config=config)
else:
    df_airports = df_airports.groupby('prov_name').size().reset_index(name = 'Airports')

    df_airports_bubbles = px.scatter(df_airports,x="prov_name", y="Airports",
                    size = 'Airports',
                    hover_name="prov_name")

    df_airports_bubbles.update_layout(
         title= "Grafico de Burbujas Interactivo",
        xaxis_title='Provincia',
        yaxis_title='Cantidad de Aeropuertos',
        xaxis_tickangle=75,
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(
            family="Arial",
            size=12,
            color="Black"
    ))

    st.plotly_chart(df_airports_bubbles, config=config)
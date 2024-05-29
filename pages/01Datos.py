import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd
import paths
import numpy as np
import folium
from streamlit_folium import st_folium
import plotly.graph_objects as go
import plotly.express as px

st.markdown(
    """ 
    <style>
    .stApp {
        background-color: black;
        color: black;
    }
     .stMarkdown p {
        color: black;
    }
    </style>
    """, 
    unsafe_allow_html=True
)
df_airports = pd.read_csv(paths.airports_route)
df_lakes = pd.read_csv(paths.lakes_route)


m = folium.Map(
    location=(-33.457606, -65.346857),
    control_scale=True,
    zoom_start=5,
    name = 'es'
)

st.header("Conociendo nuestros datos")
st.subheader("Seleccione una elevacion para mostrar en el mapa")

coordenadas = df_airports[['latitude_deg' , 'longitude_deg', 'elevation_name' , 'name']]

opcion_bajo = st.checkbox("Bajo")
opcion_medio = st.checkbox("Medio")
opcion_alto = st.checkbox("Alto")

opcion = []

if opcion_bajo:
    opcion.append("bajo")
if opcion_medio:
    opcion.append("medio")
if opcion_alto:
    opcion.append("alto")

def definir_color(elevation):
    """ Esta..."""
    match elevation:
        case 'bajo':
            return 'blue'
        case 'medio':
            return 'green'
        case 'alto':
            return 'red'

def add_marker(row, option):
    color = definir_color(row['elevation_name'])
    if row['elevation_name'] in option:
        folium.Marker(
        [row['latitude_deg'], row['longitude_deg']],
        popup=row['name'],
        icon=folium.Icon(color=color)
        ).add_to(m)

coordenadas.apply(add_marker, option = opcion, axis=1)

st_folium(m, width=700, height=1000)


# Grafico de torta

df_lakes_pie = df_lakes.groupby('Sup tamaño')['Ubicación'].nunique()

labels = df_lakes_pie.index
values = df_lakes_pie.values

grafico_torta = go.Figure(data=[go.Pie(labels=labels, values=values, hole=0.4,
                          hoverinfo= 'all')] )

grafico_torta.update_layout(
    title="Grafico de torta dataset de lagos",
    title_font=dict(size=20),
    title_x=0.5,  # Centrar el título horizontalmente
    width=800,
    height=600,
    font=dict(size=14)
    )

colors = ['gold', 'mediumturquoise', 'darkorange']
grafico_torta.update_traces(
    marker=dict(colors=colors),
    textposition='inside'
)

st.plotly_chart(grafico_torta)

# Grafico de burbujas
df_lakes_bubble = df_lakes.groupby('Ubicación').size().reset_index(name = 'Lagos')

bubble_charts = px.scatter(df_lakes_bubble,x="Ubicación", y="Lagos",
                 size = 'Lagos',
                 hover_name="Ubicación")

st.plotly_chart(bubble_charts)
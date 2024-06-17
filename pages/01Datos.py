import streamlit as st
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import paths
import numpy as np
import folium
from streamlit_folium import st_folium
from graphics import mapas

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

m = folium.Map(
    location=(-35.457606, -65.346856),
    control_scale=True,
    zoom_start=5,
    name = 'Mapa de Aeropuertos'
)

st.header("Conociendo nuestros datos")
st.subheader("Seleccione una elevacion de aeropuerto para mostrar en el mapa")

# mapa de aeropuertos

coordenadas = df_airports[['latitude_deg' , 'longitude_deg', 'elevation_name' , 'name']]

opcion_bajo = st.checkbox("Bajo")
opcion_medio = st.checkbox("Medio")
opcion_alto = st.checkbox("Alto")

opcion = []

if opcion_bajo:
    opcion.append(1)
if opcion_medio:
    opcion.append(2)
if opcion_alto:
    opcion.append(3)

coordenadas.apply(mapas.add_marker, option = opcion, axis=1)

st_folium(m, width=700, height=700)

# mapa de lagos

st.subheader("Seleccione un tamaño de lago para mostrar en el mapa")

info_lakes = []

for index,row in df_lakes.iterrows():
    nombre = row['Nombre']
    latitud, longitud = row['Coordenadas'].split('||')
    tamaño = row['Sup tamaño']

    info_lakes.append([nombre,float(latitud),float(longitud),tamaño]) 



opcion_grande = st.checkbox("grande")
opcion_medio = st.checkbox("medio")
opcion_chico = st.checkbox("chico")

opcion = []

if opcion_chico:
    opcion.append(1)
if opcion_medio:
    opcion.append(2)
if opcion_grande:
    opcion.append(3)




mapa = folium.Map(
    location=(-35.457606, -65.346857),
    control_scale=True,
    zoom_start=5,
    name = 'Mapa de lagos'
)

for lake in info_lakes:
    mapas.add_marker(lake,opcion)

st_folium(mapa, width=700, height=700)

# grafico de barras elevacion aeropuertos

df_airports['prov_name'] = df_airports['prov_name'].replace('Tierra del Fuego, Antártida e Islas del Atlántico Sur','Tierra del Fuego')

provincias = df_airports['prov_name'].unique()

st.subheader("Seleccione la o las elevaciones que quiere ver en el grafico de barras")

opcion = st.selectbox("",["Chico","Medio","Grande"])

if opcion == "Chico":
    tipo_aeropuerto = "small_airport"
elif opcion == "Medio":
    tipo_aeropuerto = "medium_airport"
elif opcion == "Grande":
    tipo_aeropuerto = "large_airport"

df_filtered = df_airports[df_airports['type'] == tipo_aeropuerto]

cantidades_por_provincia = df_filtered.groupby('prov_name').size().sort_values(ascending=False)

fig_bar = go.Figure(data=go.Bar(x=cantidades_por_provincia.index, y=cantidades_por_provincia.values, 
                    marker=dict(color='green')))

fig_bar.update_layout(
    title = "Cantidad de aeropuertos por Provincia de tipo " + opcion,
    xaxis_title = 'Provincia',
    yaxis_title = 'Cantidad',
    xaxis = dict(tickangle=45),
    plot_bgcolor='rgba(0,0,0,0)',
    paper_bgcolor='rgba(0,0,0,0)'
)

st.plotly_chart(fig_bar, config=config)
                    

# Grafico de torta

st.subheader("Seleccione los tipos de lagos que quiere ver en el grafio de torta")

df_lakes_pie = df_lakes.groupby('Sup tamaño')['Ubicación'].nunique()

labels = df_lakes_pie.index
values = df_lakes_pie.values

grafico_torta = go.Figure(data=[go.Pie(labels=labels, values=values, hole=0.4,
                          hoverinfo= 'all')] )

grafico_torta.update_layout(
    title="Grafico de torta dataset de lagos",
    title_font=dict(size=20),
    title_x=0.5,  # Centrar el título horizontalmente
    width=700,
    height=600,
    plot_bgcolor='rgba(0,0,0,0)',
    paper_bgcolor='rgba(0,0,0,0)',
    font=dict(size=14)
    )

colors = ['gold', 'mediumturquoise', 'darkorange']
grafico_torta.update_traces(
    marker=dict(colors=colors),
    textposition='inside'
)

st.plotly_chart(grafico_torta, config=config)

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
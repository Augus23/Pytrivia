import folium
import paths
import streamlit as st
import pandas as pd
from streamlit_folium import st_folium

def crear_mapas():

    def definir_color(valor):
        """ Esta..."""
        if valor.lower() == 'bajo' or valor.lower() == 'chico': 
                return 'red'
        if valor.lower() == 'medio':
                return 'green'
        if valor.lower() == 'grande' or valor.lower() == 'alto':
                return 'blue'

    def add_marker1(row, option):
        color = definir_color(row['elevation_name'])
        if row['elevation_name'] in option:
            folium.Marker(
            [row['latitude_deg'], row['longitude_deg']],
            popup=row['name'],
            icon=folium.Icon(color=color)
            ).add_to(m)
            
    def add_marker2(row, option):
        color = definir_color(row[3])
        if row[3].lower() in option:
            folium.Marker(
            [row[1], row[2]],
            popup=row[0],
            icon=folium.Icon(color=color)
            ).add_to(mapa)

    st.subheader("Seleccione una elevacion de aeropuerto para mostrar en el mapa")

    df_airports = pd.read_csv(paths.airports_route)
    df_lakes = pd.read_csv(paths.lakes_route)

    m = folium.Map(
        location=(-35.457606, -65.346856),
        control_scale=True,
        zoom_start=5,
        name = 'Mapa de Aeropuertos'
    )

    # mapa de aeropuertos

    coordenadas = df_airports[['latitude_deg' , 'longitude_deg', 'elevation_name' , 'name']]

    opcion_bajo = st.checkbox("Bajo")
    opcion_medio = st.checkbox("Medio")
    opcion_alto = st.checkbox("Alto")

    opcion = []

    if opcion_bajo:
        opcion.append('bajo')
    if opcion_medio:
        opcion.append('medio')
    if opcion_alto:
        opcion.append('alto')

    coordenadas.apply(add_marker1, option = opcion, axis=1)

    st_folium(m, width=700, height=700)

    # mapa de lagos

    st.subheader("Seleccione un tamaño de lago para mostrar en el mapa")

    info_lakes = []

    for index,row in df_lakes.iterrows():
        nombre = row['Nombre']
        latitud, longitud = row['Coordenadas'].split('||')
        tamaño = row['Sup tamaño']

        if tamaño:
            info_lakes.append([nombre,float(latitud),float(longitud),tamaño]) 

    opcion_chico = st.checkbox("Chico")
    opcion_medio = st.checkbox("Medio ")
    opcion_grande = st.checkbox("Grande")

    opcion = []

    if opcion_chico:
        opcion.append('chico')
    if opcion_medio:
        opcion.append('medio')
    if opcion_grande:
        opcion.append('grande')

    mapa = folium.Map(
        location=(-35.457606, -65.346857),
        control_scale=True,
        zoom_start=5,
        name = 'Mapa de lagos'
    )

    for lake in info_lakes:
        add_marker2(lake,opcion)

    st_folium(mapa, width=700, height=700)
    
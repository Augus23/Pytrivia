import folium
import streamlit as st
from streamlit_folium import st_folium

def crear_mapas(df_lakes, df_airports):
    """crear_mapas recibe los dos dataframes (el de lagos y el de aeropuertos) y
      a partir de estos crea los marcadores en ambos mapas"""

    def definir_color(valor):
        """ Esta funcion devuelve el color del marcador para ambos mapas, 
        recibe un valor que sera un tamaño de lago o un tipo de elevacion"""
        if valor.lower() == 'bajo' or valor.lower() == 'chico': 
                return 'red'
        if valor.lower() == 'medio':
                return 'green'
        if valor.lower() == 'grande' or valor.lower() == 'alto':
                return 'blue'

    def add_marker1(row, option):
        """add_marker1 tiene como parametros una fila y una lista con los tipos de 
        elevacion que el usuario quiere ver en el mapa y agrega un marcador al mapa 
        del color que le retorne la funcion definir_color"""
        color = definir_color(row['elevation_name'])
        if row['elevation_name'] in option:
            folium.Marker(
            [row['latitude_deg'], row['longitude_deg']],
            popup=row['name'],
            icon=folium.Icon(color=color)
            ).add_to(m)
            
    def add_marker2(row, option):
        """add_marker2 tiene como parametros una fila y una lista con los tamaños de 
        lago que el usuario quiere ver en el mapa y agrega un marcador al mapa del color 
        que le retorne la funcion definir_color"""
        color = definir_color(row[3])
        if row[3].lower() in option:
            folium.Marker(
            # row[1] y row[2] son las coordenadas del lago
            [row[1], row[2]],
            # popup es el mensaje que sale al clickear el marcador (row[0] es nombre del lago)
            popup=row[0],
            icon=folium.Icon(color=color)
            ).add_to(mapa)

    st.subheader('Seleccione una elevacion de aeropuerto para mostrar en el mapa')

    # Se crea el mapa
    m = folium.Map(
        location=(-35.457606, -65.346856),
        control_scale=True,
        zoom_start=5,
        name = 'Mapa de Aeropuertos'
    )

    # mapa de aeropuertos
    coordenadas = df_airports[['latitude_deg' , 'longitude_deg', 'elevation_name' , 'name']]

    # Para que el usuario seleccione una opción
    opcion_bajo = st.checkbox('Bajo')
    opcion_medio = st.checkbox('Medio')
    opcion_alto = st.checkbox('Alto')


    # Las opciones seleccionadas por el usuario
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

    st.subheader('Seleccione un tamaño de lago para mostrar en el mapa')

    info_lakes = []

    # Iteramos sobre cada fila del dataframe para dividir la columna coordenadas    
    for index,row in df_lakes.iterrows():
        nombre = row['Nombre']
        latitud, longitud = row['Coordenadas'].split('||')
        tamaño = row['Sup tamaño']

    # Me aseguro que haya un valor en tamaño
        if tamaño:
            info_lakes.append([nombre,float(latitud),float(longitud),tamaño]) 

    # Para que el usuario seleccione una opción
    opcion_chico = st.checkbox('Chico')
    opcion_medio = st.checkbox('Medio ')
    opcion_grande = st.checkbox('Grande')


    # Las opciones seleccionadas por el usuario
    opcion = []

    if opcion_chico:
        opcion.append('chico')
    if opcion_medio:
        opcion.append('medio')
    if opcion_grande:
        opcion.append('grande')

    # Se crea el mapa
    mapa = folium.Map(
        location=(-35.457606, -65.346857),
        control_scale=True,
        zoom_start=5,
        name = 'Mapa de lagos'
    )

    # Se utiliza la función en cada lago 
    for lake in info_lakes:
        add_marker2(lake,opcion)

    st_folium(mapa, width=700, height=700)
    
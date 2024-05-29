import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd
import paths
import numpy as np
import folium
from streamlit_folium import st_folium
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

st.multiselect()

coordenadas = df_airports[['latitude_deg' , 'longitude_deg', 'elevation_name']]

opcion = st.selectbox("Seleccione la elevacion del aeropuerto que quira ver en el mapa " , 
                      ["Baja","Media","Alta"])


def definir_color(elevation):
    """ Esta..."""
    match elevation:
        case 'bajo':
            return 'blue'
        case 'medio':
            return 'green'
        case 'alto':
            return 'red'
        
def add_marker(row):
    color = definir_color(row['elevation_name'])
    folium.Marker(
        [row['latitude_deg'], row['longitude_deg']],
        popup=row['elevation_name'],
        icon=folium.Icon(color=color)
        ).add_to(m)

coordenadas.apply(add_marker, axis=1)

st_folium(m, width=700, height=1000)
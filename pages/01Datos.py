import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd
import paths
import numpy as np
import folium
from streamlit_folium import st_folium
from streamlit_folium import folium_static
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
df_poblation = pd.read_csv(paths.censo_route)
#st.write(df_airports)
#st.write(conteo_tipos)

opcion = st.selectbox("Seleccione el tipo de dato que quiere saber sobre su cantidad por provincia: " , 
                      ["Aeropuertos","Lagos","Poblacion"])

if opcion == "Aeropuertos" : 
    conteo_tipos = df_airports.prov_name.value_counts()
    xlabel = ('Provincias')
    ylabel = ('Cantidad')
    titulo =  ('Cantidad de aeropuertos por provincia')

elif opcion == "Lagos" :
    conteo_tipos = df_lakes.Ubicación.value_counts()
    xlabel = ('Provincias')
    ylabel = ('Cantidad') 
    titulo =  ('Cantidad de lagos por provincia')

elif opcion == "Poblacion" :
    conteo_tipos = df_poblation.set_index('Jurisdicción')['Total de población'].sort_values(ascending=False)
    xlabel = 'Provincias'
    ylabel = 'Población'
    titulo = 'Población por provincia'

fig, ax = plt.subplots()
conteo_tipos.plot(kind='bar', ax=ax)
ax.set_xlabel(xlabel)
ax.set_ylabel(ylabel)
ax.set_title(titulo)
plt.xticks(rotation=45, ha='right')

# Mostrar el gráfico en la aplicación
st.pyplot(fig)

m = folium.Map(
    location=(-33.457606, -65.346857),
    control_scale=True,
    zoom_start=5,
    name = 'es'
)

st_folium(m, width=1000, height=1000)





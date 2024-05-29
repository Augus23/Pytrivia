import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd
import paths
import numpy as np
st.markdown(
    """
    <style>
    .stApp {
        background-color: Lightblue;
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
st.write(df_airports)
conteo_tipos = df_airports.prov_name.value_counts()
st.write(conteo_tipos)

fig, ax = plt.subplots()
conteo_tipos.plot(kind='bar', ax=ax)
ax.set_xlabel('Provincias')
ax.set_ylabel('Cantidad')
ax.set_title('Cantidad de aeropuertos por provincia')

# Mostrar el gráfico en la aplicación
st.pyplot(fig)

st.map(df_airports,'longitude_deg','longitude_deg',size=20,color= '#0044ff')


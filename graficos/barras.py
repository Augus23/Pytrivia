import streamlit as st
import plotly.graph_objects as go
import pandas as pd
import paths

def crear_barra():

    df_airports = pd.read_csv(paths.airports_route)
    df_lakes = pd.read_csv(paths.lakes_route)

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

    config = {
    'displayModeBar': False  # Ocultar la barra de herramientas
    }
    
    st.plotly_chart(fig_bar, config=config)
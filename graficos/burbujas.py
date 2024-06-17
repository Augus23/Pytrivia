import streamlit as st
import plotly.express as px
import pandas as pd
import paths

def crear_burbuja(df_lakes, df_airports):

    st.subheader("Grafico de burbujas")

    opcion_burbujas = st.selectbox("Seleccione la tematica del grafico" , ["Lagos por provincia" , "Aeropuertos por provincia"])

    config = {
        'displayModeBar': False  # Ocultar la barra de herramientas
        }

    if opcion_burbujas == "Lagos por provincia":

        # reemplazo por un nombre mas corto para que se vea mejor en el grafico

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
        # reemplazo por un nombre mas corto para que se vea mejor en el grafico
        df_airports['prov_name'] = df_airports['prov_name'].replace('Buenos Aires, Ciudad Autónoma de','CABA')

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
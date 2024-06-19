import streamlit as st
import plotly.express as px


def crear_burbuja(df_lakes, df_airports):
    """Esta funcion crea a partir de los dataframes de lagos y aeropuertos
    el grafico de burbujas del apartado de datos"""
    
    st.subheader('Grafico de burbujas')


    # El usuario elije la tematica del grafico
    opcion_burbujas = st.selectbox('Seleccione la tematica del grafico' , ['Lagos por provincia' , 'Aeropuertos por provincia'])

    config = {
        'displayModeBar': False  # Ocultar la barra de herramientas
        }

    if opcion_burbujas == 'Lagos por provincia':

        # Agrupo por provincia la cantidad de lagos que tienen
        # reset_index(name = 'Lagos') crea un indice con el nombre de columna 'Lagos'
        df_lakes_bubble = df_lakes.groupby('Ubicación')['Nombre'].nunique().reset_index(name = 'Lagos')

        # px.scatter es para crear el grafico de burbujas
        
        bubble_charts = px.scatter(df_lakes_bubble,x='Ubicación', y='Lagos',
                        size = 'Lagos',
                        hover_name='Ubicación'
                        )

        # personalizacion del grafico
        bubble_charts.update_layout(
            title= 'Grafico de Burbujas Interactivo',
            xaxis_title='Provincia',
            yaxis_title='Cantidad de lagos',
            xaxis_tickangle=75,
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(
                family='Arial',
                size=12,
                color='Black'
            ))

        # se manda a imprimir en la pantalla
        st.plotly_chart(bubble_charts, config=config)
    
    else:
        # se agrupo por provincia la cantidad de aeropuertos que tiene
        # reset_index(name = 'Lagos') crea un indice con el nombre de columna 'Airports' 
        df_airports = df_airports.groupby('prov_name')['id'].nunique().reset_index(name = 'Airports')

        # con px.scatter se crea el grafico de burbujas
        df_airports_bubbles = px.scatter(df_airports,x='prov_name', y='Airports',
                        size = 'Airports',
                        hover_name='prov_name')

        # personalizacion del grafico
        df_airports_bubbles.update_layout(
            title= 'Grafico de Burbujas Interactivo',
            xaxis_title='Provincia',
            yaxis_title='Cantidad de Aeropuertos',
            xaxis_tickangle=75,
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(
                family='Arial',
                size=12,
                color='Black'
        ))

        # se imprime en pantalla
        st.plotly_chart(df_airports_bubbles, config=config)
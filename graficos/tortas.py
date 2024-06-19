import streamlit as st
import plotly.graph_objects as go

def crear_torta(df_lakes, df_airports):
    """Esta funcion crea todos los graficos de torta de la seccion de datos, a partir de
      los dataframes de lagos y aeropuertos que recibe como parametro"""

    # El usuario elija la tematica del grafico
    opcion = st.selectbox("",["Lagos" , "Aeropuertos"])

    if opcion == "Lagos":
        st.subheader("Lagos por provincia")

        # agrupo por provincia la cantidad de lagos que tiene
        df_lakes_pie = df_lakes.groupby('Ubicación')['Nombre'].nunique()

        # las etiquetas de la torta van a ser las provincias
        labels = df_lakes_pie.index
        # los valores van a ser la cantidad de lagos que hay en cada provincia
        values = df_lakes_pie.values

        # se crea la figura
        grafico_torta = go.Figure(data=[go.Pie(labels=labels, values=values, hole=0.4,
                                hoverinfo= 'all')] )

        # personalizacion de la figura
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
        # para elejir los colores
        grafico_torta.update_traces(
            marker=dict(colors=colors),
            textposition='inside'
        )

        config = {
        'displayModeBar': False  # Ocultar la barra de herramientas
        }
        # mostrar torta en pantalla
        st.plotly_chart(grafico_torta, config=config)
    else:

        # Agrupo por provincia la cantidad de aeropuertos con los que cuenta
        df_airports_pie = df_airports.groupby('prov_name')['name'].nunique()

        st.subheader("Aeropuertos por provincia")

        # Las etiquetas del grafico van a ser las provincias 
        labels = df_airports_pie.index

        # Los porcentajes del grafico son en funcion de la cantidad de aeropuertos por provincia
        values = df_airports_pie.values

        # creo la figura
        grafico_torta = go.Figure(data=[go.Pie(labels=labels, values=values, hole=0.4,
                                hoverinfo= 'all')] )

        # personalizacion de la figura
        grafico_torta.update_layout(
            title="Grafico de torta dataset de Aeropuertos",
            title_font=dict(size=20),
            title_x=0.5,  # Centrar el título horizontalmente
            width=700,
            height=600,
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(size=14)
            )

        colors = ['blueviolet', 'violetred', 'blue']
        # para cambiar los colores de la torta
        grafico_torta.update_traces(
            marker=dict(colors=colors),
            textposition='inside'
        )

        config = {
        'displayModeBar': False  # Ocultar la barra de herramientas
        }

        # mostrar torta en pantalla
        st.plotly_chart(grafico_torta, config=config)

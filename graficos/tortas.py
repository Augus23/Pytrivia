import streamlit as st
import plotly.graph_objects as go

def crear_torta(df_lakes, df_airports):

    opcion = st.selectbox("",["Lagos" , "Aeropuertos"])

    if opcion == "Lagos":
        st.subheader("Lagos por provincia")

        df_lakes_pie = df_lakes.groupby('Ubicación')['Sup tamaño'].nunique()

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

        config = {
        'displayModeBar': False  # Ocultar la barra de herramientas
        }

        st.plotly_chart(grafico_torta, config=config)
    else:

        # Agrupo por tipo de elevacion, para obtener la cantidad de cada tipo
        df_airports_pie = df_airports.groupby('prov_name')['elevation_name'].nunique()

        st.subheader("Aeropuertos por provincia")

        # Las etiquetas del grafico van a ser el tipo de elevacion
        labels = df_airports_pie.index

        # Los porcentajes del grafico son en funcion de la cantidad de aeropuertos con determinado tipo de elevacion
        values = df_airports_pie.values

        grafico_torta = go.Figure(data=[go.Pie(labels=labels, values=values, hole=0.4,
                                hoverinfo= 'all')] )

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
        grafico_torta.update_traces(
            marker=dict(colors=colors),
            textposition='inside'
        )

        config = {
        'displayModeBar': False  # Ocultar la barra de herramientas
        }

        st.plotly_chart(grafico_torta, config=config)

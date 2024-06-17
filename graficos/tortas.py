import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import paths

def crear_torta():
    
    df_airports = pd.read_csv(paths.airports_route)
    df_lakes = pd.read_csv(paths.lakes_route)

    st.subheader("Seleccione los tipos de lagos que quiere ver en el grafio de torta")

    df_lakes_pie = df_lakes.groupby('Sup tamaño')['Ubicación'].nunique()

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

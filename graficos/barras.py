import streamlit as st
import plotly.graph_objects as go

def crear_barra(df_lakes, df_airports):
    """Esta funcion crea todos los graficos de barras de la seccion de datos, a partir de
      los dataframes de lagos y aeropuertos que recibe como parametro"""

    st.subheader('Seleccione la elevacion que quiere ver en el grafico de barras')

    # Opciones para el usuario
    opcion = st.selectbox('',['Chico','Medio','Grande'])

    if opcion == 'Chico':
        tipo_aeropuerto = 'small_airport'
    elif opcion == 'Medio':
        tipo_aeropuerto = 'medium_airport'
    elif opcion == 'Grande':
        tipo_aeropuerto = 'large_airport'

    df_airports_filtrado = df_airports[df_airports['type'] == tipo_aeropuerto]

    # Agrupamos la provincia por nombre y cuenta la cantidad de ocurrencias y ordenamos de forma descendente
    cantidades_por_provincia = df_airports_filtrado.groupby('prov_name').size().sort_values(ascending=False)

    # Creo la figura
    fig_bar = go.Figure(data=go.Bar(x=cantidades_por_provincia.index, y=cantidades_por_provincia.values, 
                        marker=dict(color='orange')))

    # Personalización de la figura
    fig_bar.update_layout(
        title = 'Cantidad de aeropuertos por Provincia de tipo ' + opcion,
        xaxis_title = 'Provincia',
        yaxis_title = 'Cantidad',
        xaxis = dict(tickangle=45),
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)'
    )

    config = {
    'displayModeBar': False  # Ocultar la barra de herramientas
    }

    # Mostrar barras en pantalla
    st.plotly_chart(fig_bar, config=config)

    # lagos

    st.subheader('Seleccione el tipo de superficie que quiere ver en el grafico')

    # Opciones para el usuario
    opcion = st.selectbox('',['Chico  ','Medio  ','Grande  '])

    if opcion == 'Chico  ':
        tipo_superficie = 'chico'
    elif opcion == 'Medio  ':
        tipo_superficie = 'medio'
    elif opcion == 'Grande  ':
        tipo_superficie = 'Grande'

    df_lakes_filtrado = df_lakes[df_lakes['Sup tamaño'] == tipo_superficie]

    # Agrupamos por ubicación, contamos recurrencias y ordenamos de forma descendente
    cantidades_por_provincia = df_lakes_filtrado.groupby('Ubicación').size().sort_values(ascending=False)

    # Creo la figura
    fig_bar = go.Figure(data=go.Bar(x=cantidades_por_provincia.index, y=cantidades_por_provincia.values, 
                        marker=dict(color='orange')))
    
    # Personalización de la figura
    fig_bar.update_layout(
        title = 'Cantidad de lagos con seuperficie de tipo ' + opcion,
        xaxis_title = 'Provincia',
        yaxis_title = 'Cantidad',
        xaxis = dict(tickangle=45),
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)'
    )

    config = {
    'displayModeBar': False  # Ocultar la barra de herramientas
    }

    # Mostrar barras en pantalla
    st.plotly_chart(fig_bar, config=config)
import pandas as pd
import paths
import streamlit as st
from modulos import partidas_info

config = {
        'displayModeBar': False
        }


try:
    df_ranking = pd.read_csv(paths.rank_route)
except FileNotFoundError:
    st.subheader('No se cuenta con la informacion requerida')
else:
    # Inciso 1

    st.subheader('Cantidad usuarios por genero que jugaron pytrivia:')

    grafico_torta = partidas_info.ejercicio1(df_ranking)

    st.plotly_chart(grafico_torta, config=config)

    # Inciso 2

    st.subheader('Porcentaje de partidas que tienen una puntuación superior a la media:')

    grafico_torta = partidas_info.ejercicio2(df_ranking)

    st.plotly_chart(grafico_torta, config=config)

    # Inciso 3

    st.subheader('Partidas por día de la semana:')

    fig = partidas_info.ejercicio3(df_ranking)
    # Mostrar el gráfico en Streamlit
    st.plotly_chart(fig)

    # Inciso 4

    st.subheader('Ingrese las fechas de las cuales quiere saber el promedio mensual')

    prom_mensual = partidas_info.ejercicio4(df_ranking)

    st.subheader(f'El promedio mensual es {prom_mensual}')

    #Inciso 5

    st.subheader('Top 10 usuarios')

    df_usuarios = partidas_info.ejercicio5(df_ranking)

    st.dataframe(df_usuarios.sort_values(ascending= False).head(10))

    # Inciso 6

    st.subheader('Temáticas ordenadas por dificultad')

    df_reducido = partidas_info.ejercicio6(df_ranking)

    # Ordenamos de forma descendente
    st.dataframe(df_reducido.sort_values(ascending= False))

    # Inciso 7

    st.subheader("Comparar 2 usuarios del sistema")

    partidas_info.ejercicio7(df_ranking)

    # Inciso 8

    mostrar = partidas_info.ejercicio8(df_ranking)

    st.subheader('Mejor temática por genero')

    st.dataframe(mostrar)
                
    # Inciso 9

    st.subheader("En la siguiente tabla se ve la cantidad de jugadores que eligió cada dificultad")

    st.subheader("Y a su vez, el promedio de puntaje por dificultad")

    df_nuevo = partidas_info.ejercicio9(df_ranking)

    st.dataframe(df_nuevo) # Imprimo mi dataframe

    #Inciso 10
    
    st.subheader('🔥 Usuarios en racha 🔥')

    df_final = partidas_info.ejercicio10(df_ranking)

    st.dataframe(df_final)





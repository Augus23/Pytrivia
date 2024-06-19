import pandas as pd
import paths
import streamlit as st
from pytrivia import preguntas_juego
import pandas as pd

route = paths.rank_route

    

st.markdown(
    """
    <style>
    .stApp {
        background-color: #5D6E1E;;
    }
    </style>
    """,
    unsafe_allow_html=True
)
st.sidebar.markdown("### Seccion Ranking")
st.sidebar.markdown("""Aqui encontrarás informacion sobre las partidas
                    de cada persona que ha participado al menos
                    1 vez en el juego pytrivia""")
try:
    df_rank= pd.read_csv(route)
except FileNotFoundError:
    st.subheader('No hay jugadores cargados')
    ranks = 0
    df_rank = None
else:
    if "game_state" in st.session_state and st.session_state.game_state["state"] != "NO_CREADO":
        ranks = 5
        for i in range(5):
            st.subheader(f"Pregunta nro {i + 1}") # Muestra la pregunta y unas "Pistas"
            st.write("Pistas:")
            st.write(st.session_state.game_state["preguntas"][i])
            if (st.session_state.game_state['resp_usuario'][i] != None) and( (preguntas_juego.evaluar(
                st.session_state.game_state['resp_usuario'][i],
                st.session_state.game_state['respuestas_correctas'][i])
                )or (preguntas_juego.no_numeros(st.session_state.game_state['resp_usuario'][i],
                                            st.session_state.game_state['respuestas_correctas'][i])
                )):
                
                mensaje = preguntas_juego.mensajeCorrecto(st.session_state.game_state["resp_usuario"][i])
                st.write("Tu respuesta fue correcta")
                st.markdown(mensaje,unsafe_allow_html=True)
            else:
                if pd.isna(st.session_state.game_state["resp_usuario"][i]) or st.session_state.game_state["resp_usuario"][i] == "":
                    mensaje = preguntas_juego.mensajeIncorrecto("No hubo respuesta")
                else:
                    mensaje = preguntas_juego.mensajeIncorrecto(st.session_state.game_state["resp_usuario"][i])
                mensaje2 = preguntas_juego.mensajeCorrecto(st.session_state.game_state["respuestas_correctas"][i])
                st.write("La respuesta correcta es:")
                st.markdown(mensaje2,unsafe_allow_html=True)
                st.write("Tu respuesta fue:")
                st.markdown(mensaje,unsafe_allow_html=True)
    else:
        ranks = 15
finally:
    with st.form("Selecciona segun que dificultad te gustaría ver el Ranking"):
        Dificultad = st.selectbox("Dificultad",['Facil','Medio','Dificil'],index=None)
        boton = st.form_submit_button("Solicitar")
    if df_rank is not None:
        st.write(f'Top {ranks} jugadores:')
        if boton and Dificultad != None:
            mask = df_rank.dif==Dificultad
            df_reduced = df_rank[mask].copy()
        else:
            df_reduced = df_rank.copy()

        df_reduced = df_reduced.sort_values(by='puntaje',ascending=False).reset_index(drop=True)
        df_reduced.index = df_reduced.index + 1
        row_colu = df_reduced.shape
        if row_colu[0] > ranks:
            st.dataframe(df_reduced.head(ranks))
        else:
            st.dataframe(df_reduced)

        if "game_state" in st.session_state and st.session_state.game_state["state"] != "NO_CREADO":
            if st.button('Volver al juego'):
                st.switch_page("pages/02👾Juego.py")
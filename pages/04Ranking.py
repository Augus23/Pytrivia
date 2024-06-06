import pandas as pd
import paths
import streamlit as st
from pytrivia import dificultad
import pandas as pd
from pytrivia import dificultad
route = paths.rank_route
df_rank= pd.read_csv(route)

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
if "game_state" in st.session_state and st.session_state.game_state["state"] != "NO_CREADO":
    ranks = 5
    for i in range(5):
        st.subheader(f"Pregunta nro {i + 1}") # Muestra la pregunta y unas "Pistas"
        st.write("Pistas:")
        st.write(st.session_state.game_state["preguntas"][i])
        if (dificultad.es_flotante(st.session_state.game_state['resp_usuario'][i]) and 
            dificultad.es_flotante(st.session_state.game_state['respuestas_correctas'][i]) and 
            float(st.session_state.game_state['resp_usuario'][i]) == float(st.session_state.game_state['respuestas_correctas'][i])
            ) or (not dificultad.es_flotante(st.session_state.game_state['resp_usuario'][i]) and
                st.session_state.game_state['resp_usuario'][i].strip().upper() == st.session_state.game_state['respuestas_correctas'][i].strip().upper()
            ):
            
            mensaje = dificultad.mensajeCorrecto(st.session_state.game_state["resp_usuario"][i])
            st.write("Tu respuesta fue correcta")
            st.markdown(mensaje,unsafe_allow_html=True)
        else:
            if pd.isna(st.session_state.game_state["resp_usuario"][i]) or st.session_state.game_state["resp_usuario"][i] == "":
                mensaje = dificultad.mensajeIncorrecto("No hubo respuesta")
            else:
                mensaje = dificultad.mensajeIncorrecto(st.session_state.game_state["resp_usuario"][i])
            mensaje2 = dificultad.mensajeCorrecto(st.session_state.game_state["respuestas_correctas"][i])
            st.write("La respuesta correcta es:")
            st.markdown(mensaje2,unsafe_allow_html=True)
            st.write("Tu respuesta fue:")
            st.markdown(mensaje,unsafe_allow_html=True)
else:
    ranks = 15

with st.form("Selecciona segun que dificultad te gustaría ver el Ranking"):
    Dificultad = st.selectbox("Dificultades",['Facil','Medio','Dificil'],index=None)
    boton = st.form_submit_button("Solicitar")
st.write(f'Top {ranks} jugadores:')
if boton and Dificultad != None:
    mask = df_rank.dif==Dificultad
    df_reduced = df_rank[mask].copy()
    df_reduced = df_reduced.sort_values(by='cant',ascending=False)
    df_reduced = df_reduced.reset_index(drop=True)
    df_reduced.index = df_reduced.index + 1
    row_colu = df_reduced.shape
    if row_colu[0] > ranks:
        st.dataframe(df_reduced.head(ranks))
    else:
        st.dataframe(df_reduced)
else:
    df_reduced = df_rank.copy()
    df_reduced = df_reduced.sort_values(by='cant',ascending=False)
    df_reduced = df_reduced.reset_index(drop=True)
    df_reduced.index = df_reduced.index + 1
    row_colu = df_reduced.shape
    if row_colu[0] > ranks:
        st.dataframe(df_reduced.head(ranks))
    else:
        st.dataframe(df_reduced)
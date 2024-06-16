import streamlit as st
import paths
from pytrivia import dificultad
from pytrivia import tematicas
from pytrivia import persona

def iniciar(usuario): #"Censo","Conectividad a internet","Aeropuertos","Ciudades"
    """A este modulo le llega el usuario, y con el lo que hace es
    verificar la dificultad que eligio, y con un match, vemos que debemos
    hacer en caso de elegir determinada tematica"""
    dif = usuario.dif
    match usuario.tem:
        case "Lagos":   
            resp_quest = tematicas.preguntaslagos(dif)
        case "Censo":
            resp_quest = tematicas.preguntascenso(dif)
        case "Conectividad a internet":
            resp_quest = tematicas.preguntasconec(dif) #falta editar las columnas
        case "Aeropuertos":
            resp_quest = tematicas.preguntasair(dif)
        case "Ciudades":
            resp_quest = tematicas.preguntasciudades(dif)
    st.session_state.game_state["respuestas_correctas"] = resp_quest[0]
    st.session_state.game_state["preguntas"] = resp_quest[1]
    if dif != 'Dificil':
        st.session_state.game_state["incorrectas"] = resp_quest[2]
    st.session_state.game_state["state"] = "EN_PROCESO"
    st.rerun()
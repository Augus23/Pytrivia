import streamlit as st
import paths
from pytrivia import dificultad
from pytrivia import airports
from pytrivia import persona
def iniciar(usuario): #"Censo","Conectividad a internet","Aeropuertos","Ciudades"
    """A este modulo le llega el usuario, y con el lo que hace es
    verificar la dificultad que eligio, y con un match, vemos que debemos
    hacer en caso de elegir determinada tematica"""
    match usuario.tem:
        case "Lagos":   
            route = paths.lakes_route
        case "Censo":
            route = paths.censo_route
        case "Conectividad a internet":
            route = paths.conectivity_route
        case "Aeropuertos":
            dif = usuario.dif
            resp_quest = airports.preguntasair(dif)
            st.session_state.game_state["respuestas_correctas"] = resp_quest[0]
            st.session_state.game_state["preguntas"] = resp_quest[1]
            if dif != 'Dificil':
                st.session_state.game_state["incorrectas"] = resp_quest[2]
        case "Ciudades":
            route = paths.cities_route
    st.session_state.game_state["state"] = "EN_PROCESO"
    st.rerun()
import streamlit as st
import random
import string
import paths
import dificultad
from questions_game import airports
def iniciar(usuario): #"Censo","Conectividad a internet","Aeropuertos","Ciudades"
    match usuario.tem:
        case "Lagos":   
            route = paths.lakes_route
        case "Censo":
            route = paths.censo_route
        case "Conectividad a internet":
            route = paths.conectivity_route
        case "Aeropuertos":
            resp_quest = airports.preguntasair(usuario.dif)
            resp = resp_quest[0]
            quest = resp_quest[1]
            for i in range(1,5):
                dificultad.juego(usuario,quest,i,resp)
        case "Ciudades":
            route = paths.cities_route
    with st.form("questions"):
        
    if confirmar:
        st.session_state.game_state["respuestas"] = [respuesta1, respuesta2, respuesta3, respuesta4, respuesta5]
        st.session_state.game_state["state"] = "MOSTRAR_PUNTAJE"
        st.rerun()
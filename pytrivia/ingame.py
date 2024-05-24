import streamlit as st
import random
import string
import paths
from pytrivia import dificultad
from pytrivia import airports
from pytrivia import persona
def iniciar(usuario): #"Censo","Conectividad a internet","Aeropuertos","Ciudades"
    """A este modulo le llega el usuario, y con el lo que hace es
    verificar la dificultad que eligio, y con un match, vemos que debemos
    hacer en caso de elegir determinada tematica"""
    puntaje = {"Facil":0,"Medio":1.5,"Dificil":2}
    correctas = []
    cant = 0
    resp_usuario = []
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
            resp = resp_quest[0]
            quest = resp_quest[1]
            inc = resp_quest[2]
            for i in range(0,5,1):
               cant= dificultad(usuario,quest,i,resp,inc)
            aux = cant[0] * puntaje[dif]
        case "Ciudades":
            route = paths.cities_route
        
    if k:
        st.session_state.game_state["respuestas_usuario"] = resp_usuario.copy()
        st.session_state.game_state["respuestas_correctas"] = resp.copy()
        st.session_state.game_state["preguntas"] = quest.copy()
        st.session_state.game_state["state"] = "MOSTRAR_PUNTAJE"
        st.session_state.game_state["user"].cant = cant
        st.rerun()
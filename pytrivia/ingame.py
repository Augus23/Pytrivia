import streamlit as st
import paths
from pytrivia import preguntas_juego
from pytrivia import tematicas
from pytrivia import persona

def iniciar(usuario): #"Censo","Conectividad a internet","Aeropuertos","Ciudades"
    """A este modulo le llega el usuario, y con el lo que hace es
    verificar la dificultad que eligio, y con un match, vemos que debemos
    hacer en caso de elegir determinada tematica"""
    dif = usuario.dif
    resp_quest = []
    match usuario.tem:
        case "Lagos":
            route = paths.lakes_route
            columnas = ['Nombre','Ubicación','Superficie (km²)','Sup tamaño']   
            # resp_quest = tematicas.preguntaslagos(dif)
            resp_quest = tematicas.preguntas_generales(dif,route,columnas)
        case "Censo":
            route = paths.censo_route
            columnas = ['Jurisdicción'
                        ,'Total de población'
                        ,'Varones Total de población'
                        ,'Mujeres Total de población']
            # resp_quest = tematicas.preguntascenso(dif)
            resp_quest = tematicas.preguntas_generales(dif,route,columnas)
        case "Conectividad a internet":
            route = paths.conectivity_route
            columnas = ['Provincia','Localidad','4G','FIBRAOPTICA']
            # resp_quest = tematicas.preguntasconec(dif)
            resp_quest = tematicas.preguntas_generales(dif,route,columnas)
        case "Aeropuertos":
            route = paths.airports_route
            columnas = ['name','elevation_ft','municipality','elevation_name']
            # resp_quest = tematicas.preguntasair(dif)
            replace_columns = {
            'name':'Nombre', 'elevation_ft': 'Elevacion en pies', 
            'municipality': 'Municipalidad',
            'elevation_name':'Elevacion nombre'} 
            resp_quest = tematicas.preguntas_generales(dif,route,columnas,replace_columns)
        case "Ciudades":
            route = paths.cities_route
            columnas = ['city','admin_name','population','population_proper']
            # resp_quest = tematicas.preguntasciudades(dif)
            replace_columns = {
            'city':'Ciudad',
            'admin_name': 'Provincia', 
            'population': 'Poblacion en provincia',
            'population_proper':'Poblacion en ciudad'}
            resp_quest = tematicas.preguntas_generales(dif,route,columnas,replace_columns)
    st.session_state.game_state["respuestas_correctas"] = resp_quest[0]
    st.session_state.game_state["preguntas"] = resp_quest[1]
    if dif != 'Dificil':
        st.session_state.game_state["incorrectas"] = resp_quest[2]
    st.session_state.game_state["state"] = "EN_PROCESO"
    st.experimental_rerun()
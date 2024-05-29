import streamlit as st
import paths
import json
import csv
from pytrivia import persona as p
from pytrivia import ingame 
from pytrivia import dificultad
import datetime
import random
import string

st.markdown(
    """
    <style>
    .stApp {
        background-color: rgb(167, 143, 66);;
    }
    </style>
    """,
    unsafe_allow_html=True
)
#st.session_state.game_state["respuestas_usuario"] = resp_usuario.copy()
#st.session_state.game_state["respuestas_correctas"] = resp.copy()
#st.session_state.game_state["preguntas"] = quest.copy()
if "game_state" not in st.session_state:
    st.session_state["game_state"] = {
        "state": "NO_CREADO",
        "user": None,
        "respuestas_correctas": [],
        "preguntas": [],
        "incorrectas": [],
        "resp_usuario": [],
    }

if st.session_state.game_state["state"] == "NO_CREADO":
    with paths.file_route.open(mode='r') as f:
        data = json.load(f)
    usuarios = [usuario['Mail'] for usuario in data]

    st.header("Bienvenido al juego de Pytrivia") 

    usuario = st.selectbox("Usuario",usuarios,index=None,placeholder="Seleccione usuario")
    if usuario != None:
        opcion = st.selectbox("Temática",["Lagos","Censo","Conectividad a internet","Aeropuertos","Ciudades"],index=None,placeholder="Seleccione tematica")
        if opcion != None:
            dificultad = st.selectbox("Difucultad",["Facil","Medio","Dificil"],index=None,placeholder="Seleccione dificultad")   
            if dificultad != None:
                jugar = st.button("Jugar")
                if jugar:
                    jugador = p.Persona(opcion,usuario,datetime.datetime.now(),dificultad,0)
                    st.session_state.game_state["state"] = "NUEVO"
                    st.session_state.game_state["user"] = jugador
                    st.rerun()
    else: 
        st.page_link("pages/03Formulario_de_Registro.py", label="Nuevo usuario", icon="📁")

elif st.session_state.game_state["state"] == "NUEVO":
    ingame.iniciar(st.session_state.game_state["user"])
    
elif st.session_state.game_state["state"] == "EN_PROCESO":
    dificultad.juego(
        st.session_state.game_state["user"],
        st.session_state.game_state["preguntas"],
        st.session_state.game_state["respuestas_correctas"],
        st.session_state.game_state["incorrectas"]
    )
elif st.session_state.game_state["state"] == "MOSTRAR_PUNTAJE":
    st.write(f'Respuestas correctas: {st.session_state.game_state["respuestas_correctas"]}')
    st.write(st.session_state.game_state["resp_usuario"])
    st.write(st.session_state.game_state["user"])
    user = vars(st.session_state['game_state']['user']) # Me lo crea en diccionario para guardar en csv
    with paths.rank_route.open(mode="a",newline='') as file:  # Usar modo "a" para agregar al archivo
        writer = csv.DictWriter(file,fieldnames=user.keys())    
        # Escribir el encabezado si el archivo está vacío
        if file.tell() == 0:
            writer.writeheader()
        # Escribir los datos del usuario
        writer.writerow(user)
    jugar = st.button("Volver a jugar") #Cuando hago click me guarda el usuario por segunda vez
    ranking = st.button("Ver ranking")
    if jugar:
        st.session_state.game_state["state"] = "NUEVO"
        st.rerun()
    if ranking:
        del st.session_state["game_state"]
        st.switch_page("pages/03Formulario_de_Registro.py") # acomodar link
        



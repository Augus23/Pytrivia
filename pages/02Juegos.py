import streamlit as st
import paths
import json
import csv
from pytrivia import persona as p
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

if "game_state" not in st.session_state:
    st.session_state["game_state"] = {
        "state": "NO_CREADO",
        "user": None,
        "respuestas": [],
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
    with st.form("questions"):
        with st.container():
            st.write("**Pregunta1**")
            respuesta1 = st.radio("Respuesta1", [random.choice(string.ascii_letters) for _ in range(5)])
        with st.container():
            st.write("**Pregunta2**")
            respuesta2 = st.radio("Respuesta2", [random.choice(string.ascii_letters) for _ in range(5)])
        with st.container():
            st.write("**Pregunta3**")
            respuesta3 = st.radio("Respuesta3", [random.choice(string.ascii_letters) for _ in range(5)])
        with st.container():
            st.write("**Pregunta4**")
            respuesta4 = st.radio("Respuesta4", [random.choice(string.ascii_letters) for _ in range(5)])
        with st.container():
            st.write("**Pregunta5**")
            respuesta5 = st.radio("Respuesta5", [random.choice(string.ascii_letters) for _ in range(5)])
        confirmar = st.form_submit_button("Confirmar respuestas")
    if confirmar:
        st.session_state.game_state["respuestas"] = [respuesta1, respuesta2, respuesta3, respuesta4, respuesta5]
        st.session_state.game_state["state"] = "MOSTRAR_PUNTAJE"
        st.rerun()
elif st.session_state.game_state["state"] == "MOSTRAR_PUNTAJE":
    st.write(f'Respuestas correctas: {st.session_state.game_state["user"].cant}')
    st.write(st.session_state.game_state["respuestas"])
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
        



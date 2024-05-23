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
    }

if st.session_state.game_state["state"] == "NO_CREADO":
    with paths.file_route.open(mode='r') as f:
        data = json.load(f)
    usuarios =["Nuevo"]
    usuarios += [usuario['Mail'] for usuario in data]

    st.header("Bienvenido al juego de Pytrivia") 

    usuario = st.selectbox("Usuario",usuarios)
    if usuario != "Nuevo":
        opcion = st.selectbox("Temática",["-","Lagos","Censo","Conectividad a internet","Aeropuertos","Ciudades"])
        if opcion != "-":
            dificultad = st.selectbox("Difucultad",["-","Facil","Medio","Dificil"])   
            if dificultad != "-":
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
        st.radio("Pregunta1",[random.choice(string.ascii_letters) for _ in range(5)])
        st.radio("Pregunta2",[random.choice(string.ascii_letters) for _ in range(5)])
        st.radio("Pregunta3",[random.choice(string.ascii_letters) for _ in range(5)])
        st.radio("Pregunta4",[random.choice(string.ascii_letters) for _ in range(5)])
        st.radio("Pregunta5",[random.choice(string.ascii_letters) for _ in range(5)])
        respuesta = st.form_submit_button("Confirmar respuestas")
    if respuesta:
        st.session_state.game_state["state"] = "MOSTRAR_PUNTAJE"
        st.rerun()
elif st.session_state.game_state["state"] == "MOSTRAR_PUNTAJE":
    st.write("Mostrar todos los puntajes")
    user = vars(st.session_state['game_state']['user']) # Me lo crea en diccionario para guardar en csv
    with paths.rank_route.open(mode="a",newline='') as file:  # Usar modo "a" para agregar al archivo
        writer = csv.DictWriter(file,fieldnames=user.keys())    
        # Escribir el encabezado si el archivo está vacío
        if file.tell() == 0:
            writer.writeheader()
        # Escribir los datos del usuario
        writer.writerow(user)
    jugar = st.button("Volver a jugar") #Cuando hago click me lo crea por segunda vez
    st.page_link("pages/03Formulario_de_Registro.py",label="Ver ranking") # acomodar link y en los posible boton
    if jugar:
        st.session_state.game_state["state"] = "NUEVO"
        st.rerun()
        



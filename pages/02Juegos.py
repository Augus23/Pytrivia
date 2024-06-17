import streamlit as st
import paths
import json
import csv
from pytrivia import persona as p
from pytrivia import ingame 
from pytrivia import dificultad
import datetime
import pandas as pd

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
st.sidebar.markdown("### Seccion Juegos")
st.sidebar.markdown("""
   Bienvenido al juego. En dicha sección podras 
   participar de pytrivia, en el cual posees multiples
   temáticas para jugar. Junto con varias
   dificultades.
""")
if "game_state" not in st.session_state:
    st.session_state['game_state'] = {
        "state": "NO_CREADO",
        "user": None,
        "respuestas_correctas": [],
        "preguntas": [],
        "incorrectas": [],
        "resp_usuario": [],
        "saved": False,
    }

if st.session_state.game_state["state"] == "NO_CREADO":
    
    data = pd.read_json(paths.file_route)

    usuarios = data['Mail'].tolist()

    st.header("Bienvenido al juego de Pytrivia") 

    usuario = st.selectbox("Usuario",usuarios,index=None,placeholder="Seleccione usuario")
    if usuario != None:
        genero = data.loc[data['Mail'] == usuario, 'genero'].values
        opcion = st.selectbox("Temática",["Lagos","Censo","Conectividad a internet","Aeropuertos","Ciudades"],index=None,placeholder="Seleccione tematica")
        if opcion != None:
            dificultad = st.selectbox("Difucultad",["Facil","Medio","Dificil"],index=None,placeholder="Seleccione dificultad")   
            if dificultad != None:
                jugar = st.button("Jugar")
                if jugar:
                    jugador = p.Persona(opcion,usuario,datetime.datetime.now(),dificultad,0,0,genero[0])
                    st.session_state.game_state["state"] = "NUEVO"
                    st.session_state.game_state["user"] = jugador
                    st.experimental_rerun()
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
    if not st.session_state.game_state.get("saved", False):
        user = vars(st.session_state['game_state']['user']) # Me lo crea en diccionario para guardar en csv
        with paths.rank_route.open(mode="a",newline='') as file:  # Usar modo "a" para agregar al archivo
            writer = csv.DictWriter(file,fieldnames=user.keys())    
            # Escribir el encabezado si el archivo está vacío
            if file.tell() == 0:
                writer.writeheader()
            # Escribir los datos del usuario
            writer.writerow(user)
        st.session_state.game_state["saved"] = True
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("Volver a jugar",args=(50,50)):
            st.session_state.game_state["state"] = "NUEVO"
            st.session_state.game_state["saved"] = False
            st.experimental_rerun()
    with col2:
        if st.button("Ver ranking"):
            st.switch_page("pages/04Ranking.py")
    with col3:
        if st.button("Cerrar Sesión"):
            del st.session_state['game_state']
            st.experimental_rerun()
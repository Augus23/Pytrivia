import streamlit as st
import random
import string

def juego(usuario,pregunta,respuestas,incorrectas):
    """Este modulo se encargaria del juego, dependiendo de la dificultad
    elegida, se podría usar para todos los temas. Recibe como parametros:
    el usuario,la pregunta, el nro de la pregunta, una lista de las respuestas
    de las 5 preguntas y las 5 posibilidades para la dif facil, que son incorrectas"""
    resp_usuario = [None] * 5
    respondidas = [False]*5
    correctas = []
    cant = 0
    cant_incorrectas = 0
    i = 0
    if usuario.dif == "Facil": 
        with st.form("Inicia el juego!"):
            st.write(f"Pregunta nro {i + 1}") # Muestra la pregunta y unas "Pistas"
            st.write("Pistas:")
            for key,value in pregunta[i].items():
                st.write(key,value)
            respuesta = st.radio( # Muesta las opciones posibles
                f"Respuesta {i + 1}",
                [incorrectas[i][0],respuestas[i]],
                index=None,
                key=f"pregunta_{i}"
            )
            resp_usuario[i] = respuesta # Guarda la respuesta del usuario
            i+=1
            submit_button = st.form_submit_button("Enviar")
    elif usuario.dif == "Medio": 
        st.write(f"{pregunta[0]}, ______ ,{pregunta[2]},_____")
    if submit_button: # Si el boton da true retorna y sigue el programa
        st.session_state.game_state['resp_usuario'] = resp_usuario.copy()
        st.session_state.game_state["user"].cant = cant
        return [cant, cant_incorrectas]
        
   
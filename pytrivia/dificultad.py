import streamlit as st
import random

def enviar_boton(cant):
    """Este modulo se encarga de cargar la cantidad de respuestas 
    correctas por el usuario y el puntaje segun su dificultad.
    Ademas actualiza el session state con la informacion antes dicha
    y hace un experimental_rerun para dirigirnos a otro estado del juego"""

    puntaje = {"Facil":1,"Medio":1.5,"Dificil":2}
    dif = st.session_state.game_state["user"].dif
    st.session_state.game_state["user"].cant = cant
    st.session_state.game_state["user"].puntaje = cant * puntaje[dif]
    st.session_state.game_state["state"] = "MOSTRAR_PUNTAJE"
    st.experimental_rerun()
    
def juego(usuario,pregunta,respuestas,incorrectas):
    """Este modulo se encargaria del juego, dependiendo de la dificultad
    elegida, se podría usar para todos los temas. Recibe como parametros:
    el usuario,la pregunta, el nro de la pregunta, una lista de las respuestas
    de las 5 preguntas y las 5 posibilidades para la dif facil, que son incorrectas"""
    
    cant = 0
    if usuario.dif == "Facil": 
        if 'opciones_mezcladas' not in st.session_state:
            st.session_state.opciones_mezcladas = []
        with st.form("Inicia el juego!"):
            for i in range(5):
                st.subheader(f"Pregunta nro {i + 1}") # Muestra la pregunta y unas "Pistas"
                st.write("Pistas:")
                st.write(pregunta[i])
                # Verifica si las opciones ya están almacenadas en el estado de la sesión
                if len(st.session_state.opciones_mezcladas) < 5:
                    opciones = [respuestas[i]]
                    opciones.extend(incorrectas[i])
                    random.shuffle(opciones)
                    st.session_state.opciones_mezcladas.append(opciones)
                else:
                    opciones = st.session_state.opciones_mezcladas[i]
                resp_usuario = st.radio( # Muesta las opciones posibles
                    f"Respuesta {i + 1}",
                    opciones,
                    index=None,
                    key=f"pregunta_{i}"
                )
                # Almacena la respuesta del usuario
                if len(st.session_state.game_state['resp_usuario']) < 5:
                    st.session_state.game_state['resp_usuario'].append(resp_usuario)
                else:
                    st.session_state.game_state['resp_usuario'][i] = resp_usuario
            submit_button = st.form_submit_button("Enviar")
        if submit_button:
            cant = sum(1 for i in range(5) if st.session_state.game_state['resp_usuario'][i] == respuestas[i])
            st.session_state['opciones_mezcladas'] = []
            enviar_boton(cant)
    elif usuario.dif == "Medio": 
        with st.form("Inicia el juego!"):
            for i in range(5):
                st.subheader(f"Pregunta nro {i + 1}") # Muestra la pregunta y unas "Pistas"
                st.write("Pistas:")
                st.write(pregunta[i])
                st.write(incorrectas[i])
                resp_usuario = st.text_input("Respuesta",key=f"pregunta_{i}")
                if len(st.session_state.game_state['resp_usuario']) < 5:
                    st.session_state.game_state['resp_usuario'].append(resp_usuario)
                else:
                    st.session_state.game_state['resp_usuario'][i] = resp_usuario
            submit_button = st.form_submit_button("Enviar")
        if submit_button:
            cant = sum(
                    1
                    for i in range(5)
                    if (
                    evaluar(st.session_state.game_state['resp_usuario'][i],respuestas[i])
                ) or (no_numeros(st.session_state.game_state['resp_usuario'][i],respuestas[i]))
            )
            enviar_boton(cant)
    else:
        with st.form("Inicia el juego!"):
            for i in range(5):
                st.subheader(f"Pregunta nro {i + 1}") # Muestra la pregunta y unas "Pistas"
                st.write("Pistas:")
                st.write(pregunta[i])
                resp_usuario = st.text_input("Respuesta",key=f"pregunta_{i}")
                if len(st.session_state.game_state['resp_usuario']) < 5:
                    st.session_state.game_state['resp_usuario'].append(resp_usuario)
                else:
                    st.session_state.game_state['resp_usuario'][i] = resp_usuario
            submit_button = st.form_submit_button("Enviar")
        if submit_button:
            cant = sum(
                    1
                    for i in range(5)
                        if (
                        evaluar(st.session_state.game_state['resp_usuario'][i],respuestas[i])
                ) or (no_numeros(st.session_state.game_state['resp_usuario'][i],respuestas[i]))
                        )
            enviar_boton(cant)

def mensajeCorrecto(respuesta):
     """Esta funcion devuelve un mensaje con un fondo verde.
     Se utiliza mas que nada para mostrar las respuestas correctas"""
     mensaje =f"""
        <div style="background-color: green; padding: 5px; border-radius: 5px;">
        <p style="color: white;">{respuesta}</p>
        </div>
        """
     return mensaje

def mensajeIncorrecto(incorrecta):
    """Esta funcion devuelve un mensaje con un fondo rojo.
    Se utiliza mas que nada para mostrar las respuestas incorrectas"""
    mensaje =f"""
        <div style="background-color: red; padding: 5px; border-radius: 5px;">
        <p style="color: white;">{incorrecta}</p>
        </div>
        """
    return mensaje

def es_flotante(cadena):
    """Este modulo comprueba si el parametro recibido,
    es un numero flotante o no. Si lo es, devuelve true, si no
    false."""
    try:
        float(cadena)
        return True
    except ValueError:
        return False
    
def evaluar(respuestas,resp_usuario):
    """Evalua si los parametros recibidos no son cadenas de caracteres
    Para poder convertirlos a numeros flotantes y comprobar si son
    iguales."""
    return( es_flotante(respuestas) and es_flotante(resp_usuario) 
           and float(respuestas) == float(resp_usuario))

def no_numeros(respuestas,resp_usuario):
    """Evalua si los parametros recibidos no son numeros flotantes
    y si son iguales."""
    return(not es_flotante(resp_usuario) and not es_flotante(respuestas)
           and respuestas.strip().upper() == resp_usuario.strip().upper())
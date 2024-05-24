import streamlit as st
import random
import string

def juego(usuario,pregunta,respuestas,incorrectas):
    """Este modulo se encargaria del juego, dependiendo de la dificultad
    elegida, se podría usar para todos los temas. Recibe como parametros:
    el usuario,la pregunta, el nro de la pregunta, una lista de las respuestas
    de las 5 preguntas y las 5 posibilidades para la dif facil, que son incorrectas"""
    if "resp_usuario" not in st.session_state.game_state:
        st.session_state.game_state['resp_usuario'] = [None] * 5
    resp_usuario = st.session_state.game_state['resp_usuario']
    respondidas = [False]*5
    correctas = []
    cant = 0
    cant_incorrectas = 0

    if usuario.dif == "Facil":
        with st.form("Inicia el juego!"):
            todas_respondidas = False
            while not todas_respondidas:
                for i, pregunta_actual in enumerate(pregunta):
                    pregunta_respondida = respondidas[i]
                    # Si la pregunta no ha sido respondida, permitir al usuario responderla
                    if not pregunta_respondida:
                        st.write(f"Pregunta nro {i + 1}")
                        st.write("Pistas:")
                        for key, value in pregunta_actual.items():
                            st.write(value)
                        respuesta = st.radio(
                            f"Respuesta {i + 1}",
                            [incorrectas[i], respuestas[i]],
                            index=None,
                            key=f"pregunta_{i}"
                        )
                        respondidas[i] = True
                    resp_usuario[i] = respuesta
                todas_respondidas = all(elemento is not None for elemento in resp_usuario)
                cant+=1
                if cant == 1:
                    submit_button = st.form_submit_button("Enviar")
        if todas_respondidas and submit_button:
            st.success("Todos los campos han sido completados correctamente.")
            st.write("Respuestas del usuario:", resp_usuario)
    elif usuario.dif == "Medio":
        st.write(f"{pregunta[0]}, ______ ,{pregunta[2]},_____")
    st.session_state.game_state["state"] = "MOSTRAR_PUNTAJE"
    st.session_state.game_state['resp_usuario'] = resp_usuario.copy()
    st.session_state.game_state["user"].cant = cant
    return [cant, cant_incorrectas]
   
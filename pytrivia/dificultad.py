import streamlit as st
import random
import string

def juego(usuario,pregunta,i,respuestas,incorrectas):
    """Este modulo se encargaria del juego, dependiendo de la dificultad
    elegida, se podría usar para todos los temas. Recibe como parametros:
    el usuario,la pregunta, el nro de la pregunta, una lista de las respuestas
    de las 5 preguntas y las 5 posibilidades para la dif facil, que son incorrectas"""
    resp_usuario = []
    correctas = []
    cant = 0
    if usuario.dif == "Facil":
        print(pregunta)
        respuesta1 = st.radio("Respuesta1",[incorrectas[i],respuestas[i]],index=None)
        resp_usuario.append(respuestas)
        if respuesta1 in respuestas:
            correctas.append[pregunta]
            cant +=1
    elif usuario.dif == "Medio":
        print(f"{pregunta[0]}, ______ ,{pregunta[2]},_____")
    return respuesta1
  
   
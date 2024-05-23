import streamlit as st
import random
import string

def juego(usuario,pistas,i,respuestas,incorrectas):
    if usuario.dificultad == "Facil":
        print(pistas)
        with st.form():
            st.write(f"**Pregunta{i}**")
            respuesta1 = st.radio("Respuesta1",[incorrectas[i],respuestas[i]])
    elif usuario.dificultad == "Medio":
        print(f"{pistas[0]}, ______ ,{pistas[2]},_____")
    
  
   
import streamlit as st
import json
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
st.header("Bienvenido al juego de Pytrivia")
st.subheader("Seleccione su usuario")
usuario = st.selectbox("Usuario",["Nuevo","Dos","Uno"])
if usuario != "Nuevo":
    opcion = st.selectbox("Temática",["1-Lagos","2-Censo","3-Conectividad a internet","4-Aeropuertos","5-Ciudades"],placeholder="lagos")
else: 
    st.page_link("pages/03Formulario_de_Registro.py", label="Nuevo usuario", icon="📁")
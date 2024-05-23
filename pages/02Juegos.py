import streamlit as st
import paths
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

with paths.file_route.open(mode='r') as f:
    data = json.load(f)
usuarios =["Nuevo"]
usuarios += [usuario['Mail'] for usuario in data]

st.header("Bienvenido al juego de Pytrivia")
st.subheader("Seleccione su usuario")
usuario = st.selectbox("Usuario",usuarios)
if usuario != "Nuevo":
    opcion = st.selectbox("Temática",["-","Lagos","Censo","Conectividad a internet","Aeropuertos","Ciudades"])
    if opcion != "-":
        dificultad = st.selectbox("Difucultad",["-","Facil","Medio","Dificil"])
else: 
    st.page_link("pages/03Formulario_de_Registro.py", label="Nuevo usuario", icon="📁")
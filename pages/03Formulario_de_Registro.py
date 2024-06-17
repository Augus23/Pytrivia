import streamlit as st
import json
from datetime import datetime
import os
import paths
from pytrivia import verificacion
st.markdown(
    """
    <style>
    .stApp {
        background-color: #3B5284;
        color: white;
    }
     .stMarkdown p {
        color: white;
    }
    div.stButton > button {
        color: white ;
        background-color: #007BFF !important;  /* Cambia el color del fondo del botón */
        border-color: #007BFF !important;      /* Cambia el color del borde del botón */
    }
    </style>
    """,
    unsafe_allow_html=True
)
st.sidebar.markdown("### Seccion Formulario de Registro")
st.sidebar.markdown("- Todos los campos son obligatorios.")
st.sidebar.markdown("""- Tu información personal será utilizada 
                    únicamente con fines relacionados con nuestro servicio 
                    y no será compartida con terceros sin tu consentimiento.""")
st.header("Registro")
with st.form("formulario:"):
    usuario = st.text_input('Nombre de Usuario',placeholder="Nombre de usuario")
    nombre = st.text_input('Nombre Completo',placeholder="Nombre completo")
    mail = st.text_input('Mail',placeholder="FrancoP@yahoo.com")
    date = st.date_input("Ingrese fecha de nacimiento",min_value=datetime(1900,1,1), max_value=datetime.today())
    genero = st.selectbox("Genero", ["Masculino","Femenino","No binario","Otros"])
    button = st.form_submit_button("Enviar")

if button:
    Resultado = verificacion.verificar_datos(nombre,usuario,mail)
    if Resultado[0]:
        Person = {}
        Person['Usuario'] = usuario
        Person['Nombre'] = nombre
        Person['Mail'] = mail
        Person['date'] = str(date)
        Person['genero'] = genero
        try:
            form = open(paths.file_route)
        except FileNotFoundError:
            with paths.file_route.open(mode="w") as form:
                Personas = []
                Personas.append(Person)
                json.dump(Personas,form,indent=4)
        else:
            datos = list(json.load(form))
            i = -1
            for Per in range(len(datos)):
                if Person['Mail'] == datos[Per]['Mail']:
                    i = Per
                    break
            form.close()
            if i == -1:
                with paths.file_route.open(mode="w")as form:
                    datos.append(Person)
                    json.dump(datos,form,indent=4)
            else:
                with paths.file_route.open(mode="w")as form:
                    Per = datos[i]
                    Per['Nombre'] = Person['Nombre']
                    Per['Usuario'] = Person['Usuario']
                    Per['date'] = Person['date']
                    Per['genero'] = Person['genero']
                    datos[i] = Per
                    json.dump(datos,form,indent=4)
    if(Resultado[0]):
        st.markdown(f''':green[{Resultado[1]}]''')
    else:
        st.markdown(f''':red[{Resultado[1]}]''')


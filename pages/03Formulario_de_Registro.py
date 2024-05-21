import streamlit as st
import json
from datetime import datetime
import os
import paths
from pytrivia import verificacion
st.header("Registro")
usuario = st.text_input('Nombre de Usuario',placeholder="Tunombre")
Nombre = st.text_input('Nombre Completo',placeholder="Juan Pedro")
Mail = st.text_input('Mail',placeholder="FrancoP@yahoo.com")
date = st.date_input("Ingrese una fecha",min_value=datetime(1900,1,1), max_value=datetime(2024,3,5))
genero = st.selectbox("Genero", ["Masculino","Femenino","No binario","Otros"])
button = st.button("Enviar")
if button:
    mens = verificacion.verificar_datos(Nombre,usuario,Mail)
    if mens == "Se ha registrado de forma correcta":
        Person = {}
        Person['Usuario'] = usuario
        Person['Nombre'] = Nombre
        Person['Mail'] = Mail
        Person['date'] = str(date)
        Person['genero'] = genero
        if os.path.getsize(paths.file_route) > 0:
            with paths.file_route.open(mode="r") as form:
                datos = list(json.load(form))
                i = -1
                for Per in range(len(datos)):
                    if Person['Mail'] == datos[Per]['Mail']:
                        i = Per
                        break
            if i == -1:
                with paths.file_route.open(mode="w")as form:
                    datos.append(Person)
                    json.dump(datos,form,indent=4)
            else:
                Per = datos[i]
                Per['Nombre'] = Person['Nombre']
                Per['Usuario'] = Person['Usuario']
                Per['date'] = Person['date']
                Per['genero'] = Person['genero']
                datos[i] = Per
                with paths.file_route.open(mode="w")as form:
                    json.dump(datos,form,indent=4)
        else:
            with paths.file_route.open(mode="w") as form:
                Personas = []
                Personas.append(Person)
                json.dump(Personas,form,indent=4)
    st.write(mens)


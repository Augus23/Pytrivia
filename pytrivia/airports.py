import pandas as pd
from pathlib import Path
import random
def preguntasair(dificultad):
    """Se encarga de generar las preguntas para la tematica airports
    y devuelve una tupla con las respuestas, las preguntas y las respuestas 
    que son incorrectas(En el caso de elegir dificultad facil)"""
    route =  Path('datasets_modificados') / "ar-airports.csv"
    df_airports = pd.read_csv(route)
    df_reduced_var = df_airports[['name','elevation_ft','municipality','elevation_name']]
    preguntas= []
    filas_repetidas = []
    respuestas = []
    incorrectas = []
    filasycolu = df_reduced_var.shape
    for i in range(0,5,1):
        pregunta = {}
        colu = random.choice(range(filasycolu[1]))
        row = random.choice(range(filasycolu[0]))
        while row in filas_repetidas:
            row = random.choice(range(filasycolu[0]))
        filas_repetidas.append(row)
        pregunta['name'] = df_reduced_var.iloc[row,0]
        pregunta['elevation_ft'] = df_reduced_var.iloc[row,1]
        pregunta['municipality'] = df_reduced_var.iloc[row,2]
        pregunta['elevation_name'] = df_reduced_var.iloc[row,3]
        keys = list(pregunta.keys())
        respuestas.append(pregunta[keys[colu]])
        pregunta[keys[colu]] = ""
        preguntas.append(pregunta)
        if dificultad == "Facil":
            for i in range(0,2,1):
                row = random.choice(range(filasycolu[0]))
                while row in filas_repetidas:
                    row = random.choice(range(filasycolu[0]))
                filas_repetidas.append(row)
                incorrectas.append(df_reduced_var.iloc[row,colu])
    return [respuestas,preguntas,incorrectas]

preguntasair("Facil")   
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
        while row in filas_repetidas: # Me aseguro de no quedarme con una cosa random
            row = random.choice(range(filasycolu[0]))
        filas_repetidas.append(row)  
        pregunta = df_reduced_var.iloc[row]
        keys = list(pregunta.keys()) # Me quedo con las claves del mi diccionario pregunta
        respuestas.append(pregunta[keys[colu]]) # Lo agrego a mi lista resp correctas
        pregunta[keys[colu]] = "" # Marco como vacía la correcta para no mostrarla accediendo con la columna correspondiendte
        preguntas.append(pregunta)
        if dificultad == "Facil":
            for j in range(0,2,1): # Si la dif es facil selecciono preguntas para acompañar a la original y que el usuario seleccione
                aux = []
                row = random.choice(range(filasycolu[0]))
                while row in filas_repetidas:
                    row = random.choice(range(filasycolu[0]))
                filas_repetidas.append(row)
                aux.append(df_reduced_var.iloc[row,colu])
            incorrectas.append(aux)
    return [respuestas,preguntas,incorrectas] # Devuelvo una lista con las respuestas de las 5 preguntas, las 5 preg y una lista de incorrectas
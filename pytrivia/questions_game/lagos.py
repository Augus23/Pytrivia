import pandas as pd
from pathlib import Path
import random
def quest_lake(dificultad):
    """Se encarga de generar las preguntas para los lagos, recibiendo la 
    dificultad por parametro para ver que hacer a la hora de generar
    posibles respuestas que no son correctas, o no. Depende del valor 
    ingresado"""
    route =  Path('datasets_modificados') / "lagos_arg.csv"
    df_lakes = pd.read_csv(route)
    df_reduced_var = df_lakes[['Nombre','Ubicación','Superficie (km²)','Sup tamaño']].copy()
    df_reduced_var = df_reduced_var.dropna()
    preguntas= []
    filas_repetidas = []
    respuestas = []
    incorrectas = []
    filasycolu = df_reduced_var.shape
    return [respuestas,preguntas,incorrectas]
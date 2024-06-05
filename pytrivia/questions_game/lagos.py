import pandas as pd
from pathlib import Path
import random
import paths
import gen_quest
def quest_lake(dificultad):
    """Se encarga de generar las preguntas para los lagos, recibiendo la 
    dificultad por parametro para ver que hacer a la hora de generar
    posibles respuestas que no son correctas, o no. Depende del valor 
    ingresado"""
    route =  paths.lakes_route
    df_lakes = pd.read_csv(route)
    df_reduced_var = df_lakes[['Nombre','Ubicación','Superficie (km²)','Sup tamaño']].copy()
    df_reduced_var = df_reduced_var.dropna()
    preg_resp,colu_rep = gen_quest.generate(df_reduced_var)
    return preg_resp
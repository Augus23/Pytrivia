import pandas as pd
from pathlib import Path
import random
from pytrivia import gen_quest
import paths 
def preguntasair(dificultad):
    """Se encarga de generar las preguntas para la tematica airports
    y devuelve una tupla con las respuestas, las preguntas y las respuestas 
    que son incorrectas(En el caso de elegir dificultad facil)"""
    route = paths.airports_route
    df_airports = pd.read_csv(route)
    df_reduced_var = df_airports[['name','elevation_ft','municipality','elevation_name']].copy()
    df_reduced_var = df_reduced_var.dropna() # Me desago de las filas con valores Nulos
    replace_columns = {
        'name':'Nombre', 'elevation_ft': 'Elevacion en pies', 
        'municipality': 'Municipalidad',
        'elevation_name':'Elevacion nombre'} # Cambio los nombres de las columnas
    df_reduced_var.rename(columns=replace_columns,inplace=True) # Con implace true para que se vea reflejado el cambio
    preg_resp,colu_rep = gen_quest.generate(df_reduced_var)
    match dificultad:
        case 'Facil':
            inco = []
            for i in range(5):
                nombre_columna = df_reduced_var.columns[colu_rep[0][i]]
                iteraciones = df_reduced_var[nombre_columna].nunique()
                iteraciones = iteraciones - 1
                if(iteraciones < 2):
                    incorrectas = gen_quest.gen_facil(df_reduced_var,preg_resp[0],colu_rep[1],colu_rep[0][i],iteraciones)
                else:
                    incorrectas = gen_quest.gen_facil(df_reduced_var,preg_resp[0],colu_rep[1],colu_rep[0][i],2)
                inco.append(incorrectas)
            preg_resp.append(inco)
        case 'Medio':
            pistas = []
            for resp in preg_resp[0]:
                pistas.append(gen_quest.gen_medium(resp))
            preg_resp.append(pistas)
    return preg_resp # Devuelvo una lista con las respuestas de las 5 preguntas y las 5 preg.
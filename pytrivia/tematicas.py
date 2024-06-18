import paths
import pandas as pd
from pytrivia import gen_quest

def generarpregs(dificultad,preg_resp,colu_rep,df_reduced_var):
    """Este modulo se encarga de generar para cada tipo de dificultad
    sus determinadas 'Opciones' o sus pistas, recibe por parametro
    la dificultad, las preguntas junto con las respuestas, el 
    dataframe, y a su vez, las columnas usadas para las preguntas"""
    match dificultad:
        case 'Facil':
            inco = []
            for i in range(5):
                if preg_resp[0][i] == 'SI':
                    incorrectas = ['NO']
                elif preg_resp[0][i] == 'NO':
                    incorrectas = ['SI']
                else:
                    incorrectas = gen_quest.gen_facil(df_reduced_var,
                                                      preg_resp[0],
                                                      colu_rep[1],
                                                      colu_rep[0][i],2)
                inco.append(incorrectas)
            preg_resp.append(inco)
        case 'Medio':
            pistas = []
            for resp in preg_resp[0]:
                pistas.append(gen_quest.gen_medium(resp))
            preg_resp.append(pistas)

def preguntas_generales(dificultad,route,mask:list,reemplazo = None):
    """Se encarga de generar las preguntas para cualquier Dataset.
    Por parametro recibe la ruta del dataset, las columnas a 
    utilizar, y en cualquier caso, los nombres que se quieren
    reemplazar de las columnas"""
    
    preg_resp= []
    colu_rep = []
    df_general = pd.read_csv(route)
    df_reduced_var = df_general[mask].copy()
    df_reduced_var = df_reduced_var.dropna() # Me desago de las filas con valores Nulos
    if reemplazo is not None: # Cambio los nombres de las columnas
        df_reduced_var.rename(columns=reemplazo,inplace=True)
    preg_resp,colu_rep = gen_quest.generate(df_reduced_var)
    generarpregs(dificultad,preg_resp,colu_rep,df_reduced_var)
    return preg_resp # Devuelvo una lista con las respuestas de las 5 preguntas y las 5 preg.
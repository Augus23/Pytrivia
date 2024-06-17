import paths
import pandas as pd
from pytrivia import gen_quest

def generarpregs(dificultad,preg_resp,colu_rep,df_reduced_var):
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
    

def preguntaslagos(dificultad):
    """Se encarga de generar las preguntas para los lagos, recibiendo la 
    dificultad por parametro para ver que hacer a la hora de generar
    posibles respuestas que no son correctas, o no. Depende del valor 
    ingresado"""
    route = paths.lakes_route
    df_lagos = pd.read_csv(route)
    df_reduced_var = df_lagos[['Nombre','Ubicación','Profundidad máxima (m)','Profundidad media (m)']].copy()
    df_reduced_var = df_reduced_var.dropna() # Me desago de las filas con valores Nulos
    preg_resp,colu_rep = gen_quest.generate(df_reduced_var)
    generarpregs(dificultad,preg_resp,colu_rep,df_reduced_var)
    return preg_resp # Devuelvo una lista con las respuestas de las 5 preguntas y las 5 preg.

def preguntascenso(dificultad):
    route = paths.censo_route
    df_censo = pd.read_csv(route)
    df_reduced_var = df_censo[['Jurisdicción','Total de población','Varones Total de población','Mujeres Total de población']].copy()
    df_reduced_var = df_reduced_var.dropna() # Me desago de las filas con valores Nulos
    preg_resp,colu_rep = gen_quest.generate(df_reduced_var)
    generarpregs(dificultad,preg_resp,colu_rep,df_reduced_var)
    return preg_resp # Devuelvo una lista con las respuestas de las 5 preguntas y las 5 preg.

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
    generarpregs(dificultad,preg_resp,colu_rep,df_reduced_var)
    return preg_resp

def preguntasconec(dificultad):
    route = paths.conectivity_route
    df_conec = pd.read_csv(route)
    df_reduced_var = df_conec[['Provincia','Localidad','4G','FIBRAOPTICA']].copy()
    df_reduced_var = df_reduced_var.dropna() # Me desago de las filas con valores Nulos
    preg_resp,colu_rep = gen_quest.generate(df_reduced_var)
    generarpregs(dificultad,preg_resp,colu_rep,df_reduced_var)
    return preg_resp # Devuelvo una lista con las respuestas de las 5 preguntas y las 5 preg.

def preguntasciudades(dificultad):
    route = paths.cities_route
    df_ciudades = pd.read_csv(route)
    df_reduced_var = df_ciudades[['city','admin_name','population','population_proper']].copy()
    df_reduced_var = df_reduced_var.dropna() # Me desago de las filas con valores Nulos
    replace_columns = {
        'city':'Ciudad',
        'admin_name': 'Provincia', 
        'population': 'Poblacion en provincia',
        'population_proper':'Poblacion en ciudad'} # Cambio los nombres de las columnas
    df_reduced_var.rename(columns=replace_columns,inplace=True) # Con implace true para que se vea reflejado el cambio
    preg_resp,colu_rep = gen_quest.generate(df_reduced_var)
    generarpregs(dificultad,preg_resp,colu_rep,df_reduced_var)
    return preg_resp # Devuelvo una lista con las respuestas de las 5 preguntas y las 5 preg.

def preguntas_generales(dificultad,route,mask:list,reemplazo = None):
    """Se encarga de generar las preguntas para cualquier Dataset.
    Por parametro recibe la ruta del dataset, las columnas a 
    utilizar, y en cualquier caso, los nombres que se quieren
    reemplazar de las columnas"""
    
    df_general = pd.read_csv(route)
    df_reduced_var = df_general[mask].copy()
    df_reduced_var = df_reduced_var.dropna() # Me desago de las filas con valores Nulos
    if reemplazo is not None: # Cambio los nombres de las columnas
        df_reduced_var.rename(columns=reemplazo,inplace=True)
    
    preg_resp,colu_rep = gen_quest.generate(df_reduced_var)
    generarpregs(dificultad,preg_resp,colu_rep,df_reduced_var)
    return preg_resp # Devuelvo una lista con las respuestas de las 5 preguntas y las 5 preg.
import pandas as pd
import paths
import streamlit as st
from datetime import datetime
import plotly.graph_objects as go
import plotly.express as px
import matplotlib.pyplot as plt

df_ranking = pd.read_csv(paths.rank_route) 

# Inciso 1
def ejercicio1():
    """Esta funcion crea un grafico de torta de la cantidad 
    de jugadores por genero"""

    # se agrupa por genero la cantidad de jugadores
    df_reduced_torta = df_ranking.groupby('gen')['_email'].nunique()

    # las etiquetas van a ser los generos 
    labels = df_reduced_torta.index
    # los valores la cantidad de jugadores
    values = df_reduced_torta.values

    # se crea la torta
    grafico_torta = go.Figure(data=[go.Pie(labels=labels,values=values,
                                       hole=0.4,hoverinfo='all')])

    # personalizacion de la torta
    grafico_torta.update_layout(
            title='',
            title_font=dict(size=20),
            title_x=0.5,
            width=700,
            height=600,
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(size=14)
            )

    # para cambiar los colores
    colores = ['gold', 'mediumturquoise', 'darkorange']
    grafico_torta.update_traces( marker=dict(colors=colores),
            textposition='inside')

    return grafico_torta

# Inciso 2

def ejercicio2():
    """Esta funcion crea un grafico de torta del porcentaje de partidas que 
    superan la media de puntuacion"""
    # Calculamos el porcentaje del puntaje
    promedio = df_ranking['puntaje'].mean()

    mayores = 0
    menores = 0

    # Calculamos la cantidad de puntajes sobre o debajo del promedio
    for index,row in df_ranking.iterrows():
        if float(row['puntaje']) > promedio:
            mayores += 1
        elif float(row['puntaje']) < promedio:
            menores += 1


    labels = ['Mayores al promedio' , 'Menores al promedio']
    values = [mayores, menores]

    # Creamos la figura
    grafico_torta = go.Figure(data=[go.Pie(labels=labels, values=values, hole=0.4,
                                    hoverinfo= 'all')] )

    # Personalización de la figura
    grafico_torta.update_layout(
        title='',
        title_font=dict(size=20),
        title_x=0.5,  # Centrar el título horizontalmente
        width=700,
        height=600,
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(size=14)
        )

    # cambio de colores de la figura
    colors = ['blueviolet', 'violetred', 'blue']
    grafico_torta.update_traces(
        marker=dict(colors=colors),
        textposition='inside'
    )

    return grafico_torta

# Inciso 3

def ejercicio3():
    """Esta funcion crea un grafico de barras de la cantidad de partidas
    de cada dia de la semana"""
    df_reduced_barra = pd.DataFrame({'fecha':[],
                                 'Dia de la semana':[]}) #Creo df con las columnas fecha y dia de semana

    df_reduced_barra['fecha'] = pd.to_datetime(df_ranking['date']) #Paso los datos del ranking
    df_reduced_barra['Dia de la semana'] = df_reduced_barra['fecha'].dt.day_name() #Convierto a dia

    partidas_por_dia = df_reduced_barra['Dia de la semana'].value_counts().reindex(
        ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    )

    #  Crear el gráfico de barras
    fig = px.bar(partidas_por_dia, x=partidas_por_dia.index, y=partidas_por_dia.values,
                 labels={'x': 'Día de la semana', 'y': 'Cantidad de partidas'},
                 title='')
    
    return fig

# Inciso 4

def ejercicio4():
    """Esta funcion pide al usuario dos fechas e imprime en pantalla
    el promedio mensual de preguntas acertadas entre las fechas seleccionadas 
    por el usuario"""

    # Pedimos al usuario que ingrese el rango de fechas que desea
    fechamin = st.date_input('fecha inferior',
                             min_value=datetime(1900,1,1), max_value=datetime.today())
    fechamax = st.date_input('fecha superior',
                             min_value=datetime(1900,1,1), max_value=datetime.today())

    # Calculamos la diferencia de meses 
    meses = (fechamax.month - fechamin.month)

    # Me quedo con las fechas dentro del rango seleccionado por el usuario
    fechas = df_ranking[(df_ranking.date > str(fechamin)) & (df_ranking.date < str(fechamax))]

    # Calculo el promedio mensual
    prom_mensual= fechas['cant'].sum() / meses if meses != 0 else 0 

    return prom_mensual

# Inciso 5

def ejercicio5():
    """Esta funcion devuelve un dataframe con el top 10 de usuarios
    con mayor cantidad de puntos acumulados entre 2 fechas ingresadas
    por el usuario"""

    # Pedimos al usuario que ingrese el rango de fechas que desea
    fechamin = st.date_input('fecha inferior ',
                             min_value=datetime(1900,1,1), max_value=datetime.today())
    fechamax = st.date_input('fecha superior ',
                             min_value=datetime(1900,1,1), max_value=datetime.today())

    # Me quedo con las fechas dentro del rango seleccionado por el usuario
    fechas = df_ranking[(df_ranking.date > str(fechamin)) & (df_ranking.date < str(fechamax))]

    # Agrupamos por mail y sumamos la cantidad de apariciones
    df_usuarios = fechas.groupby('_email')['cant'].sum()

    return df_usuarios

# Inciso 6

def ejercicio6():
    """Esta funcion retorna un datraframe en el cual estan ordenados
    por dificultad las tematicas, teniendo en cuanta la cantidad de
    respuestas incorrectas"""
    
    # Calculamos la cantidad de incorrectas
    def calcular(valor):
        incorrectas = 5 - valor
        return incorrectas 

    df_tematicas = df_ranking.copy()

    # Aplicamos la función 
    df_tematicas['Incorrectas'] = df_tematicas['cant'].apply(calcular)

    # Agrupamos las tematicas por cantidad de incorrectas y las sumamos
    df_reducido = df_tematicas.groupby('tem')['Incorrectas'].sum()

    return df_reducido

# Inciso 7

def ejercicio7():
    """Se queda con los mails del ranking, deja que el usuario los 
    seleccione. Y muestra en un grafico la evolucion de sus puntajes
    a lo largo de sus partidas para compararlos"""
    data = df_ranking._email.unique()
    usuarios = data.tolist()
    usuario1 = st.selectbox("Usuario",usuarios,index=None,
                            placeholder="Seleccione el primer usuario")
    if usuario1 != None:
        usuarios.remove(usuario1)
        usuario2 = st.selectbox("Usuario",usuarios,index=None
                                ,placeholder="Seleccione el siguiente")
        if usuario2 != None:
            data = pd.read_csv(paths.rank_route)
            df_usuario1 = data.loc[data['_email'] == usuario1, ['puntaje']].reset_index(drop=True)
            df_usuario2 = data.loc[data['_email'] == usuario2, ['puntaje']].reset_index(drop=True)
            df_usuario1.index = df_usuario1.index + 1
            df_usuario2.index = df_usuario2.index + 1
            max_partidas = max(len(df_usuario1), len(df_usuario2))
            juegos = list(range(1,max_partidas + 1))
            data_nuevo = {
                'Partidas': juegos,
                str(usuario1): df_usuario1.squeeze(),  # Squeeze para convertir a Series si es necesario
                str(usuario2): df_usuario2.squeeze()   
            }
            df = pd.DataFrame(data_nuevo)
            # Establecer 'Partidas' como índice
            df.set_index('Partidas', inplace=True)
            st.subheader("Puntajes de usuarios")
            st.line_chart(df,color=["#Ffff00", "#0000FF"])

# Inciso 8

def ejercicio8():
    """Llamo a la funcion filtrar_tem, que me filtra para cada
    temática, las respuestas de cada gen, y luego me quedo con
    el max de resp correctas de cada genero. Para crear un dataframe 
    y luego mostrarlo en pantalla"""
    tematicas = {'tem': ['Aeropuertos','Lagos','Censo','Conectividad a Internet']}

    def filtrar_tem(df , tematica):
    
        """Esta funcion lo que hace es recibir el dataframe de ranking y
        una de las tematicas y devolver un diccionario el cual se tiene
        por tematica las respuestas acertadas por cada genero"""
    
        df_filtrado = df[df['tem'] == tematica]
        maximos_por_grupo = None
        if df_filtrado is not None:
            maximos_por_grupo = df_filtrado.groupby('gen').sum()
            maximos_por_grupo = maximos_por_grupo.sort_values(by='cant' , ascending = False)
            maximos_por_grupo = dict(maximos_por_grupo)
        return maximos_por_grupo

    generos = {}
    mostrar = {}

    # para cada tematica agrupa la suma de respuestas 
    # acertadas para cada genero

    for tem in tematicas['tem']: 
        generos[tem] = filtrar_tem(df_ranking , tem)
        mostrar[tem] = generos[tem]['cant']
   
        # guarda en la columna tematica la cantidad de respuestas acertadas
        # por cada genero 


    mostrar = pd.DataFrame(mostrar)

    # cambia el nombre de la columna
    nuevas_columnas = {'gen': 'Genero'}
    mostrar = mostrar.rename(columns= nuevas_columnas)

    # devuelve la tematica con mas aciertos para cada genero
    mostrar = mostrar.idxmax(axis=1)

    #cambia el nombre de la columna
    mostrar.name = 'Tematicas'

    return mostrar

# Inciso 9

def ejercicio9():
    """Agrupa por dificultad en el ranking de jugadores, luego crea un
    dataframe con: la cantidad de respuestas para cada dificultad
    y por ultimo saca un promedio de puntajes por dificultad. Y 
    retorna dicho dataframe"""
    groupo = df_ranking.groupby('dif') # Agrupo por dificultad
    df_nuevo = groupo.agg(
        cantidad=('cant', 'size'), #Contavilizo la cantidad por cada dificultad
        promedio=('puntaje', 'mean') # Calculo promedio por dificultad
    )

    return df_nuevo

# Inciso 10
def ejercicio10():
    """Reduzco el dataframe, le aplico la funcion cumple dias a 
    cada fila, y me quedo en un dataframe mas chico, aquellos que
    cumplen la condicion. Luego renombro las columnas y me quedo
    con cada usuario en racha"""
    
    def cumple_dias(fila,fecha_actual):
        """Este modulo recibe 2 fechas en formato datetime, lo que hace
        es: extrae las fechas sin las horas, y hace la diferencia entre
        ambas, y retorna true si la diferencia entre ambas es menor
        o igual a 7"""
        ok = False
        fecha_fila = fila['date'] = pd.to_datetime(fila['date'])
        cant = fila.puntaje
        diferencia_dias = (fecha_actual - fecha_fila).days
        if int(diferencia_dias) <=7 and cant> 0:
            ok = True
        return ok
    
    mask = df_ranking[['date','puntaje']].apply(cumple_dias,axis=1,fecha_actual=datetime.now())
    df_reduced = df_ranking.loc[mask]
    df_reduced = df_reduced.sort_values(by='puntaje',ascending=False)
    df_reduced = df_reduced.reset_index(drop=True)
    df_reduced.index = df_reduced.index + 1
    replace_columns = {
            '_email':'Usuario', 'date': 'Fecha de partida', 
            'tem': 'Tematica',
            'dif':'Dificultad',
            'cant':'Respuestas',
            'puntaje': 'Puntaje'}
    df_final = df_reduced.rename(columns=replace_columns)
    df_final = df_final.Usuario.unique()
    return df_final
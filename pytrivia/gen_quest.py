
import random
import string
import numbers
import pandas as pd
def generate(df_reduced_var: pd.DataFrame):
    """Genera las preguntas para el juego, para cada una de las temáticas
    recibiendo el dataframe ya reducido por parametro y solo debe acceder
    a el y sacar las preguntas que necesite, devolviendo 2 listas. 1 para el
    juego, y la otra para los modulos de las dificultades, para no repetir cosas"""
    filasycolu = df_reduced_var.shape
    preguntas = []
    filas_repetidas = []
    respuestas = []
    columnas = []
    for i in range(0,5):
        pregunta = {}
        colu = random.choice(range(filasycolu[1])) 
        row = random.choice(range(filasycolu[0])) 
        columnas.append(colu)
        while row in filas_repetidas: # Me aseguro de no quedarme con algo que ya tenía
            row = random.choice(range(filasycolu[0]))
        filas_repetidas.append(row)  
        pregunta = df_reduced_var.iloc[row]
        keys = list(pregunta.keys()) # Me quedo con las claves del mi diccionario pregunta
        respuestas.append(pregunta[keys[colu]]) # Lo agrego a mi lista resp correctas
        pregunta[keys[colu]] = "" # Marco como vacía la correcta para no mostrarla accediendo con la columna correspondiendte
        preguntas.append(pregunta)
    return [respuestas,preguntas],[columnas,filas_repetidas]

def gen_facil(df_reduced_var: pd.DataFrame,respuesta,filas_repetidas,columnas,iteraciones):
    """Genera las demas opciones para la dificultad facil. La cual consta
    de seleccionar la opcion correcta. Por parámetro recibe: Las filas y columnas
    de el datafreme, el dataframe reducido, las filas repetidas. Para no repetir
    respuestas. Las columnas donde se sacaron las respuestas. Y las respuestas correctas"""
    filasycolu = df_reduced_var.shape
    incorrectas = []
    for j in range(iteraciones): # Si la dif es facil selecciono preguntas para acompañar a la original y que el usuario seleccione
        row = random.choice(range(filasycolu[0]))
        while (row in filas_repetidas 
               or df_reduced_var.iloc[row,columnas] in respuesta
               or df_reduced_var.iloc[row,columnas] in incorrectas):
            row = random.choice(range(filasycolu[0]))
        filas_repetidas.append(row)
        incorrectas.append(df_reduced_var.iloc[row,columnas])
    return incorrectas

def gen_medium(respuesta):
    """Este Modulo genera lo que se debe mostrar en el juego cuando
    el usuario selecciona la dificultad media, Mostrando la primera y ultima letra
    si es una palabra, y un rango de valores si es un numero"""
    word_displayed = ''
    if isinstance(respuesta, numbers.Number): # Pregunto si es un numero
        if respuesta < 10  :
            word_displayed = 'El numero se encuentra entre los valores 0 y 20'
        elif respuesta < 20:
            word_displayed = 'El numero se encuentra entre los valores 0 y 40'
        elif respuesta < 100:
            word_displayed = f'El numero se encuentra entre los valores {respuesta - random.randint(10,90)} y {respuesta + random.randint(10,90)}'
        else:
            word_displayed = f'El numero se encuentra entre los valores {respuesta - random.randint(40,100)} y {respuesta + random.randint(30,140)}'
        
    elif all(char in string.ascii_letters + ' ' for char in respuesta):
        # Pregunto si todos los car que la componen son letras o tienen un espacio en blanco
        # Porque por ejem, los nombres tienen espacios en blanco o los nombres de ciudades 
        letra = []
        
        word_displayed = ''
        
        for num in range(0,(len(respuesta))):
            if num == 0 or num == (len(respuesta) - 1):
                letra.append(respuesta[num])
            elif respuesta[num] == ' ':
                letra.append(' ')
            else:
                letra.append("_")
        word_displayed = "".join(letra)
        word_displayed +=f' Y tiene  {len(respuesta)} letras'
    return word_displayed


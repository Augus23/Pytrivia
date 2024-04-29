from pathlib import Path
import csv

def calculo(valor,tabla):
    valor = int(valor)
    aux = 'Grande'
    if tabla['bajo'] > valor:
        aux = 'bajo'
    elif valor >= tabla['bajo'] and tabla['medio'] > valor:
        aux = 'medio'
    return aux
def gms_to_gd(grados, minutos, segundos):
    dd = grados + (minutos / 60) + (segundos / 3600)
    return dd

def devolver_numeros(cadena):
    numbers = ['0','1','2','3','4','5','6','7','8','9']
    lista= []
    x = 0
    for i in range(len(cadena)):
        if cadena[i] not in numbers:
            cadenita = cadena[x:i]
            if(cadenita != ''):
              lista.append(cadenita)
            x = i+1
    return lista
            

def separacion(oracion):
    oracion = oracion.split(" ")
    lat = oracion[0]
    long = oracion[1]
    lista = devolver_numeros(lat)
    lista2 = devolver_numeros(long)
    


def ejer3():
    
    tabla = {'bajo':17,'medio':59}
    ruta = Path('Datasets_modi') / "lagos_arg.csv"
    ruta2 = Path('datasets') / "lagos_arg.csv"
    with ruta.open(mode="r+", encoding="utf-8") as f, ruta2.open(mode= "r",encoding="utf-8") as h:
        escritor = csv.writer(f)
        lector = csv.reader(h)
        texto = next(lector)
        texto.append('Sup tamaño')
        escritor.writerow(texto)
        for row in lector:
            num = row[2]
            coordenadas = row[len(row)-1]
            separacion(coordenadas)
            num = calculo(num,tabla) if (num != "") else "bajo"
            row.append(num)
            escritor.writerow(row)
            


def recorrer(row):
    posee_conectividad = False
    for elem in range(4,13):
        if row[elem] == '--':
            row[elem] = 'NO'
        else: posee_conectividad = True
    if posee_conectividad:
        row.append('SI')
    else: row.append('NO')
    return row

    


def ejercicio2():
    
    original_route = Path('datasets') / "Conectividad_Internet.csv"
    modified_route = Path('Datasets_modi') / "Conectividad_Internet.csv"

    with original_route.open(mode = "r", encoding= 'utf-8') as read_file, modified_route.open(mode = "r+", encoding= 'utf-8') as write_file:
        reader = csv.reader(read_file, delimiter=',')
        writer = csv.writer(write_file)

        header = next(reader)
        header.append('posee_conectividad')
        writer.writerow(header)

        for row in reader:
            row = recorrer(row)
            writer.writerow(row) 

"""Argego a la columna elevationa_name si su elevacion es bajo, media o alta, en caso de no estar 
indicada se le agrega un "-"."""
def add_elevation(row):
    ELEVATION = 6
    if(row[ELEVATION] != '' and row[ELEVATION].isnumeric):
        if(int(row[ELEVATION])<=131):
            row.append("bajo")
        elif(int(row[ELEVATION])<=903):
            row.append("medio")
        else:
            row.append("alto")
    else:
        row.append("-")
    return row
    
"""Creo un diccionario desde el archivo ar.csv con nombre de ciudad como clave y provincia como valor"""
def add_prov():

    province_path = Path('datasets') / 'ar.csv'
    prov_file = province_path.open(mode='r',encoding='utf-8')
    prov = csv.DictReader(prov_file)
    
    dict = {}
    for row in prov:
        city = row['city']
        prov = row['admin_name']
        dict[city] = prov
    return dict    

"""Abro archivo ar-airports como lectura y creo uno nuevo como escritura agregandole las columnas
elevation_name y prov_name. Por cada linea del archivo llamo a la funcion add_elevation para indicar su
altitud y busco en la clave del diccionario creado en add_prov la ciudad del aeropuerto para asi asignarle
su provincia"""

def ejercicio1():

    CITY = 13

    airports_path = Path('datasets') / 'ar-airports.csv'
    modified_path = Path('Datasets_modi') / 'ar-airports.csv'

    prov_dict = add_prov()
    
    with (
            airports_path.open(mode='r',encoding='utf-8') as air_file,
            modified_path.open(mode='w',encoding='utf-8') as mod_file
        ):
        reader = csv.reader(air_file)
        writer = csv.writer(mod_file)

        header = next(reader)
        header.append("elevation_name")
        header.append("prov_name")
        writer.writerow(header)

        for row in reader:
            row = add_elevation(row)
            row.append(prov_dict[row[CITY]]) if row[CITY] in prov_dict else row.append("None")
            writer.writerow(row)

def modificar(row):
    
    for i in range(len(row)):
        if row[i] == "///" or  row[i] == "-":
            row[i] = "0"

    return row
    

def calcularPorcentaje(total,cantCalle):

    if total and cantCalle != "0":
        por = (float(cantCalle)/float(total))*100
        return round(por,4)
    else:
        return "0" 


def agregar(row):

    porcentaje = calcularPorcentaje(row[1],row[4])
    row.append(str(porcentaje))

    return row


def ejercicio4() : 
     
    ruta_original = Path('datasets') / "c2022_tp_c_resumen_adaptado.csv"
    ruta_modificada = Path('Datasets_modi') / "c2022_tp_c_resumen_adaptado.csv"

    with ruta_original.open(mode = "r", encoding = 'utf-8') as  o, ruta_modificada.open(mode = "r+", encoding = 'utf-8') as m:
        original = csv.reader(o)
        modificado = csv.writer(m)

        header = next(original)
        header.append("Porcentaje de población de situación de calle")
        modificado.writerow(header)

        for row in original:
            row = modificar(row)
            row = agregar(row)
            modificado.writerow(row)

                





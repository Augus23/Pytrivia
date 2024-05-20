from pathlib import Path
import csv

def calculo(valor,tabla):
    """Esta funcion recibe 2 valores, valor es el tamaño en km cuadrados del lago
    y tabla es los criterios con los que se mide si el lago es:bajo, mediano o grande.
    Esta funcion solo compara y devuelve en un string que tamaño tiene ese lago"""
    valor = int(valor)
    aux = 'Grande'
    if tabla['chico'] > valor:
        aux = 'chico'
    elif valor >= tabla['bajo'] and tabla['medio'] > valor:
        aux = 'medio'
    return aux

def gms_to_gd(grados, minutos, segundos):
    """Esta funcion recibe 3 parametros, los 3 son numeros,
    Son grados minutos y segundos, los recibe en formato gms y los
    transforma en gd"""
    grados = float(grados)
    minutos = float(minutos)
    segundos = float(segundos)
    dd = grados + (minutos / 60) + (segundos / 3600)
    dd = dd * -1
    return dd

def separacion(oracion):
    """Esta funcion recibe unas coordenadas en formato gms por parametro. Lo que hace
    es: Separa en 2 listas la latitud de la longitud, y luego individualmente sacarle
    los caracteres no numericos y transformarlas."""
    import re
    oracion = oracion.split(" ") # separo la latitud de la longitud
    lat = oracion[0]
    long = oracion[1]
    lista_lat = re.findall(r'\d+', lat)
    lista_long = re.findall(r'\d+', long)
    gd_lat = gms_to_gd(lista_lat[0],lista_lat[1],lista_lat[2]) # transformo la latitud de formato gms a gd
    gd_long = gms_to_gd(lista_long[0],lista_long[1],lista_long[2])
    coordenadas = str(gd_lat) + "||" + str(gd_long) # separo con el caracter || 
    return coordenadas

def ejer3():
    """Esta funcion Modifica el archivo lagos.csv, agregandole una columna
    la cual indica que tamaño tiene el lago, y a su vez, cambia el formato
    de la columna de coordenadas y lo divide con un caracter especial"""
    Coordenadas = 5
    tabla = {'chico':17,'medio':59}
    modificados = Path('datasets_modificados') / "lagos_arg.csv"
    originales = Path('datasets') / "lagos_arg.csv"
    with originales.open(mode="r", encoding="utf-8") as f, modificados.open(mode= "w",encoding="utf-8") as h:
        escritor = csv.writer(h)
        lector = csv.reader(f)
        texto = next(lector)
        texto.append('Sup tamaño')
        escritor.writerow(texto)
        for row in lector:
            km = row[2]
            coordenadas = row[Coordenadas]
            coordenadas = separacion(coordenadas)
            km = calculo(km,tabla) if (km != "") else "bajo"
            row[Coordenadas] = coordenadas
            row.append(km)
            escritor.writerow(row)
            
def recorrer(row):
    """La funcion recorrer recibe una fila del archivo, la procesa, agrega la columna nueva y la escribe en el archivo"""
    posee_conectividad = False
    # Solo recorre los elementos de la fila que pueden ser "--" o "si"
    for elem in range(4,13):
        if row[elem] == '--':
            row[elem] = 'NO'
        else: posee_conectividad = True
    if posee_conectividad:
        row.append('SI')
    else: row.append('NO')
    return row

def ejercicio2():

    """La funcion ejercicio2() modifica el archivo Conectividad_Internet, cambiando todos los "--" por "NO" y agregando una nueva columna posee_conectividad"""

    original_route = Path('datasets') / "Conectividad_Internet.csv"
    modified_route = Path('datasets_modificados') / "Conectividad_Internet.csv"

    with (
            original_route.open(mode = "r", encoding= 'utf-8') as read_file,
            modified_route.open(mode = "w", encoding= 'utf-8') as write_file
         ):
        
        reader = csv.reader(read_file, delimiter=',')
        writer = csv.writer(write_file)

        header = next(reader)
        # Agrego columna nueva
        header.append('posee_conectividad')
        writer.writerow(header)

        for row in reader:
            row = recorrer(row)
            writer.writerow(row) 

def add_elevation(row):

    """Argego a la columna elevationa_name si su elevacion es bajo, media o alta, en caso de no estar 
    indicada se le agrega un "-"."""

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
    
def add_prov():

    """Creo un diccionario desde el archivo ar.csv con nombre de ciudad como clave y provincia como valor"""

    province_path = Path('datasets') / 'ar.csv'
    prov_file = province_path.open(mode='r',encoding='utf-8')
    prov = csv.DictReader(prov_file)
    
    dict = {}
    for row in prov:
        city = row['city']
        prov = row['admin_name']
        dict[city] = prov
    
    prov_file.close()

    return dict    

def ejercicio1():

    """Abro archivo ar-airports como lectura y creo uno nuevo como escritura agregandole las columnas
    elevation_name y prov_name. Por cada linea del archivo llamo a la funcion add_elevation para indicar su
    altitud y busco en la clave del diccionario creado en add_prov la ciudad del aeropuerto para asi asignarle
    su provincia"""

    CITY = 13

    airports_path = Path('datasets') / 'ar-airports.csv'
    modified_path = Path('datasets_modificados') / 'ar-airports.csv'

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
    """Esta función recibe una columna y la recorre para asi cambiar '///' o '-'por un '0'"""
    for i in range(len(row)):
        row[i] = "0"  if row[i] == "///" or  row[i] == "-"else row[i]

    return row
    
def calcularPorcentaje(total,cantCalle):
    """Esta función recibe como parametro 'total' que representa el total de la población y recibe también 'cantCalle' ambos enteros, 
    luego los divido como reales y lo multipica por 100 para conseguir el porcentaje"""
    if total and cantCalle != "0":
        por = (float(cantCalle)/float(total))*100
        return round(por,4)
    else:
        return "0" 

def agregar(row):
    """Esta función recibe una columna y calcula el porcentaje para luego agregarlos"""
    porcentaje = calcularPorcentaje(row[1],row[4])
    row.append(str(porcentaje))

    return row

def ejercicio4() : 
    """Esta función primero agrega una columna para los porcentajes, luego las recorre 
    todas llamando dos funciones que se encargan de modificar y agregar segun lo pedido"""
    ruta_original = Path('datasets') / "c2022_tp_c_resumen_adaptado.csv"
    ruta_modificada = Path('datasets_modificados') / "c2022_tp_c_resumen_adaptado.csv"

    with ruta_original.open(mode = "r", encoding = 'utf-8') as  o, ruta_modificada.open(mode = "w", encoding = 'utf-8') as m:
        original = csv.reader(o)
        modificado = csv.writer(m)

        header = next(original)
        header.append("Porcentaje de población de situación de calle")
        modificado.writerow(header)

        for row in original:
            row = modificar(row)
            row = agregar(row)
            modificado.writerow(row)

def cumple(row,comparar,value):
    """Cumple es una funcion que recibe una fila de provs_reader, comparar que puede tener valor 1 (mayor) o 2 (menor) y value con un valor ingresado por el usuario. La funcion devulve true si el valor es menor/mayor que la poblacion de una provincia"""
    if comparar == "1":
        if int(row["Total de población"]) > value:
            return True
    elif int(row["Total de población"]) < value:
        return True
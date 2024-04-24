
def calculo(valor,tabla):
    aux = tabla['grande']
    if tabla['bajo'] > valor:
        aux = 'bajo'
    elif valor > tabla['bajo'] and tabla['medio'] > valor:
        aux = 'medio'
    return aux
      

def ejer3():
    from pathlib import Path
    import csv
    tabla = {'bajo':17,'medio':59}
    ruta = Path('Datasets_modi') / "lagos_arg.csv"
    with open(ruta, "r", encoding="utf-8") as f:
        texto = f.readline()
        texto = texto + ",Sup Tamaño"
        print(texto)
        #for row in reader:
            #texto = row
            #texto['Sup Tamaño']=0
            #print(texto)


def recorrer(row):
    posee_conectividad = False
    for elem in range(4,12):
        if row[elem] == '--':
            row[elem] = 'NO'
        else: posee_conectividad = True
    if posee_conectividad:
        row.append('SI')
    else: row.append('NO')
    return row

    


def ejercicio2():
    from pathlib import Path
    import csv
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
        





            


                





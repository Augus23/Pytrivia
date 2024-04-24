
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

def separacion(oracion):
    oracion = oracion.split('°'," ' ",'"',"S",'O')

def ejer3():
    from pathlib import Path
    import csv
    tabla = {'bajo':17,'medio':59}
    ruta = Path('Datasets_modi') / "lagos_arg.csv"
    ruta2 = Path('datasets') / "lagos_arg.csv"
    with open(ruta, "r+", encoding="utf-8") as f, ruta2.open(ruta2, "r",encoding="utf-8") as h:
        escritor = csv.writer(h)
        lector = csv.DictReader(f)
        texto = next(lector)
        texto['Sup Tamaño'] = ''
        escritor.writerow(texto)
        for row in lector:
            num = row['Sup Tamaño']
            num = calculo(num,tabla) if (num != "") else "bajo"
            row['Sup Tamaño'] = num
            escritor.writerow(row)
            


def ejercicio2():
    from pathlib import Path
    import csv
    original_route = Path('datasets') / "Conectividad_Internet.csv"
    modified_route = Path('Datasets_modi') / "Conectividad_Internet.csv"

    
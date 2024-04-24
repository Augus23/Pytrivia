<<<<<<< HEAD
def calculo(valor,tabla):
    aux = tabla['grande']
    if tabla['bajo'] > valor:
        aux = 'bajo'
    elif valor > tabla['bajo'] and tabla['medio'] > valor:
        aux = 'medio'
    return aux;
      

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
def ejercicio2():
    from pathlib import Path
    import csv
    original_route = Path('datasets') / "Conectividad_Internet.csv"
    modified_route = Path('Datasets_modi') / "Conectividad_Internet.csv"




    


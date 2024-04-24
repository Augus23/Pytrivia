
def ejercicio2():
    from pathlib import Path
    import csv
    original_route = Path('datasets') / "Conectividad_Internet.csv"
    modified_route = Path('Datasets_modi') / "Conectividad_Internet.csv"

    with open(original_route, "r") as original_file, 
         open(modified_route, "w") as modified_file
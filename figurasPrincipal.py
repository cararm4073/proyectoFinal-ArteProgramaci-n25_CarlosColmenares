import pandas as pd #Importar librería de pandas para manejo de archivo csv

from funciones import triangulo, rectangulo, circulo #Importar del archivo funciones.py, las funciones que manejan las operaciones de perimetro y area de las figuras

df = pd.read_csv("figuras.csv") #Guardar y manejar contenido del csv con la variable df

print("--- Procesando figuras... ---\n")

#Iteración en el contenido del archivo csv
for index, row in df.iterrows():
    #Acceder al valor de cada columna en cada fila
    print(f"Fila {index}: FIGURA={row['FIGURA']}, Medida1={row['MEDIDA1']}, Medida2={row['MEDIDA2']}")





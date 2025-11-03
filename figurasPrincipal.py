import pandas as pd #Importar librería de pandas para manejo de archivo csv

from funciones import triangulo, rectangulo, circulo #Importar del archivo funciones.py, las funciones que manejan las operaciones de perimetro y area de las figuras

df = pd.read_csv("figuras.csv") #Guardar y manejar contenido del csv con la variable df

print("--- Procesando figuras... ---\n\n")

#Lista general de todas las áreas y perímetros. Realmente no se usa en este código pero puede servir para saber los valores en forma de lista
areas = []
perimetros = []

#Contadores
tria = 1
rect = 1
circ = 1
figura = 1

#Iteración en el contenido del archivo csv
for index, row in df.iterrows():
    #Acceder al valor de cada columna en cada fila
    #print(f"Fila {index}: FIGURA={row['FIGURA']}, Medida1={row['MEDIDA1']}, Medida2={row['MEDIDA2']}") #Imprimir más bonito el contenido del csv

    #Guardar en listas los valores de cada
    figura = row['FIGURA']
    Medida1 = row['MEDIDA1']
    Medida2 = row['MEDIDA2']

    #Comprobar si en la lista de figura es c, se corre la función del círculo
    if figura == 'c':
        area, perimetro = circulo(Medida1) #Se va a regresar el valor de area y perimetro, usando el valor guardado en Medida1 cuando figura = c
        print(f"{figura}. Área del círculo {circ}: {area:.4f}\nPerímetro del círculo: {perimetro:.4f}\n") #Print del if
        circ += 1 #Agregar uno al contador de la figura
        figura += 1 #Agregar uno al contador general

    #Comprobar si los valores corresponden a un triangulo, t, para usar la funcion de triangulo
    elif figura == 't':
        area, perimetro = triangulo(Medida1, Medida2) #Obtenemos valores de area y perimetro desde la funcion triangulo, que va  atomar los valores de medida1 y medida2 cuando sea un triangulo
        print(f"{figura}. Área del triángulo {tria}: {area:.4f}\nPerímetro del círculo: {perimetro:.4f}\n") #Print cuando es triangulo
        tria +=1 #Agregar uno al contador de los triangulos
        figura += 1 #Agregar uno al contador general

    #Compprobar si ahora la figura es un rectangulo
    elif figura == 'r':
        area, perimetro = rectangulo(Medida1, Medida2) #Obtenemos valores de area y perimetro al llamar la función de rectangulo, que toma los valores Medida1 y Medida2 de las listas guardadas anteriormente
        print(f"{figura}. Área del rectángulo {rect}: {area:.4f}\nPerímetro del rectángulo: {perimetro:.4f}\n")
        rect += 1 #Agregar 1 al contador de las figuras de rectángulos
        figura += 1 #Agregar 1 al contador general de las figuras

print("\n\n--- Fin del código... ---")

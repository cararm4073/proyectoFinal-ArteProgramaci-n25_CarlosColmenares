import math #Importar la librería de matemáticas de python para facilitar operaciones

def circulo(Medida1):
    #estamos considerando Medida1 como el radio del círculo
    #Cálculos para obtener perímetro y área de un círculo
    perimetro = 2 * (math.pi * Medida1)
    area = math.pi * (Medida1)**2
    return perimetro, area #regresar los valores obtenidos

def triangulo(Medida1, Medida2):
    #Cálculos de perímetro y área del triángulo (t)
    #Se considera medida1 como los lados de un triángulo equilátero, y medida2 como su altura
    perimetro = Medida1*3
    area = (Medida1 * Medida2) / 2
    return perimetro, area #regresar al código inicial los valores obtenidos

def rectangulo(Medida1, Medida2):
    #Cálculos de perímetro y área de un rectángulo (r)
    perimetro = (Medida1 * 2) + (Medida2 * 2)
    area = Medida1 * Medida2
    return perimetro, area #regresar al main los valores obtenidos para el rectangulo

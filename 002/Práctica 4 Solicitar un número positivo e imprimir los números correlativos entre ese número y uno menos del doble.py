# Práctica 4: Solicitar un número positivo e imprimir los números correlativos entre ese número y uno menos del doble
numero = int(input("Ingresa un número positivo: "))

for i in range(numero, (numero * 2)):
    print(i)
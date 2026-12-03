print("Inicio del programa")
numero = 10

try:
    print("Intentando dividir por cero...")
    resultado = numero / 0
except ZeroDivisionError:
    print("Error: No se puede dividir por cero.")

print("Fin del programa")
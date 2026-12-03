print("Inicio del programa")
try:
    numero = int("hola") #Esto generará un error ValueError porque "hola" no es un número entero válido.
except ValueError:
    print("El texto no representa un número entero válido.")
print('Fin del programa')
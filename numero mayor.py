
# Programa para encontrar el numero mayor de dos numeros

numero1 = float(input("Ingresa el primer numero: "))
numero2 = float(input("Ingresa el segundo numero: "))

if numero1 > numero2:
    print("El numero mayor es:", numero1)
elif numero2 > numero1:
    print("El numero mayor es:", numero2)
else:
    print("Los dos numeros son iguales")

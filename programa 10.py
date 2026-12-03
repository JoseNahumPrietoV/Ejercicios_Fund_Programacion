#Dado un numero entero positivo, mostrar su factorial.El factorial de un numero se obtiene multiplicando todos los numeros enteros positivos que hay entre el 1 y ese numero
#Programa 10
print ("Programa 10")
factorial=1
numfac=int(input ("Ingrese un numero entero positivo para calcular su factorial:") )
for numfac2 in range (1,numfac+1):
      factorial=factorial*numfac2
print("EL factorial de el numero introducido es:",numfac)
print (factorial)

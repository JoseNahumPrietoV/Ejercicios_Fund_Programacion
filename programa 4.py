#requerir al usuario que inregese un numero positivo e imprimir todos los numeros corelativos 
resultado=int
print ("programa 4")
d = int(input("Introdusca un numero entero positivo: "))
resultado =2*d-1
print ("resultado de la operacion",resultado)
for x in range(d,resultado+1):
    print (x)
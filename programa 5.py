#Escribir un programa que solicite al usuario una cantidad y luego itere la cantidad de veces 
print ("Programa 5")
suma=0
num=0
numero=0
numero=int (input ("Cuantos numeros desea sumar:")) 
for p in range (1,numero+1): 
  num=int (input ("Ingrese otro numero:"))
  suma = suma+num
print ("Resultado total de los numeros ingresados:",suma)

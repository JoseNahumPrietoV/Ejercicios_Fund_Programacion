
n= int(input("Ingrese un año: "))


if n % 4 == 0 and (n % 100 != 0 or n % 400 == 0):
    print("Si es bisiesto")
else:
    print("No es bisiesto")

print(n%4)
print(n%100)
print(n%400)
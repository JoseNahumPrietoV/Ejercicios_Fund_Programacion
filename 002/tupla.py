#Crea una tupla que almacene el nombre, edad y calificación de un estudiante
estudiante=('Juan Pérez', 20, 9.5)

#Accede a cada uno de estos valores e imprímelos

print('Tupla original:', estudiante)
print("Nombre:", estudiante[0])
print("Edad:", estudiante[1])
print("Calificación:", estudiante[2])






#Intenta cambiar uno de los valores de la tupla (esto generará un error)
try:
    estudiante[1] = 21  # Intentando cambiar la edad del estudiante
except TypeError:
    print("Error:", "Las tuplas son inmutables, no se puede cambiar un valor después de su creación.")

try:
    estudiante[1] = 20
except TypeError:
    print("Error:", "Las tuplas son inmutables, asignar valor simplemente no se puede") #Aunque su valor original sí sea 20

tupla_de_un_elemento = (42,)  # Nota la coma al final para indicar que es una tupla de un solo elemento
print("Tupla de un solo elemento:", tupla_de_un_elemento)


print("Fin del programa")
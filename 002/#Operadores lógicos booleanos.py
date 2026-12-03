#Operadores lógicos booleanos
a = True
b = False
c = True
d = False

resultado_and = a and b
resultado_or = a or b
resultado_not = not a

#Precedencia de operadores
resultado_precedencia = a and b or c and not d

#Precedencia de operadores con paréntesis
resultado_parentesis = (a and b) or (c and not d)

print("Inicio del programa")
print(f'AND: {resultado_and}')
print(f'OR: {resultado_or}')
print(f'NOT: {resultado_not}')
print(f'Precedencia de operadores: {resultado_precedencia}')
print(f'Precedencia de operadores con paréntesis: {resultado_parentesis}')
print("Fin del programa")

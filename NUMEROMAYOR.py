array = [10, 9, 8, 67, 23, 15, 45, 8, 9, 20]

mayor = array[0]

for num in array:
    if num > mayor:
        mayor = num

print(mayor)
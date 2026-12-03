calificaciones = [      # PRIMER CONJUNTO
    [                   # SEGUNDO CONJUNTO
        [7,8,9,10],       # TERCER CONJUNTO
        [6,7,8,9],
        [5,6,7,8]
    ],
    
    [
        [10,9,8,7],
        [9,8,7,6],
        [8,7,6,5]
    ]
]

for grupo in range(len(calificaciones)):    #
    print("____________________________")
    print("Grupo", grupo + 1)
    print("----------------------------")
    
    for alumno in range(len(calificaciones[grupo])):    #
        print()
        print("Alumno", alumno + 1)
        print()
        
        for materia in range(len(calificaciones[grupo][alumno])):   #
            print("Materia", materia + 1,";",calificaciones[grupo][alumno][materia])
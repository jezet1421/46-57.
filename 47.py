materias = []
n = int(input(f"Cuantas materias deseas ingresar?"))
for i in range(n):
    nombre = input(f"Nombre de la materia {i + 1}")
    cantidad = int(input(f"Cuantas calificaciones tiene {nombre}"))

    calificaciones = []
    for j in range (cantidad) :
        nota = float(input(f"Ingresa la calificacion {j+1}"))
        calificaciones.append(nota)
    
    materias[nombre] = sum(calificaciones)/len(calificaciones)
 print("Promedio por materia")
for materia, promedio in materias.items() :
    print(f"{materia} : {promedio}")
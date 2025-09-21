n = int(input("Cuantos productos deseas registrar?"))
nombres = []
claves = []
existencias = []
for i  in range(n):
    print(f"Producto")
    nombre = input("Nombre del pruducto")
    clave = input("Clave del producto o codigo de barras")
    cantidad = int(input("Cantidad en existencias"))

    nombres.append(nombre)
    claves.append(clave)
    existencias.append(cantidad)

print("consulta del producto")
indice = int(input(f"Ingrese el indice del producto (0 a {n-1})"))
if 0 <= indice < n:
    print("Informacion del producto")
    print(f"Nombre : {nombres[indice]}")
    print(f"Clave/codigo de barras {claves[indice]}")
    print(f"Existencia:{existencias[indice]} piezas")
else :
    print("El indice ingresado no es valido")
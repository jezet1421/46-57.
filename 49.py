nombres = []
claves = []
cantidades = []
productos = {}

N = int(input("Cuantos productos deseas registrar"))
for i in range(N) :
    print(F"Producto {i}")
    nombre = input("Nombre del prodcuto")
    clave = input("Clave o codigo de barras")
    cantidad = int(input("Cantidad en existencia"))

    nombres.append(nombre)
    claves.append(clave)
    cantidades.append(cantidad)

    productos[i] = {
        "nombre": nombre,
        "clave": clave,
        "cantidad": cantidad
    }

print("menu")
print("1. Buscar producto por indice")
print("2. Mostrar todos los productos")

opcion = int(input(F"Elige la opcion"))

if opcion ==1 :
    indice = int(input(F"Ingrese el indice del producto (0 a {n-1})"))
    if 0 <= indice < N:
        print("Informacion del producto")
        print(F"Nombre: {nombres[indice]}")
        print(F"Clave: {claves[indice]}")
        print(F"Cantidad: {cantidades[indice]}")
    else:
        print("Indice no valido")
elif opcion==2:
    print("Todos los productos")
    for idx, info in productos.items():
        print(F"Producto{idx}")
        print(F"Nombre : {info[nombre]}")
        print(F"Clave : {info[clave]}")
        print(F"Cantidad: {info[cantidad]}")
    else:
        print("Opcion no valida")
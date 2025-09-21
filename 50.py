# Listas vacías
nombres = []
claves = []
cantidades = []

# Diccionario para almacenar todos los productos
productos = {}

# Pedimos la cantidad de productos
N = int(input("¿Cuántos productos deseas registrar?: "))

# Llenamos las listas y el diccionario
for i in range(N):
    print(f"\nProducto {i}:")
    nombre = input("Nombre del producto: ")
    clave = input("Clave o código de barras: ")
    cantidad = int(input("Cantidad en existencia: "))

    nombres.append(nombre)
    claves.append(clave)
    cantidades.append(cantidad)

    # Guardamos también en el diccionario
    productos[i] = {
        "nombre": nombre,
        "clave": clave,
        "cantidad": cantidad
    }

# Menú de opciones
print("\n--- Menú ---")
print("1. Buscar producto por índice")
print("2. Buscar producto por nombre")
print("3. Buscar producto por clave")
print("4. Mostrar todos los productos")

opcion = int(input("Elige una opción: "))

if opcion == 1:
    indice = int(input(f"Ingrese el índice del producto (0 a {N-1}): "))
    if 0 <= indice < N:
        print("\nInformación del producto:")
        print(f"Nombre   : {nombres[indice]}")
        print(f"Clave    : {claves[indice]}")
        print(f"Cantidad : {cantidades[indice]}")
    else:
        print("❌ Índice no válido.")

elif opcion == 2:
    buscar = input("Ingrese el nombre del producto: ")
    encontrado = False
    for idx, info in productos.items():
        if info["nombre"].lower() == buscar.lower():
            print(f"\nProducto encontrado en índice {idx}:")
            print(f"  Nombre   : {info['nombre']}")
            print(f"  Clave    : {info['clave']}")
            print(f"  Cantidad : {info['cantidad']}")
            encontrado = True
            break
    if not encontrado:
        print("❌ Producto no encontrado.")

elif opcion == 3:
    buscar = input("Ingrese la clave o código de barras: ")
    encontrado = False
    for idx, info in productos.items():
        if info["clave"] == buscar:
            print(f"\nProducto encontrado en índice {idx}:")
            print(f"  Nombre   : {info['nombre']}")
            print(f"  Clave    : {info['clave']}")
            print(f"  Cantidad : {info['cantidad']}")
            encontrado = True
            break
    if not encontrado:
        print("❌ Producto no encontrado.")

elif opcion == 4:
    print("\n--- Todos los productos ---")
    for idx, info in productos.items():
        print(f"\nProducto {idx}:")
        print(f"  Nombre   : {info['nombre']}")
        print(f"  Clave    : {info['clave']}")
        print(f"  Cantidad : {info['cantidad']}")
else:
    print("❌ Opción no válida.")
def mostrar_menu():
    print("\n¿Qué deseas hacer ahora?")
    print("1. Mostrar la lista")
    print("2. Modificar un elemento")
    print("3. Salir")
    print("4. Ordenar la lista (genera una nueva lista ordenada)")
    print("5. Verificar si un elemento está en la lista")
    print("6. Operaciones estadísticas (máximo, mínimo, suma, promedio) [solo listas numéricas]")

def crear_lista():
    print("¿Qué tipo de lista deseas crear?")
    print("1. Lista de dos números")
    print("2. Lista de dos textos")
    
    opcion = input("Selecciona una opción (1 o 2): ")
    
    if opcion == "1":
        try:
            num1 = float(input("Ingresa el primer número: "))
            num2 = float(input("Ingresa el segundo número: "))
            lista = [num1, num2]
        except ValueError:
            print("Por favor, ingresa solo números.")
            return crear_lista()
    elif opcion == "2":
        texto1 = input("Ingresa el primer texto: ")
        texto2 = input("Ingresa el segundo texto: ")
        lista = [texto1, texto2]
    else:
        print("Opción no válida.")
        return crear_lista()
    
    return lista

def modificar_lista(lista):
    print("\nLista actual:", lista)
    try:
        indice = int(input("¿Qué elemento deseas modificar? (0 o 1): "))
        if indice not in [0, 1]:
            print("Índice no válido.")
            return
        nuevo_valor = input("Ingresa el nuevo valor: ")
        
        # Convertir a número si la lista es de números
        if isinstance(lista[0], float):
            nuevo_valor = float(nuevo_valor)

        lista[indice] = nuevo_valor
    except ValueError:
        print("Entrada inválida.")

def ordenar_lista(lista):
    try:
        lista_ordenada = sorted(lista)
        print("Nueva lista ordenada:", lista_ordenada)
    except TypeError:
        print("No se puede ordenar una lista con diferentes tipos de datos.")

def verificar_elemento(lista):
    valor = input("Ingresa el valor que deseas buscar: ")

    # Convertir si es una lista numérica
    if all(isinstance(elem, float) for elem in lista):
        try:
            valor = float(valor)
        except ValueError:
            print("Ese valor no es un número válido.")
            return

    if valor in lista:
        posicion = lista.index(valor)
        print(f"El elemento '{valor}' se encuentra en la posición {posicion}.")
    else:
        print(f"El elemento '{valor}' no está en la lista.")

def operaciones_estadisticas(lista):
    if not all(isinstance(elem, (int, float)) for elem in lista):
        print("Esta opción solo está disponible para listas numéricas.")
        return

    while True:
        print("\nOperaciones disponibles:")
        print("1. Calcular máximo")
        print("2. Calcular mínimo")
        print("3. Calcular suma")
        print("4. Calcular promedio")
        print("5. Volver al menú principal")
        
        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            print("Máximo:", max(lista))
        elif opcion == "2":
            print("Mínimo:", min(lista))
        elif opcion == "3":
            print("Suma:", sum(lista))
        elif opcion == "4":
            promedio = sum(lista) / len(lista)
            print("Promedio:", promedio)
        elif opcion == "5":
            break
        else:
            print("Opción no válida.")

def main():
    lista = crear_lista()
    
    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            print("Contenido de la lista:", lista)
        elif opcion == "2":
            modificar_lista(lista)
        elif opcion == "3":
            print("Programa finalizado.")
            break
        elif opcion == "4":
            ordenar_lista(lista)
        elif opcion == "5":
            verificar_elemento(lista)
        elif opcion == "6":
            operaciones_estadisticas(lista)
        else:
            print("Opción no válida. Intenta de nuevo.")

if __name__ == "__main__":
    main()

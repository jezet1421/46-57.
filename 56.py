def buscar_valor(lista, valor):
    for i, elemento in enumerate(lista):
        if elemento == valor:
            return i  # Retorna la posición donde se encontró
    return -1  # Retorna -1 si no se encontró

def main():
    lista = [10, 20, 30, 40, 50, 60]
    print("Lista:", lista)
    
    valor = input("Ingresa el valor a buscar: ")
    
    # Intentamos convertir el valor a número si la lista es numérica
    if all(isinstance(x, (int, float)) for x in lista):
        try:
            if '.' in valor:
                valor = float(valor)
            else:
                valor = int(valor)
        except ValueError:
            print("El valor ingresado no es un número válido.")
            return
    
    posicion = buscar_valor(lista, valor)
    
    if posicion != -1:
        print(f"El valor {valor} se encontró en la posición {posicion}.")
    else:
        print(f"El valor {valor} NO se encontró en la lista.")

if __name__ == "__main__":
    main()

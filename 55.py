def agregar_consecutivos(lista):
    if not lista:
        print("La lista está vacía.")
        return lista
    
    if not all(isinstance(elem, (int, float)) for elem in lista):
        print("La lista debe contener solo números.")
        return lista
    
    ultimo = lista[-1]
    nuevos = [ultimo + i for i in range(1, 11)]
    lista.extend(nuevos)
    return lista

lista = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
print("Lista original:", lista)

lista = agregar_consecutivos(lista)

print("Lista con 10 números consecutivos agregados:", lista)

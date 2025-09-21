datos = []

while True:
    entrada = input("Ingresa un dato: ")
    datos.append(entrada)
    
    continuar = input("¿Deseas ingresar otro dato? (sí/no): ").strip().lower()
    if continuar != "sí":
        break

datos.sort()

print("\nLista ordenada:")
for dato in datos:
    print(dato)
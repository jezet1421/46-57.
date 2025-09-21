numeros = []
for i in range(10) :
    dato = float(input(f"Ingrese el numero {i+1}"))
    numeros.append(dato)
print("Los numeros elevados al cudarado son:")
for num in numeros :
    print(f"{num}^2 = {num**2}")
# Lista de productos, precios y ventas
productos = [
    {"nombre": "Manzanas", "precio": 1.5, "ventas": 120},
    {"nombre": "Naranjas", "precio": 1.2, "ventas": 85},
    {"nombre": "Bananas",  "precio": 0.8, "ventas": 150},
    {"nombre": "Peras",    "precio": 1.4, "ventas": 95},
    {"nombre": "Uvas",     "precio": 2.0, "ventas": 60}
]

# Imprimir encabezado
print("{:<10} {:<10} {:<15} {:<10}".format("Producto", "Precio", "Ventas", "Ingreso"))
print("-" * 50)

# Recorrer productos y mostrar información
for producto in productos:
    ingreso = producto["precio"] * producto["ventas"]
    print("{:<10} ${:<9.2f} {:<15} ${:<10.2f}".format(
        producto["nombre"],
        producto["precio"],
        producto["ventas"],
        ingreso
    ))

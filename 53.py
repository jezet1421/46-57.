nombres = ["Ana", "Luis", "María", "Carlos", "Elena"]

ahorros = [500, 20000, 1500000, 800, 1200000]

for nombre, ahorro in zip(nombres, ahorros):
    if ahorro < 1000:
        print(f"{nombre}, no tendrás para tu futuro")
    elif ahorro > 1_000_000:
        print(f"{nombre}, ya merito te retiras")

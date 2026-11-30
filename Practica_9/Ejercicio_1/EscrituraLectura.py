with open("saludo.txt", "w", encoding="utf-8") as f:
    f.write("Hola mundo")

with open("saludo.txt", "r", encoding="utf-8") as f:
    print(f.read())

with open("nombres.txt", "w", encoding="utf-8") as f:
    contador = 0
    while contador < 5:
        nombre = str(input("Ingrese su nombre: "))
        f.write(nombre + "\n")
        contador += 1

with open("nombres.txt", "r", encoding="utf-8") as f:
    for x, y in enumerate(f, start=1):
        print(f"{x}. {y.rstrip()}")

with open("nombres.txt", "r", encoding="utf-8") as f:
    lineas = sum(1 for _ in f)
    print(f"Num Lineas: {lineas}")

with open("nombres.txt", "a", encoding="utf-8") as f:
    nombre = str(input("Ingrese su nombre: "))
    f.write(nombre + "\n")
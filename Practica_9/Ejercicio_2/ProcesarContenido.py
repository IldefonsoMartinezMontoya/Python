from pathlib import Path

rutaMundo = Path(__file__).resolve().parent.parent / "Ejercicio_1" / "saludo.txt"
rutaNombres = Path(__file__).resolve().parent.parent / "Ejercicio_1" / "nombres.txt"
with open(rutaMundo, "r", encoding="utf-8") as f:
    palabras = f.read().split()
    print(f"Total de palabras: {len(palabras)}")

palabra = input("Ingrese su palabra: ").strip()
lineas = []

with open(rutaNombres, "r", encoding="utf-8") as f:
    for numero, linea in enumerate(f, start=1):
        if palabra.casefold() in linea.casefold():
            lineas.append(str(numero))

if lineas:
    print(f"La palabra «{palabra}» aparece en las líneas: {', '.join(lineas)}.")
else:
    print(f"La palabra «{palabra}» no aparece.")

with open(rutaMundo, "r", encoding="utf-8") as f:
    with open("copia.txt", "w", encoding="utf-8") as f2:
        f2.writelines(linea.upper() for linea in f)

with open("numeros.txt", "w", encoding="utf-8") as f:
    for n in range(11):
        f.write(f"{n}\n")

with open ("numeros.txt", "r", encoding="utf-8") as f2:
    numeros = [int(linea.strip()) for linea in f2 if linea.strip()]
    if numeros:
        print(f"Suma: {sum(numeros)}")
        print(f"Media: {sum(numeros) / len(numeros)}")
        print(f"Máximo: {max(numeros)}")
        print(f"Mínimo: {min(numeros)}")
    else:
        print("El archivo no contiene números.")

with open ("numeros.txt", "r", encoding="utf-8") as f:
    numeros = [int(linea.strip()) for linea in f if linea.strip()]
    with open("pares.txt", "w", encoding="utf-8") as f2:
        for x in numeros:
            if x % 2 == 0:
                f2.write(f"{x}\n")
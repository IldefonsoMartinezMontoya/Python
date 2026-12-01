import csv
from pathlib import Path


class Agenda:
    lineas = []
    while True:
        print("Añadir Contacto")
        print("Mostrar Todos")
        print("Buscar Contacto")
        opcion = input("Elige una opcion: ")
        match opcion.lower():
            case "añadir contacto":
                contacto = input("Dime un nombre: ")
                telefono = input("Dime un telefono: ")
                with open("agenda.txt", "a", encoding="utf-8") as f:
                    f.write(f"{contacto};,{telefono};\n")
            case "buscar contacto":
                contacto = input("Dime un nombre: ")
                with open("agenda.txt", "r", encoding="utf-8") as f:
                    for numero, linea in enumerate(f, start=1):
                        if contacto.casefold() in linea.casefold():
                            lineas.append(str(numero))

                if lineas:
                    print(f"El contacto «{contacto}» aparece en las líneas: {', '.join(lineas)}.")
                else:
                    print(f"El contacto «{contacto}» no aparece.")
            case "mostrar todos":
                with open("agenda.txt", "r", encoding="utf-8") as f:
                    for linea in f:
                        print(linea.strip())
class Notas:
    alumnos = 0
    notas = 0
    nota = 0
    with open("notas.txt", "r", encoding="utf-8") as f:
        for x in f:
            alumnos += 1
            notas += int(x[-1])
            print(f.readline().strip(), end= "")
            nota = int(x[-1])
            if nota > 4.5:
                print("Aprobado")
            else:
                print("Suspenso")
        with open("resument.txt", "w", encoding="utf-8") as f2:
            f2.write(f"Media de la clase: {notas / alumnos}\n")
class Errores:
    fichero = input("Ingrese el nombre del fichero: ")
    try:
        with open("resument.txt", "r", encoding="utf-8") as f:
            for linea in f:
                print(linea.strip())
    except FileNotFoundError:
        print("El fichero no existe")
class LeerCSV:
    ruta = Path(__file__).resolve().parent / "alumnos.csv"

    def mostrar_alumnos(self):
        try:
            with open(self.ruta, "r", newline="", encoding="utf-8") as f:
                lector = csv.DictReader(f)
                for alumno in lector:
                    print(
                        f"{alumno['nombre']} ({alumno['edad']} años) - "
                        f"{alumno['ciudad']}"
                    )
        except FileNotFoundError:
            print(f"No se encontró el archivo {self.ruta.name}.")


class FiltrarCSV:
    ruta_entrada = Path(__file__).resolve().parent / "alumnos.csv"
    ruta_salida = Path(__file__).resolve().parent / "filtrados.csv"

    def filtrar_por_ciudad(self):
        ciudad_buscada = input("Introduce una ciudad: ").strip()

        try:
            with open(self.ruta_entrada, "r", newline="", encoding="utf-8") as f:
                lector = csv.DictReader(f)
                alumnos_filtrados = [
                    alumno
                    for alumno in lector
                    if alumno["ciudad"].strip().casefold() == ciudad_buscada.casefold()
                ]
        except FileNotFoundError:
            print(f"No se encontró el archivo {self.ruta_entrada.name}.")
            return

        for alumno in alumnos_filtrados:
            print(
                f"{alumno['nombre']} ({alumno['edad']} años) - "
                f"{alumno['ciudad']}"
            )

        with open(self.ruta_salida, "w", newline="", encoding="utf-8") as f:
            escritor = csv.writer(f)
            escritor.writerow(["nombre", "edad", "ciudad"])
            for alumno in alumnos_filtrados:
                escritor.writerow(
                    [alumno["nombre"], alumno["edad"], alumno["ciudad"]]
                )

        print(f"Total de alumnos de {ciudad_buscada}: {len(alumnos_filtrados)}")
        print(f"Datos guardados en {self.ruta_salida.name}.")

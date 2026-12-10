# Control de gastos
# Programa de consola para registrar gastos y ver el total por categoría.
# Los gastos se guardan en el archivo gastos.csv para no perderlos al cerrar.

import csv
import os

ARCHIVO = "gastos.csv"


def formatear(monto):
    """Muestra un monto en formato argentino, por ejemplo $15.000,50"""
    texto = f"{monto:,.2f}"
    texto = texto.replace(",", "X").replace(".", ",").replace("X", ".")
    return f"${texto}"


def cargar_gastos():
    """Lee los gastos guardados en el archivo (si existe)."""
    gastos = []
    if os.path.exists(ARCHIVO):
        with open(ARCHIVO, newline="", encoding="utf-8") as archivo:
            for fila in csv.DictReader(archivo):
                fila["monto"] = float(fila["monto"])
                gastos.append(fila)
    return gastos


def guardar_gastos(gastos):
    """Guarda todos los gastos en el archivo."""
    with open(ARCHIVO, "w", newline="", encoding="utf-8") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=["descripcion", "categoria", "monto"])
        escritor.writeheader()
        escritor.writerows(gastos)


def pedir_monto():
    """Pide un monto hasta que la persona escriba un número válido."""
    while True:
        texto = input("Monto (sin puntos, ej: 15000 o 15000,50): $").strip()
        try:
            monto = float(texto.replace(",", "."))
        except ValueError:
            print("Escribí solo números, por ejemplo 15000 o 15000,50")
            continue
        if monto <= 0:
            print("El monto tiene que ser mayor a 0.")
            continue
        return monto


def agregar_gasto(gastos):
    descripcion = input("Descripción (ej: Supermercado): ").strip()
    categoria = input("Categoría (ej: Comida): ").strip().capitalize()
    monto = pedir_monto()
    gastos.append({"descripcion": descripcion, "categoria": categoria, "monto": monto})
    guardar_gastos(gastos)
    print("Gasto guardado.")


def ver_gastos(gastos):
    if not gastos:
        print("Todavía no cargaste gastos.")
        return
    print("\n--- Gastos cargados ---")
    for numero, gasto in enumerate(gastos, start=1):
        print(f"{numero}. {gasto['descripcion']} ({gasto['categoria']}): {formatear(gasto['monto'])}")
    total = sum(gasto["monto"] for gasto in gastos)
    print(f"TOTAL: {formatear(total)}")


def ver_total_por_categoria(gastos):
    if not gastos:
        print("Todavía no cargaste gastos.")
        return
    totales = {}
    for gasto in gastos:
        categoria = gasto["categoria"]
        totales[categoria] = totales.get(categoria, 0) + gasto["monto"]
    print("\n--- Total por categoría ---")
    for categoria, total in totales.items():
        print(f"{categoria}: {formatear(total)}")


def main():
    gastos = cargar_gastos()
    while True:
        print("\n=== CONTROL DE GASTOS ===")
        print("1. Agregar gasto")
        print("2. Ver gastos")
        print("3. Ver total por categoría")
        print("4. Salir")
        opcion = input("Elegí una opción: ").strip()

        if opcion == "1":
            agregar_gasto(gastos)
        elif opcion == "2":
            ver_gastos(gastos)
        elif opcion == "3":
            ver_total_por_categoria(gastos)
        elif opcion == "4":
            print("¡Hasta luego!")
            break
        else:
            print("Opción no válida, elegí un número del 1 al 4.")


if __name__ == "__main__":
    main()
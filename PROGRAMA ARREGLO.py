# Programa Arreglos.py
"""
Programa 1: Búsqueda en una matriz 3x3.
- Define una matriz 3x3 de enteros.
- Pide al usuario un número a buscar.
- Informa si lo encontró y en qué posición (fila, columna).
"""

# Definimos la matriz 3x3
MATRIZ = [
    [5, 8, 1],
    [4, 7, 2],
    [9, 0, 3]
]

# Función de búsqueda
def buscar_en_matriz(matriz, objetivo):
    """
    Devuelve (fila, columna) de la primera coincidencia o None si no se encuentra.
    """
    for i, fila in enumerate(matriz):          # recorremos las filas
        for j, valor in enumerate(fila):       # recorremos las columnas
            if valor == objetivo:
                return i, j
    return None

# Función principal
def main():
    print("Matriz 3x3:")
    for fila in MATRIZ:
        print(fila)

    # Pedimos un número
    try:
        x = int(input("Ingrese el número a buscar: "))
    except ValueError:
        print("Entrada no válida: debe ser un número entero.")
        return

    pos = buscar_en_matriz(MATRIZ, x)

    if pos is None:
        print(f"El valor {x} NO se encontró en la matriz.")
    else:
        i, j = pos
        print(
            f"El valor {x} se encontró en posición "
            f"(fila={i}, columna={j}) [índices 0-based] "
            f"→ (fila={i+1}, columna={j+1}) [1-based]."
        )

# Punto de entrada
if __name__ == "__main__":
    main()

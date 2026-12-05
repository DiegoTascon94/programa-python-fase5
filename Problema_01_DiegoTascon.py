# Nombre del estudiante: Diego Fernando Tascón López
# Grupo: 213022_628
# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA - Problema 1
"""Herramienta para evaluar el nivel de compromiso de sesiones de clientes.

Cada fila de la matriz tiene el formato:
[ID del cliente, Duración de la sesión (segundos), Número de clics]
"""

# R1: matriz con los datos iniciales de las sesiones
sesiones = [
    ["C001", 240, 12],   # Alto: más de 180 s y más de 8 clics
    ["C002", 45, 6],     # Bajo: menos de 60 s
    ["C003", 150, 2],    # Bajo: menos de 3 clics
    ["C004", 120, 5],    # Medio: no cumple Alto ni Bajo
    ["C005", 180, 9],    # Medio: 180 s no es mayor a 180 (caso límite)
    ["C006", 300, 8],    # Medio: 8 clics no es mayor a 8 (caso límite)
]


def clasificar_compromiso(duracion, clics):
    """Calcula la clasificación de compromiso de una sesión (R2).

    Parámetros:
        duracion (int): duración de la sesión en segundos.
        clics (int): número de clics realizados en la sesión.

    Retorna:
        str: "Alto", "Bajo" o "Medio".
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def mostrar_informe(matriz):
    """Recorre la matriz y muestra el ID y la clasificación de cada sesión (R3).

    Parámetros:
        matriz (list): lista de sesiones con el formato [ID, duración, clics].
    """
    print("=" * 52)
    print("     INFORME DE COMPROMISO DE SESIONES")
    print("=" * 52)
    print(f"{'ID Cliente':<12}{'Duración (s)':>14}{'Clics':>8}{'Compromiso':>14}")
    print("-" * 52)
    for sesion in matriz:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]
        clasificacion = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<12}{duracion:>14}{clics:>8}{clasificacion:>14}")
    print("=" * 52)


mostrar_informe(sesiones)

# Fase 5 – Evaluación Final POA · Problema 1

**Estudiante:** Diego Fernando Tascón López
**Grupo:** 213022_628
**Curso:** Fundamentos de Programación (213022) – Universidad Nacional Abierta y a Distancia (UNAD)

## Descripción del problema

Una matriz almacena las sesiones de clientes de una plataforma digital con el formato
`[ID del Cliente, Duración de la sesión (segundos), Número de clics]`.
El programa evalúa el nivel de compromiso de cada sesión y muestra un informe con la clasificación de cada cliente.

## Reglas de clasificación

| Clasificación | Condición |
|---|---|
| Alto | Duración > 180 segundos **y** clics > 8 |
| Bajo | Duración < 60 segundos **o** clics < 3 |
| Medio | Cualquier otro caso |

## Estructura del programa

- `sesiones`: matriz con los datos iniciales (6 sesiones, incluidos dos casos límite).
- `clasificar_compromiso(duracion, clics)`: función que aplica las reglas con `if / elif / else` y retorna la clasificación.
- `mostrar_informe(matriz)`: función que recorre la matriz con un ciclo `for` e imprime el informe.

## Cómo ejecutarlo

Requiere Python 3.

```bash
python Problema_01_DiegoTascon.py
```

## Salida esperada

```
====================================================
     INFORME DE COMPROMISO DE SESIONES
====================================================
ID Cliente    Duración (s)   Clics    Compromiso
----------------------------------------------------
C001                   240      12          Alto
C002                    45       6          Bajo
C003                   150       2          Bajo
C004                   120       5         Medio
C005                   180       9         Medio
C006                   300       8         Medio
====================================================
```

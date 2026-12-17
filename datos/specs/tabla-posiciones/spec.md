# Tabla de posiciones

**Módulo:** `datos/`
**Estado:** implementada

## Problema
Hoy `datos/` solo calcula goles por fecha. Falta consultar la tabla de posiciones del torneo a partir de `data/partidos.csv`.

## Decisiones
- Puntaje: 3 por victoria, 1 por empate, 0 por derrota.
- Columnas por fila: `(equipo, jugados, puntos, goles_favor, goles_contra, diferencia)`.
- Orden y desempate: `puntos` DESC, `diferencia` DESC, `goles_favor` DESC, `equipo` ASC.
- Partidos con goles `NULL` se ignoran; equipos sin partidos jugados no aparecen.
- Si no hay partidos jugados, devuelve `[]`.
- `python liga.py` imprime también la tabla de posiciones debajo de los goles por fecha.

## Historias de usuario

| ID | Como | Quiero | Para |
|---|---|---|---|
| HU-1 | organizador del torneo | consultar la tabla de posiciones actual | conocer puntaje y orden de los equipos |

## Criterios de aceptación

| ID | Historia | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-1 | HU-1 | partidos jugados con victorias, empates y derrotas | llamo a `posiciones(base)` | devuelve `(equipo, jugados, puntos, goles_favor, goles_contra, diferencia)` con puntaje 3/1/0 |
| CA-2 | HU-1 | equipos empatados en puntos | llamo a `posiciones(base)` | ordena por `puntos` DESC, `diferencia` DESC, `goles_favor` DESC y `equipo` ASC |
| CA-3 | HU-1 | partidos sin jugar (goles `NULL`) | llamo a `posiciones(base)` | ignora esos partidos y omite equipos sin partidos jugados |
| CA-4 | HU-1 | una base sin partidos jugados | llamo a `posiciones(base)` | devuelve `[]` |

## Fuera de alcance
- Columnas separadas de ganados, empatados y perdidos.
- Filtro por fecha o por equipo.

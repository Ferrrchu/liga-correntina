# Plan: Tabla de posiciones

**Módulo:** `datos/`
**Spec:** `spec.md`

## Archivo de código
- `datos/sql/posiciones.sql` (consulta SQL)
- `datos/liga.py` (función `posiciones` que delega en `consultar` e impresión en `__main__`)

## Enfoque
- Crear `sql/posiciones.sql` con un CTE que unifica resultados de local y visitante filtrando `goles_local IS NOT NULL AND goles_visitante IS NOT NULL`, agrupa por `equipo`, suma partidos jugados, puntos (`CASE`), goles a favor, en contra y diferencia, y ordena según los criterios de desempate.
- Agregar `posiciones(base: sqlite3.Connection) -> list[tuple]` en `liga.py` llamando a `consultar(base, "posiciones")`, e imprimir la tabla en el bloque `__main__`.

## Estándares que aplican
- SQL: archivo en `sql/posiciones.sql`, comentario `--` inicial de una línea, máximo 25 líneas, palabras clave en MAYÚSCULA, una cláusula por línea, columnas explícitas (sin `SELECT *`), alias con `AS`, `NULL` explícito.
- Python: `snake_case`, sin tildes/ñ en identificadores, type hints, docstring de una línea en español, ≤ 20 líneas por función, ≤ 150 por archivo, sin dependencias nuevas.
- Tests: `test_ca<N>_<frase>` en `datos/tests/test_liga.py` y E2E `@pytest.mark.e2e` en `datos/tests/test_e2e.py`.

## Riesgos y casos borde
- Mantener la consulta SQL dentro del límite estricto de 25 líneas respetando una cláusula por línea.
- Partido con un solo gol `NULL` (dato incompleto): filtrar ambos `goles_local IS NOT NULL AND goles_visitante IS NOT NULL`.

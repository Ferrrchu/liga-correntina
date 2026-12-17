# Revisión: Tabla de posiciones (`datos/specs/tabla-posiciones/`)

- **Historias de usuario:**
  - `HU-1`: **Cumplida** — probada por `test_hu1_tabla_de_posiciones_de_punta_a_punta` en `datos/tests/test_e2e.py`.
- **Criterios de aceptación:**
  - `CA-1`: **Cumplido** — `test_ca1_calcula_puntos_y_columnas` (`datos/tests/test_liga.py`).
  - `CA-2`: **Cumplido** — `test_ca2_desempata_por_diferencia_goles_y_equipo` (`datos/tests/test_liga.py`).
  - `CA-3`: **Cumplido** — `test_ca3_ignora_partidos_sin_jugar` (`datos/tests/test_liga.py`).
  - `CA-4`: **Cumplido** — `test_ca4_devuelve_vacio_sin_partidos_jugados` (`datos/tests/test_liga.py`).
- **T3 (prueba humana):** Marcada `[x]` en `tasks.md` antes de T4 (E2E).
- **Tareas en `tasks.md`:** T1–T5 todas marcadas `[x]` y coinciden con los archivos implementados y `spec.md` en estado `implementada`.
- **Casos borde sin test:**
  - Partido con un solo gol `NULL` (ej. `(2, None)`), listado en `plan.md` y contemplado en SQL, pero sin test unitario (CA-3 solo prueba `(None, None)`).
  - Tabla `partidos` completamente vacía (0 filas); CA-4 prueba solo partidos con goles `NULL`.
- **Código solo para pasar tests:** Ninguno detectado.
- **Cambios fuera de alcance:** Ninguno; todos los cambios están dentro de `datos/` y alineados a la spec.
- **Estándares (`docs/estandares/general.md` y `docs/estandares/datos.md`):**
  - **SQL (`posiciones.sql`):** Cumple todo (20/25 líneas, comentario `--` inicial en español, palabras clave en MAYÚSCULA, una cláusula por línea, columnas explícitas, alias con `AS`, `NULL` explícito).
  - **Python (`liga.py`):** Cumple (52/150 líneas, `snake_case`, type hints, docstring de una línea en español, `pathlib.Path`, sin dependencias nuevas, delega en `consultar`).
  - **Tests (`test_liga.py`, `test_e2e.py`):** Cumple nombres `test_ca<N>_*`, Dado/Cuando/Entonces, sin `if`/`for`, `@pytest.mark.e2e` y límites de archivo (82 y 24 / 200 líneas). **Observación menor:** `test_ca2_desempata_por_diferencia_goles_y_equipo` (`test_liga.py:37-57`) tiene **21 líneas**, superando por 1 el límite de 20 líneas por función de `general.md`.

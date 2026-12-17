# Datos: tabla de posiciones

**Pedido:** "Quiero la tabla de posiciones del torneo."

- Datos: `data/partidos.csv` (los goles vacíos son partidos sin jugar).
- Dónde: una consulta nueva `sql/posiciones.sql` y su función en `liga.py`.
- Ejemplo a seguir: `sql/goles_por_fecha.sql` y `tests/test_liga.py`.
- E2E: en `tests/`, marcado con `@pytest.mark.e2e`.

El pedido está incompleto a propósito: descubrí qué falta decidir.

Probar a mano: `python liga.py`

## Tabla de posiciones

- `sql/posiciones.sql` y `posiciones(base)` en `liga.py` calculan `(equipo, jugados, puntos, goles_favor, goles_contra, diferencia)` con puntaje 3/1/0, ignorando partidos sin jugar (`NULL`) y desempatando por diferencia, goles a favor y equipo.
- Tests unitarios: `python -m pytest -m "not e2e"` | E2E: `python -m pytest -m e2e` | A mano: `python liga.py`.

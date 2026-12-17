import sqlite3

from liga import cargar, goles_por_fecha, posiciones


def _base_con_partidos(filas: list[tuple]) -> sqlite3.Connection:
    """Crea una base SQLite en memoria con los partidos indicados."""
    base = sqlite3.connect(":memory:")
    base.execute(
        "CREATE TABLE partidos (fecha INTEGER, local TEXT, visitante TEXT,"
        " goles_local INTEGER, goles_visitante INTEGER)"
    )
    base.executemany("INSERT INTO partidos VALUES (?, ?, ?, ?, ?)", filas)
    return base


def test_suma_los_goles_de_los_partidos_jugados():
    assert goles_por_fecha(cargar()) == [(1, 10), (2, 8)]


def test_ca1_calcula_puntos_y_columnas():
    # Dado: partidos con victoria, empate y derrota
    base = _base_con_partidos([
        (1, "camba-cua", "alvear", 2, 0),
        (2, "alvear", "mandiyu", 1, 1),
    ])
    # Cuando: consulto la tabla de posiciones
    resultado = posiciones(base)
    # Entonces: devuelve columnas y puntajes 3/1/0 correctos
    assert resultado == [
        ("camba-cua", 1, 3, 2, 0, 2),
        ("mandiyu", 1, 1, 1, 1, 0),
        ("alvear", 2, 1, 1, 3, -2),
    ]


def test_ca2_desempata_por_diferencia_goles_y_equipo():
    # Dado: equipos empatados en puntos, diferencia y goles a favor
    base = _base_con_partidos([
        (1, "sportivo", "curupay", 3, 0),
        (1, "mandiyu", "alvear", 2, 1),
        (1, "camba-cua", "boca-unidos", 1, 0),
        (1, "river", "boca", 1, 1),
    ])
    # Cuando: consulto la tabla de posiciones
    resultado = posiciones(base)
    # Entonces: desempata por diferencia, goles a favor y equipo ascendente
    assert resultado == [
        ("sportivo", 1, 3, 3, 0, 3),
        ("mandiyu", 1, 3, 2, 1, 1),
        ("camba-cua", 1, 3, 1, 0, 1),
        ("boca", 1, 1, 1, 1, 0),
        ("river", 1, 1, 1, 1, 0),
        ("alvear", 1, 0, 1, 2, -1),
        ("boca-unidos", 1, 0, 0, 1, -1),
        ("curupay", 1, 0, 0, 3, -3),
    ]


def test_ca3_ignora_partidos_sin_jugar():
    # Dado: un partido jugado y partidos sin jugar (goles NULL)
    base = _base_con_partidos([
        (1, "camba-cua", "mandiyu", 1, 0),
        (2, "camba-cua", "alvear", None, None),
        (2, "curupay", "sportivo", None, None),
    ])
    # Cuando: consulto la tabla de posiciones
    resultado = posiciones(base)
    # Entonces: ignora los partidos NULL y omite equipos sin jugados
    assert resultado == [
        ("camba-cua", 1, 3, 1, 0, 1),
        ("mandiyu", 1, 0, 0, 1, -1),
    ]


def test_ca4_devuelve_vacio_sin_partidos_jugados():
    # Dado: solo partidos sin jugar
    base = _base_con_partidos([(1, "camba-cua", "mandiyu", None, None)])
    # Cuando: consulto la tabla de posiciones
    resultado = posiciones(base)
    # Entonces: devuelve lista vacia
    assert resultado == []

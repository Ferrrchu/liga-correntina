import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).parent.parent / "liga.py"


@pytest.mark.e2e
def test_el_script_corre_de_punta_a_punta():
    salida = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True, check=True)

    assert "Fecha 1: 10 goles" in salida.stdout


@pytest.mark.e2e
def test_hu1_tabla_de_posiciones_de_punta_a_punta():
    # Dado/Cuando: se ejecuta el script completo con data/partidos.csv
    salida = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True, check=True)
    # Entonces: muestra la tabla ordenada del primero al ultimo sin fecha 3
    assert "boca-unidos  PJ:2 PTS:4 GF:4 GC:1 DIF:+3" in salida.stdout
    assert "curupay      PJ:2 PTS:0 GF:0 GC:3 DIF:-3" in salida.stdout
    assert salida.stdout.index("boca-unidos") < salida.stdout.index("curupay")

"""Comprueba traductor.py desde fuera: le escribe una entrada y mira lo que imprime.

Uso: python pruebas.py [otro_archivo.py]
"""
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

VALIDAS = [
    ("440", "La4, 0 cents"),
    ("261.63", "Do4, 0 cents"),
    ("82.41", "Mi2, 0 cents"),
    ("450", "La4, +39 cents"),
    ("1000", "Si5, +21 cents"),
]
MALAS = ["0", "-5", "hola"]


def ejecutar(programa, texto):
    """Devuelve (salida, error). error es None si el programa no se ha roto."""
    try:
        r = subprocess.run(
            [sys.executable, str(programa)], input=texto, capture_output=True,
            encoding="utf-8", errors="replace", timeout=10,
            env={**os.environ, "PYTHONIOENCODING": "utf-8"},
        )
    except subprocess.TimeoutExpired:
        return "", "no termina (10 s)"
    error = r.stderr.strip().splitlines()
    # Si el programa vuelve a preguntar y ya no hay más texto, salta EOFError: no es un fallo.
    if r.returncode != 0 and not (error and error[-1].startswith("EOFError")):
        return r.stdout, error[-1] if error else f"código de salida {r.returncode}"
    return r.stdout, None


def probar_valida(programa, entrada, esperado):
    salida, error = ejecutar(programa, entrada + "\n")
    bien = error is None and re.search(r"(?<!\w)" + re.escape(esperado), salida)
    return bool(bien), f"{entrada} -> esperado «{esperado}»", error or salida.strip()


def probar_mala(programa, entrada):
    # Detrás va un 1000 por si el programa vuelve a preguntar.
    salida, error = ejecutar(programa, entrada + "\n1000\n")
    bien = error is None and "cents" not in salida.replace("Si5, +21 cents", "")
    return bien, f"{entrada} -> tiene que avisar sin romperse", error or salida.strip()


def main():
    programa = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("traductor.py")
    if not programa.exists():
        print(f"No existe {programa.name}. Créalo primero.")
        return 1
    with ThreadPoolExecutor(4) as hilos:
        tareas = [hilos.submit(probar_valida, programa, e, s) for e, s in VALIDAS]
        tareas += [hilos.submit(probar_mala, programa, e) for e in MALAS]
        resultados = [t.result() for t in tareas]
    for bien, caso, detalle in resultados:
        print(f"[{'BIEN' if bien else 'MAL'}] {caso}\n       salió: {detalle or '(nada)'}")
    aciertos = sum(r[0] for r in resultados)
    print(f"\n{aciertos} de {len(resultados)}. En las malas, mira tú si el aviso se entiende.")
    return 0 if aciertos == len(resultados) else 1


if __name__ == "__main__":
    sys.exit(main())

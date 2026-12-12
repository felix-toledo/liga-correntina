"""Módulo para cargar y consultar partidos de la liga de fútbol local."""

import csv
import sqlite3
from pathlib import Path

RAIZ = Path(__file__).parent


def cargar(ruta_csv=RAIZ / "data" / "partidos.csv"):
    """Carga el CSV en una base SQLite en memoria."""
    base = sqlite3.connect(":memory:")
    base.execute(
        "CREATE TABLE partidos (fecha INTEGER, local TEXT, visitante TEXT,"
        " goles_local INTEGER, goles_visitante INTEGER)"
    )
    with open(ruta_csv, encoding="utf-8", newline="") as archivo:
        filas = [
            (
                int(f["fecha"]),
                f["local"],
                f["visitante"],
                int(f["goles_local"]) if f["goles_local"] else None,
                int(f["goles_visitante"]) if f["goles_visitante"] else None,
            )
            for f in csv.DictReader(archivo)
        ]
    base.executemany("INSERT INTO partidos VALUES (?, ?, ?, ?, ?)", filas)
    return base


def consultar(base, nombre):
    """Ejecuta sql/<nombre>.sql y devuelve las filas."""
    sql = (RAIZ / "sql" / f"{nombre}.sql").read_text(encoding="utf-8")
    return base.execute(sql).fetchall()


def goles_por_fecha(base):
    """Devuelve los goles totales por cada fecha."""
    return consultar(base, "goles_por_fecha")


def posiciones(base):
    """Devuelve la tabla de posiciones con estadísticas de los equipos."""
    return consultar(base, "posiciones")


if __name__ == "__main__":
    for fecha, goles in goles_por_fecha(cargar()):
        print(f"Fecha {fecha}: {goles} goles")
    print("\nTabla de Posiciones:")
    for equipo, pj, pg, pe, pp, gf, gc, dif, pts in posiciones(cargar()):
        print(f"{equipo}: PJ {pj}, PG {pg}, PE {pe}, PP {pp}, GF {gf}, GC {gc}, DIF {dif}, PTS {pts}")


"""Pruebas unitarias para las consultas y operaciones de la liga de fútbol."""

from liga import cargar, goles_por_fecha, posiciones


def test_suma_los_goles_de_los_partidos_jugados():
    assert goles_por_fecha(cargar()) == [(1, 10), (2, 8)]


def test_ca1_calcula_estadisticas_de_equipos():
    # Dado una base cargada con los partidos jugados
    base = cargar()

    # Cuando se consulta la tabla de posiciones
    tabla = posiciones(base)

    # Entonces el puntero boca-unidos tiene las estadísticas correctas (pj, pg, pe, pp, gf, gc, dif, pts)
    puntero = tabla[0]
    assert puntero == ("boca-unidos", 2, 1, 1, 0, 4, 1, 3, 4)


def test_ca2_ordena_por_puntos_diferencia_y_goles():
    # Dado una base con partidos disputados y empates en puntos
    base = cargar()

    # Cuando se consulta la tabla de posiciones
    tabla = posiciones(base)

    # Entonces el orden desempata por puntos, diferencia de gol, goles a favor y nombre
    equipos_ordenados = [
        tabla[0][0],
        tabla[1][0],
        tabla[2][0],
        tabla[3][0],
        tabla[4][0],
        tabla[5][0],
        tabla[6][0],
        tabla[7][0],
    ]
    assert equipos_ordenados == [
        "boca-unidos",
        "sportivo",
        "camba-cua",
        "mandiyu",
        "alvear",
        "boca",
        "river",
        "curupay",
    ]


def test_ca3_ignora_partidos_no_jugados():
    # Dado una base con partidos no jugados con goles vacíos en la fecha 3
    base = cargar()

    # Cuando se consulta la tabla de posiciones
    tabla = posiciones(base)

    # Entonces ningún equipo contabiliza partidos no jugados en sus partidos disputados
    primer_equipo = tabla[0]
    ultimo_equipo = tabla[7]
    assert primer_equipo[1] == 2
    assert ultimo_equipo[1] == 2

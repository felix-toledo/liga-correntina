# Tabla de posiciones

**Módulo:** datos
**Estado:** implementada

## Problema
El torneo de la liga necesita visualizar la tabla de posiciones con puntos y estadísticas calculadas a partir de los partidos disputados para determinar las ubicaciones de los equipos.

## Decisiones
- Sistema de puntuación estándar: 3 puntos por victoria, 1 por empate y 0 por derrota.
- Columnas de la tabla: `equipo`, `pj`, `pg`, `pe`, `pp`, `gf`, `gc`, `dif`, `pts`.
- Criterio de desempate: `pts` DESC, `dif` DESC, `gf` DESC, `equipo` ASC.
- Partidos sin jugar (con goles vacíos / `NULL`): se ignoran en el cálculo.
- Ejecución directa: `liga.py` imprime la tabla de posiciones por consola.

## Historias de usuario
Máximo 2. Lo que prueba el E2E al final: una prueba por historia.

| ID | Como | Quiero | Para |
|---|---|---|---|
| HU-1 | Aficionado de la liga | Ver la tabla de posiciones con estadísticas completas | Conocer el rendimiento y ubicación de cada equipo |

## Criterios de aceptación
Máximo 4. Cada uno pertenece a una historia y lo prueba un test e2e

| ID | Historia | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-1 | HU-1 | Partidos jugados con goles registrados | Se consulta la tabla de posiciones | Se calculan correctamente pj, pg, pe, pp, gf, gc, dif y pts para cada equipo |
| CA-2 | HU-1 | Equipos con igual puntaje pero distinta diferencia de gol o goles a favor | Se consulta la tabla de posiciones | Se ordenan por pts DESC, dif DESC, gf DESC y nombre de equipo ASC |
| CA-3 | HU-1 | Partidos programados sin goles registrados (NULL) | Se consulta la tabla de posiciones | Se ignoran esos partidos y no alteran los partidos jugados ni los puntos |

## Fuera de alcance
- Historial de enfrentamientos directos entre equipos empatados.
- Sanciones disciplinarias o quita de puntos administrativa.

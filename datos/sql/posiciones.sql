SELECT
    equipo,
    SUM(pj) AS pj,
    SUM(pg) AS pg,
    SUM(pe) AS pe,
    SUM(pp) AS pp,
    SUM(gf) AS gf,
    SUM(gc) AS gc,
    SUM(gf - gc) AS dif,
    SUM(pts) AS pts
FROM (
    SELECT
        local AS equipo,
        1 AS pj,
        CASE WHEN goles_local > goles_visitante THEN 1 ELSE 0 END AS pg,
        CASE WHEN goles_local = goles_visitante THEN 1 ELSE 0 END AS pe,
        CASE WHEN goles_local < goles_visitante THEN 1 ELSE 0 END AS pp,
        goles_local AS gf,
        goles_visitante AS gc,
        CASE
            WHEN goles_local > goles_visitante THEN 3
            WHEN goles_local = goles_visitante THEN 1
            ELSE 0
        END AS pts
    FROM partidos
    WHERE goles_local IS NOT NULL
    UNION ALL
    SELECT
        visitante AS equipo,
        1 AS pj,
        CASE WHEN goles_visitante > goles_local THEN 1 ELSE 0 END AS pg,
        CASE WHEN goles_visitante = goles_local THEN 1 ELSE 0 END AS pe,
        CASE WHEN goles_visitante < goles_local THEN 1 ELSE 0 END AS pp,
        goles_visitante AS gf,
        goles_local AS gc,
        CASE
            WHEN goles_visitante > goles_local THEN 3
            WHEN goles_visitante = goles_local THEN 1
            ELSE 0
        END AS pts
    FROM partidos
    WHERE goles_local IS NOT NULL
)
GROUP BY equipo
ORDER BY pts DESC, dif DESC, gf DESC, equipo ASC;

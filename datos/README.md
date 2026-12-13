# Datos: tabla de posiciones

**Pedido:** "Quiero la tabla de posiciones del torneo."

- Datos: `data/partidos.csv` (los goles vacíos son partidos sin jugar).
- Dónde: consulta SQL `sql/posiciones.sql` y su función en `liga.py`.
- Ejemplo a seguir: `sql/goles_por_fecha.sql` y `tests/test_liga.py`.
- E2E: en `tests/`, marcado con `@pytest.mark.e2e`.

## Funcionalidad nueva
Se agregó la tabla de posiciones con estadísticas completas (`pj`, `pg`, `pe`, `pp`, `gf`, `gc`, `dif`, `pts`) y desempate por puntos, diferencia de gol, goles a favor y nombre de equipo.

Probar a mano: `python liga.py`


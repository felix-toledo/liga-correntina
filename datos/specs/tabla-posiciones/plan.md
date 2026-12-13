# Plan: Tabla de posiciones

**Módulo:** datos
**Spec:** `spec.md`

## Archivo de código
Ruta del único archivo de código que se toca (según el estándar del módulo):
- `datos/liga.py` (y consulta auxiliar en `datos/sql/posiciones.sql`)

## Enfoque
- Crear `sql/posiciones.sql` uniendo resultados locales y visitantes con `UNION ALL` y `CASE` para calcular victorias, empates, derrotas, goles y puntos.
- Agregar en `liga.py` la función `posiciones(base)` con type hints y docstring de una línea.
- Actualizar el bloque de ejecución de `liga.py` para mostrar la tabla formateada.

## Estándares que aplican
- Nombres en snake_case y constantes en UPPER_SNAKE_CASE.
- Consulta SQL con palabras clave en MAYÚSCULAS, alias con `AS`, `WHERE goles_local IS NOT NULL`, sin `SELECT *` y en menos de 25 líneas.
- Comentarios y docstrings en español; encabezado explicativo al inicio de archivos.
- Type hints en funciones nuevas y máximo 20 líneas por función.

## Riesgos y casos borde
- Tratar explícitamente los partidos no jugados filtrando `goles_local IS NOT NULL`.
- Desempates ordenados consistentemente por `pts DESC, dif DESC, gf DESC, equipo ASC`.

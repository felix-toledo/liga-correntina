# Revisión de Entrega — Módulo `datos` (SDD)

## Resumen de la implementación
- **Estándares:** Se agregaron estándares personalizados para el módulo en `docs/estandares/datos.md`.
- **Especificación y Plan:** Se documentaron la especificación (`spec.md`), el plan técnico (`plan.md`) y las tareas (`tasks.md`) en `datos/specs/tabla-posiciones/`.
- **Código y SQL:** Se implementó la consulta de tabla de posiciones en `datos/sql/posiciones.sql` y la lógica en `datos/liga.py`, contemplando criterios de desempate y partidos sin goles (`NULL`).
- **Documentación:** Se actualizó `datos/README.md` y se marcó `spec.md` como implementada.

## Verificación y Pruebas
- Se ejecutaron los tests unitarios y E2E con `python -m pytest` dentro de `datos/`, pasando las 5 pruebas en verde (`5 passed`).

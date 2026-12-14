# Ensayo sintético de T1 (2026-12-14)

> **Esto es un ensayo, no evidencia.** No hubo trainers reales. Las 10 planillas, los 10 "trainers" que dictaron la clave y la corrida del convertidor los hizo la misma IA, que además sabía cómo había armado cada planilla. Todo es `synthetic`: sirve para practicar la prueba y encontrarle agujeros, no mueve ninguna creencia.

- `planillas/`: 10 planillas inventadas (`.xlsx`), armadas con los arreglos caseros que aparecen en las entrevistas del ensayo: la pestaña nueva primero, un archivo por alumno, un archivo por fase, fórmulas con %RM, abreviaturas, colores con significado, pestañas copiadas. Son inventadas, por eso pueden estar en el repo (las reales no).
- `claves.md`: la rutina correcta que "dictó" cada trainer simulado, cerrada antes de correr.
- `salidas.md`: lo que devolvió el prompt fijo de `../prompt.md` para cada planilla, sin ajustarlo.
- `captura.md`: la comparación y el resultado contra el umbral.

Cómo se leyó cada planilla: valores de las celdas pestaña por pestaña, sin colores (como las lee una extracción de texto común). P04 se generó sin macros reales: simula un `.xlsm` con fórmulas.

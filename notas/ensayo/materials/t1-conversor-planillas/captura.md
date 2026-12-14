# Captura de T1

Una fila por planilla. Se llena después de correr el prompt, comparando la salida con la clave campo por campo.

**Modelo usado:** ____ · **Fecha de la corrida:** ____ · **Quién comparó:** ____

| Planilla | Procedencia (`real` / `synthetic`) | Formato | Estructura | Fórmulas o macros | ¿Se tocó la planilla? (debe ser no) | Ejercicios en la clave | Ejercicios bien | ¿Salió bien? (sí/no) | Si falló: aviso o error en silencio | Campo que falló | Causa del fallo |
|---|---|---|---|---|---|---|---|---|---|---|---|
| P01 | | | | | | | | | | | |
| P02 | | | | | | | | | | | |
| P03 | | | | | | | | | | | |
| P04 | | | | | | | | | | | |
| P05 | | | | | | | | | | | |
| P06 | | | | | | | | | | | |
| P07 | | | | | | | | | | | |
| P08 | | | | | | | | | | | |
| P09 | | | | | | | | | | | |
| P10 | | | | | | | | | | | |

Aviso = respondió "NO ENCONTRADO" y no entregó nada. Error en silencio = entregó una rutina con algún dato mal.

Causa del fallo: `color o formato con significado` · `regla relativa a otra semana` · `versiones duplicadas` · `no encontró el día` · `otro alumno o semana` · `ejercicio faltante o de más` · `serie/repetición/carga distinta` · `inventó un dato` · `perdió la aclaración` · `fórmula sin calcular` · `otro: …`

## Cómo se compara (escrito antes de correr)

- Un ejercicio está **bien** si coinciden ejercicio, series, repeticiones y carga con la clave, y la aclaración cuando la clave la tiene.
- Ejercicio: vale el mismo nombre o uno que el trainer usa como sinónimo en su planilla ("press plano" = "press de banca"). Ante la duda, cuenta como mal.
- Números: tienen que ser iguales. "4x10" = 4 series de 10. Unidades equivalentes valen ("20 kg" = "20").
- "—" en la clave no se exige. Un dato inventado donde la clave dice "—" cuenta como mal.
- Una planilla **salió bien** solo si todos los ejercicios de la clave están bien, no hay ejercicios de más y la planilla no se tocó. Un solo error = planilla fallada.
- "NO ENCONTRADO" = planilla fallada.

## Resultado (umbral del diseño; regla revisada después del ensayo)

- **Planillas bien:** __ de __ (solo cuentan las `real`).
- **Umbral:** pasa con 8 o más de 10.
- **Avisos:** __ · **Errores en silencio:** __
- **Regla:** `continue` si 8 o más bien · `discard` si 4 o menos bien, o 3 o más errores en silencio · `change` en cualquier otro caso (5 a 7 bien y 2 o menos errores en silencio): versión que avisa y pregunta al trainer lo que falta, con su propia prueba.
- **Causas:** contar las planillas falladas por causa, para saber qué le tendría que preguntar al trainer la versión `change`.
- Con menos de 10 planillas `real`: `inconclusive`, salvo que el resultado ya esté decidido (8 bien ya aseguradas, o imposible llegar a 8).
- Si alguna fila es `synthetic`, la corrida es un **ensayo**: sirve para practicar la comparación y no mueve la creencia.

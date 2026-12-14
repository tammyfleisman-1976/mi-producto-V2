# Captura de T1 — ensayo sintético

**Modelo usado:** Claude (la misma IA que armó las planillas) · **Fecha de la corrida:** 2026-12-14 · **Quién comparó:** la IA, con las reglas de `../captura.md`

| Planilla | Procedencia | Formato | Estructura | Fórmulas o macros | ¿Se tocó la planilla? | Ejercicios en la clave | Ejercicios bien | ¿Salió bien? | Campo que falló | Tipo de fallo |
|---|---|---|---|---|---|---|---|---|---|---|
| P01 | synthetic | xlsx | una hoja con todo | no | no | 4 | 4 | sí | — | — |
| P02 | synthetic | xlsx | un archivo por alumno + pestañas por semana (la nueva primero) | no | no | 3 | 3 | sí | — | — |
| P03 | synthetic | xlsx | pestañas por semana, alumnos apilados (celdas combinadas) | no | no | 4 | 4 | sí | — | — |
| P04 | synthetic | xlsm (simulado) | hoja de plan + hoja de RM | sí (%RM) | no | 4 | 4 | sí | — | — |
| P05 | synthetic | xlsx | una hoja, ejercicio y carga en la misma celda | no | no | 3 | 3 | sí | — | — |
| P06 | synthetic | xlsx | una hoja con todo | no | no | 4 | 3 | no | aclaración (superserie) | perdió la aclaración (el dato estaba en un color) |
| P07 | synthetic | xlsx | pestañas por semana | no | no | 4 | 0 | no | todo el día | NO ENCONTRADO (otro: semana escrita como regla relativa a la anterior) |
| P08 | synthetic | xlsx | un archivo por alumno, días en columnas | no | no | 3 | 3 | sí | — | — |
| P09 | synthetic | xlsx | un archivo por alumno, pestañas por fase | no | no | 3 | 3 | sí | — | — |
| P10 | synthetic | xlsx | pestañas duplicadas por versión | no | no | 4 | 0 | no | todo el día | NO ENCONTRADO (otro: dos versiones vigentes posibles) |

Notas de comparación: en P05, "Sent búlg" y "c/p" son las abreviaturas del propio trainer en su planilla y se aceptaron como sinónimos de la clave, según la regla. 

## Resultado

- **Planillas bien:** 7 de 10, todas `synthetic`. Planillas `real`: 0.
- **Contra el umbral (8 de 10):** no llega. Pero como no hay ninguna `real`, el resultado de la prueba es `inconclusive`: es un ensayo y no decide nada sobre A2.
- **Concentración de fallos por estructura:** las 3 falladas tienen estructuras distintas (una hoja con todo, pestañas por semana, pestañas por versión). No se concentran, pero tampoco están "repartidas entre todas".

## Lo que el ensayo encontró en la prueba (para corregir antes de la corrida real)

1. **La regla tiene un hueco.** Con 5 a 7 bien y fallos que no se concentran en una estructura ni están en todas, no dice qué hacer. Este ensayo cae justo ahí.
2. **Los fallos se agrupan por causa, no por estructura.** Las tres falladas tienen información que no está en el valor de las celdas: un color, una regla relativa ("+2,5 en los básicos") y versiones duplicadas. Conviene que la regla mire la causa del fallo.
3. **"NO ENCONTRADO" cuenta igual que un error.** En P07 y P10 el convertidor no mandó nada en vez de mandar una versión equivocada, que es justo el problema que A2 quiere evitar. La regla podría separar "falló en silencio" de "avisó que no pudo".
4. **Las claves salen de lo que dice el trainer, y en P10 el propio trainer tiene dos versiones.** Conviene preguntarle, al pedir la clave, si en la planilla hay copias o pestañas viejas.
5. **Sesgo del ensayo:** la misma IA armó las planillas, dictó las claves y corrió el convertidor. Con planillas reales los fallos pueden ser otros.

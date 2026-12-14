# Material de T1: leer planillas reales sin tocarlas (`conversor-planillas`)

> Ensayo. Prueba diseñada en `notas/ensayo/solution-tests.md` (T1). Este material no cambia la señal ni el umbral: si algo no se puede medir así, la prueba vuelve a `/design-solution-tests`.

**Creencia:** el convertidor lee, sin que el trainer reacomode nada, al menos 8 de cada 10 planillas reales del segmento.
**Qué hace observable:** cuántas de 10 planillas, tal como están, dan la rutina de un día correcta y completa frente a lo que dijo su trainer. Lo ve quien corre la prueba (dueño: tech), no el trainer.

## Piezas y orden de uso

1. `reclutamiento.md`: el mensaje a los trainers del opt-in de la encuesta (R2 = sí).
2. `set-de-entrada.md`: cómo juntar, anonimizar y guardar las 10 planillas.
3. `clave.md`: la ficha que completa cada trainer con la rutina correcta, **antes** de correr nada.
4. `prompt.md`: el prompt de conversión, fijo para las 10 planillas.
5. `captura.md`: qué se anota por planilla, cómo se compara y cómo se calcula el resultado.

## Lo que queda afuera a propósito

El envío por WhatsApp, la imagen final, cualquier pantalla para el trainer o el alumno, y ajustar el prompt planilla por planilla. Se prueba solo la lectura.

## Ojo con los datos

Las planillas y las claves **no se suben al repo**: pueden tener datos de salud de alumnos (Ley 25.326). Se guardan fuera de git; en el repo solo queda la captura, con ids (P01…P10) y sin nombres.

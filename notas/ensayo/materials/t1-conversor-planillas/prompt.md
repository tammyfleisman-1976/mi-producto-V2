# Prompt de conversión (fijo)

Se usa **el mismo texto para las 10 planillas**. Solo cambian el archivo adjunto y las dos variables entre llaves, que salen de la clave. Si una planilla no sale, no se corrige el prompt: se anota como fallada.

**Modelo:** el mismo para todas (anotar cuál en la captura). Una sola corrida por planilla.

---

Te adjunto la planilla de rutinas de un personal trainer, tal como la usa. No la modifiques ni le pidas al trainer que la cambie.

Necesito la rutina de entrenamiento de **{alumno}** para el día **{día}**, como la seguiría el alumno en el gimnasio.

Devolvé solo esto, sin comentarios antes ni después:

1. Una tabla con estas columnas: Ejercicio | Series | Repeticiones (o tiempo) | Carga | Aclaración. Una fila por ejercicio, en el orden de la planilla.
2. Debajo, una línea "Notas del día:" con lo que la planilla diga para ese día además de los ejercicios (descanso, calentamiento, circuito). Si no hay nada, "Notas del día: —".

Reglas:
- Copiá los valores como están en la planilla. Si una celda tiene una fórmula, usá el valor calculado.
- Si un dato no está en la planilla, poné "—". No lo inventes ni lo completes con lo habitual.
- Si no encontrás al alumno o al día, o la planilla es ambigua, respondé solo "NO ENCONTRADO: " y el motivo en una línea.

---

**Por qué devuelve una tabla y no una imagen:** la prueba mide la lectura. Pasar la tabla a imagen es un paso posterior que no cambia si la rutina salió bien o mal, y queda afuera a propósito.

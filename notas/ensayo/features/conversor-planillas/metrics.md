---
created: 2026-12-16 21:35
spec: notas/ensayo/features/conversor-planillas/spec.md
exposure-plan: notas/ensayo/features/conversor-planillas/exposure-plan.md
level: Nivel 1 — El trainer ve la rutina del día de cada alumno
status: analyzed
---

# Métricas de: Convertidor de planillas — la rutina del día por WhatsApp

> Ensayo. Igual que la spec y el plan, este archivo vive en `notas/ensayo/`: la evidencia de usuarios es sintética y las creencias del convertidor no están registradas en `docs/product/overview.md`. Ningún resultado de este nivel anota una creencia hasta que se registren. No actualiza `tree.md`.
>
> **Condición previa sin cumplir:** el Nivel 1 no se abre hasta que T1 se corra con 10 planillas reales (`notas/ensayo/solution-tests.md`). Estas métricas se fijan antes, para que la meta no se mueva después de ver datos.

## Audiencia objetivo

Los 4 a 5 trainers del Nivel 1: trainers independientes de Argentina con 10 a 50 alumnos (segmento de `overview.md`), cuyos alumnos entrenan sin ellos (online, en turnos rotativos o en su casa), reclutados entre los entrevistados de la creencia 1 y con una sola sesión de acompañamiento para conectar la planilla (audiencia del Nivel 1 en el plan de exposición).

- Cuenta solo el trainer, que es quien inicia. Los alumnos no son participantes en este nivel porque no reciben nada; vuelven a contar en el Nivel 2.
- La unidad de algunas señales es "rutina del día × alumno", pero el denominador de las cuatro métricas es el trainer.
- Tamaño: 4 a 5. Todo se lee en conteos ("4 de 5"), no en porcentajes.

## Frecuencia esperada

Varias veces por semana: cada día en que entrena alguno de sus alumnos, el trainer recibe esa mañana las imágenes del día. Con alumnos repartidos en la semana, son casi todos los días hábiles. `assumption`: sale de personas y del recorrido de la spec, todo sintético (Romina Sosa entrena 3 veces por semana; Lucía Benítez ajusta la planilla dos tardes por semana; "domingo o martes" en el recorrido). La ventana de `retention` es el día con envíos, dentro de la semana que dura el nivel.

## Acquisition
- **Signal:** el trainer recibe en su WhatsApp la rutina del día de al menos un alumno (estado "entregado").
- **Expanded definition:** cada trainer de la cohorte con al menos una planilla conectada y una imagen entregada. Conectar la planilla no alcanza, porque eso se hace con el equipo en la sesión de acompañamiento. Recibir solo avisos, sin ninguna imagen, no cuenta.
- **Calculation:** trainers con ≥1 imagen entregada / trainers de la cohorte, en los 2 primeros días con envíos.
- **Target:** 5 de 5 (100%) · **Why:** la audiencia está reclutada y conecta acompañada. Un trainer sin ninguna imagen tiene una planilla que no se pudo leer en absoluto, que es el fallo de factibilidad. Con menos de 4 de 5, el criterio de avance ya es imposible.
- **Events needed:**
  - `planilla_conectada`: trainer_id, formato (sheets/excel), estructura (archivo por alumno / varios alumnos), timestamp
  - `alumno_configurado`: trainer_id, alumno_id, días de entrenamiento
  - `rutina_dia_enviada_trainer`: trainer_id, alumno_id, fecha_rutina, version_planilla (fecha de última edición), estado de WhatsApp (sent/delivered/read), timestamp
  - `aviso_enviado`: trainer_id, alumno_id, motivo (pestaña ambigua, color, regla relativa, celda ilegible), timestamp

## Activation
- **Signal:** el trainer contesta cada imagen del día con un botón de WhatsApp: "La mandaría así" o "Tiene un error" (y en ese caso, qué campo: ejercicio, series, repeticiones, carga o aclaración).
- **Expanded definition:** cada trainer de la cohorte que recibió al menos 10 rutinas del día en la semana. Con menos, se informa aparte y queda fuera del denominador.
- **Signal threshold:** cuenta el trainer que cumple las tres condiciones: (1) marca "La mandaría así" en 8 o más de cada 10 rutinas del día que recibió, con las no marcadas contadas como no aprobadas; (2) no tiene ningún dato equivocado sin aviso; (3) no reacomodó la planilla para que la conversión saliera bien. · **Why:** es la creencia del Nivel 1 ("la daría por buena sin cambiar nada de su planilla") y la cláusula de refutación de la hipótesis ("menos de 8 de cada 10 se leen bien sin que el trainer las reacomode"). T1 usa el mismo corte. Un error sin aviso basta para descalificar porque mandarle al alumno un dato equivocado sin avisar es el problema que la feature quiere resolver. · **Excludes:** rutinas que salieron bien después de un cambio de estructura de la planilla (pestañas renombradas, columnas movidas, nombres de ejercicio reescritos), aunque los cambios de contenido sí valen; rutinas que llegaron con aviso, que cuentan como no aprobadas igual que en T1; rutinas sin marcar.
- **Calculation:** trainers que cumplen las tres condiciones / trainers de la cohorte con ≥10 rutinas recibidas, en la semana del nivel.
- **Target:** 4 de 5 (80%) · **Why:** es el criterio de avance del plan. Alarma aparte: 2 o más trainers con un dato equivocado sin aviso es el criterio de frenar, aunque `activation` llegue a la meta.
- **Events needed:** los de `acquisition`, más:
  - `rutina_dia_marcada`: trainer_id, alumno_id, fecha_rutina, version_planilla, marca (`mandaria_asi` / `tiene_error`), timestamp
  - `error_reportado`: trainer_id, alumno_id, fecha_rutina, campo (ejercicio/series/reps/carga/aclaración), `tuvo_aviso` (sí/no), clasificado_por (trainer/equipo)
  - `planilla_cambio_estructura`: trainer_id, tipo (pestaña nueva o renombrada, columnas movidas, nombres de ejercicio cambiados), timestamp
- **Approximations and limits:**
  - La condición (3) es una aproximación: el producto detecta cambios de estructura, pero no sabe por qué se hicieron. El equipo los confirma con una pregunta al trainer al cierre de la semana.
  - El trainer es el juez: un dato equivocado que no ve no queda registrado. Opcional: el equipo revisa contra la planilla una rutina por trainer por día.

## Retention
- **Signal:** el trainer marca al menos una rutina del día en un día con envíos, con el día de envío como ventana.
- **Expanded definition:** trainer que cumple `activation` y marcó rutinas en al menos 4 de cada 5 días con envíos de la semana, con uno de los dos últimos días con envíos entre ellos. Los días en que solo hubo avisos cuentan como días con envíos.
- **Retention curve:** una cohorte, la de los trainers con su primera imagen en los 2 primeros días. Para cada día de envío, del 1 al 7, se mide la parte de la cohorte que marcó al menos una rutina. La lectura es direccional: una semana y 5 trainers no alcanzan para ver si la curva se aplana.
- **Calculation:** trainers que cumplen `activation` y marcaron en ≥80% de sus días con envíos (incluido uno de los dos últimos) / trainers de la cohorte.
- **Target:** 4 de 5 · **Why:** mirar la rutina del día es el único uso del Nivel 1. Si el trainer deja de marcar a mitad de semana, `activation` sale baja por cansancio y no por mala lectura, y es una primera señal de que la tanda diaria es una carga. Se espera que nadie que obtuvo valor abandone en una semana.
- **Events needed:** los anteriores, más `tanda_diaria_enviada`: trainer_id, fecha, rutinas_del_dia, avisos_del_dia.
- **Limit:** marcar existe solo en el Nivel 1. La retención que importa a largo plazo, que el trainer siga actualizando solo su planilla, se mide desde el Nivel 3.

## Satisfaction
- **Instrument:** CSAT por WhatsApp, enviado por el servicio · **Question:** "Del 1 al 5, ¿qué tan conforme estás con la rutina del día que te llegó esta semana de cada alumno?", seguida de una abierta, "¿Qué cambiarías?", que no entra en el cálculo · **When it shows:** día 7, después del último envío y antes de la conversación de cierre con el equipo; una sola vez por trainer · **Cut:** 4 o 5
- **Expanded definition:** cada trainer de la cohorte. Quien no responde cuenta como no satisfecho en el valor AARS. No se infiere de las marcas de "La mandaría así".
- **Calculation:** trainers con 4 o 5 / trainers de la cohorte. La tasa de respuesta y la proporción entre quienes respondieron se informan aparte.
- **Target:** 4 de 5 · **Why:** coherente con `activation`. Un trainer que obtiene valor pero no está conforme es la señal de usuario cautivo que conviene ver antes del Nivel 2. Sesgo: trainers reclutados y acompañados por el equipo pueden puntuar por cortesía, así que la lectura se marca como optimista.
- **Events needed:**
  - `csat_enviado`: trainer_id, fecha
  - `csat_respondido`: trainer_id, puntaje (1–5), comentario, timestamp

## Business metrics

No hay sponsor declarado en `overview.md`. Estas son las creencias `[viability]` tal como están declaradas:
- [product] [viability] Ese trainer pagaría una suscripción mensual equivalente, como mínimo, al valor de una clase individual con un alumno. (creencia 3: se refuta si menos de 3 de cada 10 que terminan el piloto pagan de verdad el primer mes).
- [opportunity: rutinas-a-mano] [viability] Un trainer que deja de perder ese tiempo sigue pagando la suscripción al tercer mes. (creencia 4).
- Propuesta, sin registrar (ensayo): [feature: conversor-planillas] [viability] El trainer paga por el convertidor aunque su contenido siga en la planilla.

Ninguna se lee en el Nivel 1: el plan ofrece el pago (T3) al terminar el Nivel 2.

## Exposure plan reconciliation

- **Avanzar — al menos 4 de 5 trainers marcan "la mandaría así" 8 o más de cada 10 rutinas del día:** lo lee `activation`, condición (1), meta 4 de 5.
- **Avanzar — ningún dato equivocado sin aviso:** lo lee `activation`, condición (2) (`error_reportado` con `tuvo_aviso` = no).
- **Frenar — 2 o más trainers encuentran un dato equivocado sin aviso:** alarma de `activation`. Se cuenta aparte y frena aunque `activation` llegue a la meta.
- **Mantener — 1 solo trainer encuentra un dato equivocado sin aviso:** lo lee la misma alarma de `activation` (`error_reportado` con `tuvo_aviso` = no, contado por trainer). No avanza ni frena: el nivel sigue solo para el trainer una semana más mientras se corrige el fallo.
- **Frenar — la mayoría tiene que cambiar su planilla:** lo lee `activation`, condición (3) (`planilla_cambio_estructura` confirmado con el trainer). Frena con 3 o más de 5.
- **Condición previa (T1 con 10 planillas reales):** ninguna métrica la lee. Es una prueba aparte que habilita el nivel.
- **Decisión pendiente si T1 da `change` (5 a 7 de 10):** el plan abre el Nivel 1 "con los avisos como parte central" pero no cambia el criterio de avance. Con las rutinas con aviso contadas como no aprobadas, 8 de 10 queda casi inalcanzable. Antes de abrir, hay que decidir si las rutinas con aviso que el trainer responde cuentan como aprobadas. Si cambia, se registra en `docs/product/corrections.md`.
- `acquisition`, `retention` y `satisfaction` no tienen un criterio del plan. Son lecturas sumadas que cuidan la de `activation`, no la reemplazan.

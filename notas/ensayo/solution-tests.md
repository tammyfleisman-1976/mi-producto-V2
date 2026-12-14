---
created: 2026-12-14 10:00
opportunity: rutinas-a-mano
solutions: notas/ensayo/solutions.md
status: designed
---

# Pruebas de solución para: el trainer rehace y reenvía las rutinas a mano

> Ensayo. Igual que `notas/ensayo/solutions.md`, este archivo vive en `notas/ensayo/` y no en la carpeta de la oportunidad: las creencias que prueba están propuestas y no registradas en `docs/product/overview.md`, y la evidencia de usuarios hasta ahora es sintética. No actualiza `tree.md`. Para pasar a la carpeta de la oportunidad, primero hay que registrar las creencias del convertidor en `overview.md`, con aprobación.

## Por qué probar

Se prueba A2, el convertidor de planillas (`conversor-planillas`). La evidencia muestra el dolor (la copia vieja en 10 de 12 y las dudas que vuelven al trainer), pero nadie vio ni usó un convertidor: el alivio no está probado ("pain evidenced, relief not tested"). Tampoco se sabe si las planillas reales, tan distintas entre sí, se pueden leer sin que el trainer las reacomode, ni si alguien pagaría por eso. Primero va la creencia que mata a A2 (la factibilidad), después el valor y al final el pago.

## T1. conversor-planillas: leer 10 planillas reales sin tocarlas
- **Test status:** ready
- **Designed:** 2026-12-14 · regla revisada el 2026-12-14 después del ensayo `synthetic`, antes de cualquier corrida real (el umbral de 8 de 10 no cambió)
- **Belief under test:** "[feature: conversor-planillas] [feasibility] El convertidor lee, sin que el trainer reacomode nada, al menos 8 de cada 10 planillas reales de trainers del segmento (Excel o Sheets, como las tienen hoy)." (propuesta, sin registrar: ensayo)
- **Risk:** [feasibility]
- **Test type:** technical-test
- **What we do:**
  1. Se piden 10 planillas reales, tal como están hoy, a trainers del segmento (con datos de alumnos anonimizados: nombre reemplazado, sin datos de salud).
  2. Para cada planilla, el trainer dice cuál es la rutina de un día concreto de un alumno concreto ("lunes, semana 3, Juan"). Esa respuesta es la clave.
  3. Se corre el convertidor de prueba (un prompt de IA que recibe el archivo tal cual y devuelve la rutina del día como tabla; pasarla a imagen queda afuera porque se mide la lectura) sin modificar la planilla y sin ajustar el prompt por planilla.
  4. Se compara la salida con la clave, ejercicio por ejercicio (ejercicio, series, repeticiones, carga, notas).
- **With whom:** 10 planillas de 10 trainers distintos del segmento (independientes, 10–50 alumnos, Excel o Sheets). Reclutados entre quienes respondieron la encuesta de conteo y aceptaron ser contactados. Se busca variedad: al menos 2 con un archivo por alumno, 2 con pestañas por semana o fase y 1 con macros o fórmulas.
- **Material needed:** el prompt de conversión fijo, el set de 10 planillas, la clave por planilla y una planilla de captura (por planilla: formato, estructura, salió bien sí/no, qué campo falló). Queda afuera el envío por WhatsApp y cualquier interfaz: se prueba solo la lectura.
- **Material:** [notas/ensayo/materials/t1-conversor-planillas/](materials/t1-conversor-planillas/README.md)
- **Duration:** 1 semana para juntar las planillas y la clave; 1 día para correr y comparar.
- **Signal and threshold:** cantidad de planillas cuya rutina del día sale completa y correcta contra la clave, sin cambios a la planilla (**bien**). Pasa con 8 o más de 10. Un error en cualquier ejercicio cuenta como planilla fallada. Cada planilla fallada se clasifica en una de dos: **aviso** (el convertidor responde "NO ENCONTRADO" y no entrega nada) o **error en silencio** (entrega una rutina con algún dato mal, sin avisar). Además se anota la causa de cada fallo (por ejemplo: color, regla relativa a otra semana, versiones duplicadas, lectura de celdas).
- **Decision rule:** continue si 8 o más de 10 salen bien · discard si salen bien 4 o menos, o si hay 3 o más errores en silencio (mandarle al alumno una rutina equivocada sin avisar es el problema que A2 quiere resolver; A1 o A3 como formato de salida vuelven a la mesa, como dice `solutions.md`) · change en cualquier otro caso (5 a 7 bien y 2 o menos errores en silencio): A2 sigue en una versión que, cuando no puede leer algo, avisa y le pregunta al trainer lo que falta (qué pestaña vale, qué significa un color, cuáles son los básicos). Esa versión necesita su propia prueba, que también mide cuántas preguntas recibe el trainer, porque responderlas es una carga.
- **Expected provenance:** real (planillas de trainers del segmento). Si se ensaya antes con planillas inventadas, es `synthetic` y no decide nada.
- **Next step if it passes:** T2.

## T2. conversor-planillas: la rutina del día por WhatsApp, hecha a mano (Mago de Oz)
- **Test status:** designed
- **Designed:** 2026-12-14
- **Belief under test:** "[feature: conversor-planillas] [value] Cuando la rutina del día le llega al alumno por WhatsApp desde la planilla del trainer, el alumno deja de seguir versiones viejas y bajan las dudas sobre la rutina." (propuesta, sin registrar: ensayo)
- **Risk:** [value]
- **Test type:** wizard-of-oz
- **What we do:**
  1. Semana 0 (base): el trainer manda, como en el registro de la creencia 1, un audio por día contando cuántas dudas sobre la rutina recibió. Se cuenta también qué alumnos entrenaron con una versión vieja (preguntando al alumno al final de la semana).
  2. Semanas 1 y 2: el trainer sigue actualizando su planilla como siempre. Una persona del equipo lee la planilla cada mañana y le manda a cada alumno, por WhatsApp, la rutina del día como imagen. Para el trainer y el alumno se ve como un servicio automático.
  3. Se repite el mismo conteo de dudas y de versión vieja.
- **With whom:** 4 a 5 trainers del segmento con alumnos que entrenan sin el trainer presente (online, turnos rotativos, en su casa), que es donde aparece el dolor. De cada trainer, 5 a 10 alumnos que aceptan. Reclutados entre los entrevistados de la creencia 1.
- **Material needed:** guion del operador (cómo leer la planilla y armar la imagen, a qué hora mandar), plantilla de la imagen del día, mensaje de consentimiento para el alumno y planilla de captura (por trainer y por semana: dudas sobre la rutina, alumnos con versión vieja, pedidos de otro formato). Queda afuera cualquier software: si el operador es lento, no importa.
- **Material:** {lo agrega /build-solution-test}
- **Duration:** 3 semanas (1 de base + 2 con la rutina del día).
- **Signal and threshold:** dos señales de comportamiento, no de opinión. (a) Dudas sobre la rutina por semana, comparadas con la semana 0: pasa si bajan al menos un tercio en la mayoría de los trainers (3 de 4 o 3 de 5). (b) Alumnos que entrenaron con una versión vieja en las semanas 1 y 2: pasa si son 0. Tienen que pasar las dos.
- **Decision rule:** continue si pasan (a) y (b) · change si pasa (b) pero no (a): la versión vigente funciona pero las dudas no son de versión, y A5 se suma como complemento (versión nueva, nueva prueba) · discard si no pasa (b), es decir, el alumno sigue con versiones viejas aun recibiendo la rutina del día.
- **Expected provenance:** real.
- **Next step if it passes:** T3.

## T3. conversor-planillas: cobrar el primer mes
- **Test status:** designed
- **Designed:** 2026-12-14
- **Belief under test:** "[feature: conversor-planillas] [viability] El trainer paga por el convertidor aunque su contenido siga en la planilla." (propuesta, sin registrar: ensayo)
- **Risk:** [viability]
- **Test type:** price-test
- **What we do:** al terminar T2, a cada trainer se le ofrece seguir con el servicio un mes más pagando por Mercado Pago, al precio de una clase individual (creencia 3). Se manda un link de pago real. Además, se ofrece lo mismo a trainers del segmento que no estuvieron en T2, mostrando un ejemplo de su propia planilla convertida, hasta llegar a 10 ofertas.
- **With whom:** 10 trainers del segmento: los 4 a 5 de T2 y 5 a 6 más.
- **Material needed:** el texto de la oferta, el link de pago y la planilla de captura (por trainer: pagó sí/no, objeción textual si no pagó). Queda afuera cualquier descuento o prueba gratis extra.
- **Material:** {lo agrega /build-solution-test}
- **Duration:** 1 semana desde la oferta.
- **Signal and threshold:** trainers que pagan de verdad. Pasa con 3 o más de 10. "Lo pagaría" no cuenta.
- **Decision rule:** continue si pagan 3 o más · change si pagan 1 o 2 y la objeción repetida es el precio (nueva prueba con otro precio) · discard si no paga ninguno.
- **Expected provenance:** real.
- **Next step if it passes:** ready for spec (con la retención al tercer mes, creencia 4, como prueba del piloto).

## Resultados

**T1 (ensayo, 2026-12-14):** 10 planillas inventadas, con claves de trainers simulados, corridas con el prompt fijo. 7 de 10 bien; fallaron P06 (color), P07 (semana relativa) y P10 (versiones duplicadas). Con la regla revisada: 1 error en silencio (P06) y 2 avisos (P07, P10). Procedencia: `synthetic`. Resultado: `inconclusive` (0 planillas reales). Decisión: ninguna sobre A2; el ensayo llevó a revisar la regla de T1 (ver [captura](materials/t1-conversor-planillas/ensayo-sintetico/captura.md)). T1 queda en `ready` y no en `analyzed` para que la corrida real la encuentre.

**T2:** `not run`.

**T3:** `not run`.

## Decisión

Sin decisión: solo hubo un ensayo `synthetic`. A2 sigue `chosen` y T1 sigue `ready`, pendiente de la corrida con planillas reales.

# Plan de exposición: convertidor de planillas
created: 2026-12-16 18:14

> Ensayo. Divide la hipótesis de `notas/ensayo/features/conversor-planillas/spec.md`. Igual que la spec, vive en `notas/ensayo/` porque la evidencia es sintética y las creencias del convertidor no están registradas en `docs/product/overview.md`.

## Hipótesis que se resuelve

Creemos que los trainers independientes cuyos alumnos entrenan sin ellos van a dejar de mandar links, capturas y PDF, y van a seguir actualizando solo su planilla, porque el convertidor lee lo que ya tienen sin pedirles cargar nada de nuevo y el alumno recibe la rutina vigente del día en el chat que ya usa.
Nos equivocamos si: con planillas reales del segmento, menos de 8 de cada 10 se leen bien sin que el trainer las reacomode; o, recibiendo la rutina del día, hay alumnos que siguen entrenando con una versión vieja; o las dudas sobre la rutina no bajan al menos un tercio en la mayoría de los trainers.

## Condición previa: T1 con planillas reales

Ningún nivel se abre hasta que T1 (`notas/ensayo/solution-tests.md`) se corra con 10 planillas reales y dé `continue` (8 o más bien, menos de 3 errores en silencio). Si da `change` (5 a 7 bien), el Nivel 1 se abre igual, con los avisos al trainer como parte central de lo que se muestra. Si da `discard`, este plan no se usa.

## Creencias en orden

1. El trainer reconoce su propia rutina en lo que produce el convertidor y confía en ella sin tocar su planilla. Si no confía, no va a dejar que le llegue nada a sus alumnos.
2. El alumno que recibe la rutina del día por WhatsApp entrena con la versión vigente, y las dudas sobre la rutina bajan. Solo se puede leer si el trainer ya confía en la conversión.
3. El trainer deja de mandar links y capturas y suma a sus demás alumnos solo, sin acompañamiento. Solo importa si la rutina del día ya le resolvió algo al alumno.

## Nivel 1 — El trainer ve la rutina del día de cada alumno

- **Qué se muestra:** el trainer conecta su planilla tal como está y recibe cada mañana, en su propio WhatsApp, la imagen de la rutina del día de cada alumno, más los avisos de lo que no se pudo leer. Sigue apagado: cualquier envío al alumno.
- **Creencia:** el trainer reconoce su rutina en la imagen del día y la daría por buena para mandar sin cambiar nada de su planilla.
- **Audiencia:** 4 a 5 trainers del segmento cuyos alumnos entrenan sin ellos (online, turnos rotativos, en su casa), reclutados entre los entrevistados de la creencia 1, con una sola sesión de acompañamiento para conectar la planilla.
- **Duración:** 1 semana.
- **Validación:** **Avanzar si:** en al menos 4 de 5 trainers, el trainer marca como "la mandaría así" 8 o más de cada 10 rutinas del día, y no encuentra ningún dato equivocado que no haya venido con aviso. **Frenar si:** 2 o más trainers encuentran un dato equivocado sin aviso, o la mayoría tiene que cambiar su planilla para que la conversión salga bien. **Mantener si:** 1 solo trainer encuentra un dato equivocado sin aviso. El nivel sigue abierto solo para el trainer, sin envío al alumno, mientras se investiga y corrige ese fallo; se vuelve a evaluar con una semana más. Un error en silencio alcanza para seguir probando con supervisión, pero no para justificar que la rutina le llegue a los alumnos.

## Nivel 2 — La rutina del día le llega al alumno

- **Qué se muestra:** todo lo del Nivel 1, y además la imagen de la rutina del día llega por WhatsApp a los alumnos que el trainer elija, la mañana de cada día de entrenamiento. Cuando hay un aviso, ese alumno no recibe nada hasta que el trainer responde. Sigue apagado: que el trainer sume alumnos solo.
- **Creencia:** el alumno que recibe la rutina del día por WhatsApp entrena con la versión vigente, y las dudas sobre la rutina que le llegan al trainer bajan.
- **Audiencia:** los trainers que pasaron el Nivel 1 y, de cada uno, 5 a 10 alumnos que entrenan sin el trainer y aceptaron recibirla (con consentimiento por los datos de salud).
- **Duración:** 3 semanas: 1 de base, contando dudas y versión vieja como en T2, y 2 con la rutina del día.
- **Validación:** **Avanzar si:** ningún alumno entrena con una versión vieja en las 2 semanas, y las dudas sobre la rutina por semana bajan al menos un tercio frente a la base en la mayoría de los trainers (3 de 4 o 3 de 5). **Frenar si:** algún alumno sigue entrenando con una versión vieja aun recibiendo la rutina del día. Si no hay versiones viejas pero las dudas no bajan, se suma A5 (la explicación pegada al ejercicio) como versión nueva antes de seguir.

## Nivel 3 — El trainer lo maneja solo para todos sus alumnos

- **Qué se muestra:** todo lo anterior, y además el trainer puede sumar alumnos, cambiar días y responder avisos por su cuenta, sin el equipo del lado.
- **Creencia:** el trainer suma a la mayoría de sus alumnos que entrenan sin él y deja de mandar links, capturas y PDF, sin ayuda.
- **Audiencia:** los trainers que pasaron el Nivel 2, más 3 a 5 trainers nuevos del mismo segmento que entran con una única sesión de acompañamiento.
- **Duración:** 3 semanas.
- **Validación:** **Avanzar si:** al menos 3 de cada 5 trainers suman sin ayuda el 50% o más de sus alumnos que entrenan solos, y en la tercera semana no mandaron ningún link, captura ni PDF de rutina a esos alumnos (preguntando al trainer y a una muestra de alumnos). **Frenar si:** la mayoría se queda en los alumnos que cargó el equipo, o vuelve a mandar capturas además del envío automático.
- **Alcance de lo que prueba:** el criterio mide el alta de alumnos sin ayuda y el abandono de los envíos manuales. Pasar el nivel respalda eso, pero todavía no que el trainer maneje solo todo el flujo: cambiar días, pausar envíos y responder avisos quedan visibles pero sin criterio propio, y se observan sin decidir con ellos.

## Mecanismo de exposición

Recomendado: **feature flags**. El motivo es que todos los niveles apuntan a grupos de comportamiento (trainers cuyos alumnos entrenan sin ellos; en el Nivel 2, solo los alumnos que el trainer eligió y que dieron consentimiento), y el envío al alumno tiene que poder apagarse por trainer si aparece un error en silencio. El desarrollo incremental no permite esa segmentación. La decisión final es de ingeniería.

## Validaciones en paralelo

- **Pago (T3, creencia de viabilidad):** al terminar el Nivel 2, ofrecer seguir un mes pagando por Mercado Pago al precio de una clase individual. Pasa con 3 o más de 10 trainers que pagan de verdad. Va en paralelo porque no es una capa del producto.
- **Retención al tercer mes (creencia 4):** de los que pagan, cuántos siguen pagando al tercer mes.
- **Costo y límites de WhatsApp:** calcular el costo por trainer con la plataforma de Meta (utility ~USD 0,03 por mensaje) contra el precio, y si el límite de 250 contactos por día sin verificar el negocio alcanza para el Nivel 3.
- **Datos de salud (Ley 25.326):** confirmar con un abogado qué consentimiento hace falta antes de abrir el Nivel 2.
- **Creencia 1:** el registro de tiempo por audio sigue abierto. Si muestra que las horas están en armar y no en mandar y explicar, este plan pierde prioridad frente a A4.

## Preguntas abiertas para el equipo de producto

- ¿Desde qué número sale la rutina: uno del servicio o el del trainer? Cambia el costo, el límite de mensajes y si el alumno confía en el mensaje.
- ¿Hay capacidad técnica para un convertidor que lea Sheets y Excel y produzca imágenes antes del plazo del 2027-01-03, o el Nivel 1 se hace con un operador (como en T2)?
- ¿Alcanzan los trainers que aceptaron ser contactados en la encuesta para cubrir 4 a 5 en el Nivel 1 y 3 a 5 nuevos en el Nivel 3, todos con alumnos que entrenan sin ellos?
- ¿Cuántos avisos por semana tolera un trainer antes de que responderlos se vuelva la carga que la feature quería quitar?

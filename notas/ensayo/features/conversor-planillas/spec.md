# Convertidor de planillas: la rutina del día por WhatsApp
created: 2026-12-16 18:14

> Ensayo. Igual que `notas/ensayo/solutions.md` y `notas/ensayo/solution-tests.md`, esta spec vive en `notas/ensayo/` y no en `docs/product/features/`: la evidencia de usuarios es sintética, ninguna prueba de solución se corrió con trainers reales y las creencias del convertidor están propuestas, no registradas en `docs/product/overview.md`. No actualiza `tree.md`.

> **Lo que sigue sin probar.** La creencia más riesgosa de esta feature —que el convertidor lee las planillas reales del segmento sin que el trainer las reacomode— **no está probada**: T1 solo se ensayó con 10 planillas inventadas (`synthetic`, `inconclusive`). Tampoco se corrieron T2 (valor) ni T3 (pago). Esta spec es una apuesta escrita antes de la evidencia, no después.

## Problema

El trainer actualiza la rutina en su planilla, pero el alumno entrena con una copia: una captura, una foto, un PDF o una hoja impresa. Esa copia queda vieja y el alumno sigue una versión anterior sin darse cuenta, a veces durante semanas y con lesiones. Las dudas vuelven al trainer por WhatsApp, de noche o en medio de una clase. El dolor se concentra en los trainers cuyos alumnos entrenan sin ellos (online, en turnos rotativos, en su casa). Por qué ahora: los competidores locales piden cargar todo de cero, que es el motivo de abandono más repetido; casi nadie lee la planilla que el trainer ya tiene.

> Evidencia: "La foto era de hace tres semanas y el peso muerto se lo había sacado porque le molestaba la lumbar." — Facundo Ledesma, `notas/ensayo/insights/2026-12-10-2152-rutinas-a-mano.md` (insight 3, synthetic)
> Evidencia: "Estuvo catorce días haciendo cualquier cosa [...] Volvió con una contractura en la espalda." — Natalia Ibarra, ídem (insight 3, synthetic)
> Evidencia: "Que me lea mi Excel tal cual está. Si no, no." — Hernán Castro, ídem (insight 4, synthetic)
> Evidencia: el alumno recibe el link, le saca captura y se la manda a su propio chat — Romina Sosa, `docs/product/personas/romina-sosa.md` (synthetic, corregida por la PM)

## Para quién

- **Lucía Benítez (primary):** trainer con la mitad de sus alumnos online, cada uno con su archivo de Sheets. Ya abandonó una app por la carga inicial y porque sus alumnos no la abrieron. Solo prueba algo nuevo si trae lo que ya tiene y el alumno no instala nada.
- **Romina Sosa (secondary):** alumna que entrena sola en el gimnasio, con poca señal y poca memoria en el celular. Es quien sigue la copia vieja.
- Fuera de alcance: trainers que arman en Word o en cuaderno, y quienes entrenan siempre con sus alumnos presentes o en grupo (ahí el dolor no aparece en el ensayo).

## Recorrido del usuario

Desde el punto de vista de Lucía:

1. **Disparador** — Es domingo o martes a la tarde. Lucía ajusta en su Sheets la rutina de un alumno online porque le contó por WhatsApp que algo le molesta.
2. **Edita como siempre** — Cambia la planilla igual que hoy: su plantilla, sus abreviaturas, la pestaña nueva primero. No abre ninguna otra herramienta.
3. **Ya no manda nada** — Hoy, después de editar, mandaría el link y un audio explicando cómo leerlo. Con el convertidor no hace ese paso.
4. **El alumno recibe el día** — La mañana del día de entrenamiento, Romina recibe en su chat con el servicio la rutina de ese día como imagen: una pantalla, con la fecha y la marca de versión vigente. La abre en el gimnasio sin señal porque ya está descargada en el chat.
5. **Si algo no se puede leer, Lucía se entera** — Si el convertidor no entiende una parte (un color, una regla del tipo "+2,5 en los básicos", dos pestañas que podrían valer), no le manda nada equivocado al alumno: le avisa a Lucía qué no pudo leer.
6. **Resultado** — El alumno entrena con la versión que Lucía acaba de cambiar, sin haber hecho ninguna captura. Lucía no recibe el "¿cuál era la de esta semana?".

Los pasos 1 a 3 salen de las entrevistas del ensayo y de la persona de Lucía. Los pasos 4 y 5 son la feature insertada en el punto de dolor, tal como la definió T1 (lectura sin tocar la planilla, aviso en vez de error en silencio) y T2 (la rutina del día como imagen por WhatsApp).

## Historias críticas

### Conectar la planilla tal como está
Como Lucía Benítez, quiero conectar mis planillas de Sheets o Excel sin cambiarles nada, para no repetir la carga de cero que me hizo abandonar la app anterior.

Criterios de aceptación:
- [ ] Lucía conecta una planilla compartiendo el link de Sheets o subiendo el archivo de Excel; no se le pide reacomodar columnas, pestañas ni nombres de ejercicios.
- [ ] Funciona con un archivo por alumno y con una sola planilla con varios alumnos.
- [ ] Para cada alumno, Lucía indica solo su número de WhatsApp y sus días de entrenamiento.
- [ ] Las abreviaturas propias de Lucía (por ejemplo, "Sent búlg", "c/p") aparecen tal como las escribió.
- [ ] Caso borde: si la planilla tiene macros o fórmulas (por ejemplo, %RM), la rutina usa el valor calculado, no la fórmula.

Trazabilidad: insight 4 (quienes probaron una herramienta la dejaron por la carga inicial); T1.

### Recibir la rutina del día en WhatsApp
Como Romina Sosa, quiero recibir cada día de entrenamiento solo la rutina de ese día en mi WhatsApp, para entrar al gimnasio, mirar el celular y saber qué hago.

Criterios de aceptación:
- [ ] El día de entrenamiento, antes de la hora que eligió el trainer, Romina recibe un mensaje con una imagen de su rutina del día.
- [ ] La imagen muestra ejercicio, series, repeticiones, carga y aclaraciones, y se lee en un celular Android sin hacer zoom.
- [ ] La imagen tiene la fecha del día y la fecha de la última actualización de la planilla.
- [ ] Romina no instala nada ni inicia sesión en ningún lado.
- [ ] Caso borde: si Romina no tiene señal en el gimnasio, la imagen recibida antes se abre igual desde el chat.

Trazabilidad: insight 3 (el alumno entrena con una copia que queda vieja); persona Romina Sosa; T2.

### La versión vigente, sin pasos extra
Como Lucía Benítez, quiero que cuando cambio la planilla el alumno reciba la versión nueva sin que yo mande nada, para que nadie entrene con una rutina vieja.

Criterios de aceptación:
- [ ] Un cambio guardado en la planilla aparece en el próximo envío al alumno, sin que Lucía haga nada en el convertidor.
- [ ] Ningún envío muestra una rutina de una versión anterior a la última guardada antes del envío.
- [ ] Si la planilla tiene la pestaña nueva primero o la fecha en el nombre, el convertidor toma la vigente.
- [ ] Caso borde: si hay dos pestañas que podrían ser la vigente, no se envía y se avisa a Lucía (ver historia siguiente).

Trazabilidad: insight 3; arreglos caseros para marcar la versión nueva (`notas/ensayo/solutions.md`, punto de partida).

### Avisar en vez de mandar algo equivocado
Como Lucía Benítez, quiero que, si el convertidor no puede leer algo de mi planilla, me avise a mí en lugar de mandarle al alumno una rutina con un dato mal, para confiar en lo que le llega.

Criterios de aceptación:
- [ ] Si el convertidor no puede leer la rutina del día de un alumno, ese alumno no recibe nada y Lucía recibe un mensaje por WhatsApp que nombra al alumno y qué parte no se pudo leer.
- [ ] El aviso llega antes de la hora de envío al alumno.
- [ ] Lucía puede responder el aviso con lo que falta (qué pestaña vale, qué significa un color) y el envío sale con esa respuesta.
- [ ] Caso borde: un dato que estaba solo en un color de celda (por ejemplo, una superserie) genera un aviso y no se pierde en silencio.

Trazabilidad: T1 ensayo (P06 perdió una aclaración que estaba en un color; P07 y P10 no se pudieron leer); regla revisada de T1.

### Sumar alumnos por su cuenta
Como Lucía Benítez, quiero sumar alumnos, cambiar sus días y pausar envíos yo sola, sin pedirle ayuda a nadie, para dejar de mandar links y capturas a todos mis alumnos que entrenan solos.

Criterios de aceptación:
- [ ] Desde el celular, Lucía suma un alumno indicando su número de WhatsApp, sus días de entrenamiento y dónde está su rutina en la planilla, sin contactar al equipo.
- [ ] Antes del primer envío a un alumno nuevo, Lucía recibe la vista previa de su rutina del día.
- [ ] El alumno recibe primero un mensaje para aceptar los envíos, y no se le manda ninguna rutina hasta que acepta.
- [ ] Lucía cambia los días de un alumno o pausa sus envíos, y el próximo envío respeta el cambio.
- [ ] Caso borde: si el alumno nuevo todavía no tiene rutina en la planilla, no se le envía nada y Lucía recibe un aviso.

Trazabilidad: restricción del brief (el trainer tiene que poder usarla después de una única sesión de acompañamiento, y la usa desde el celular entre clase y clase); insight 4 (la carga inicial hizo abandonar a todos los que probaron una herramienta); persona Lucía Benítez (aprender una herramienta nueva le resulta una carga). Ninguna entrevista muestra este paso: el recorrido es un supuesto. El Nivel 3 del plan de exposición prueba la parte de sumar alumnos sin ayuda; cambiar días y pausar envíos se revelan en ese nivel pero ningún criterio los mide todavía.

## Hipótesis

Creemos que los trainers independientes cuyos alumnos entrenan sin ellos van a dejar de mandar links, capturas y PDF, y van a seguir actualizando solo su planilla, porque el convertidor lee lo que ya tienen sin pedirles cargar nada de nuevo y el alumno recibe la rutina vigente del día en el chat que ya usa.
Nos equivocamos si: con planillas reales del segmento, menos de 8 de cada 10 se leen bien sin que el trainer las reacomode; o, recibiendo la rutina del día, hay alumnos que siguen entrenando con una versión vieja; o las dudas sobre la rutina no bajan al menos un tercio en la mayoría de los trainers.

## Alternativas consideradas

Explorado en: `notas/ensayo/solutions.md`
- A1, herramienta nueva para armar y mandar — parked: exige que el trainer deje la planilla y cargue sus alumnos, que es lo que hizo abandonar a todos los que probaron una herramienta.
- A3, plantilla de Sheets para el celular — parked: no resuelve las causas de la copia (falta de señal e inicio de sesión). Vuelve como formato de salida si A2 resulta inviable.
- A4, programas base por nivel — parked: vuelve si el registro de tiempo muestra que las horas están en armar.
- A5, explicación pegada a cada ejercicio — parked como complemento de A2, si las dudas de vocabulario pesan más que la copia vieja.
- Servicio de armado delegado — discarded: nadie quiere que otro toque el contenido.

## Probado antes de la spec

Probado en: `notas/ensayo/solution-tests.md`
Métricas: `notas/ensayo/features/conversor-planillas/metrics.md`
- T1, leer 10 planillas sin tocarlas — inconclusive (synthetic, rehearsal, n=10 planillas inventadas, 0 reales; 7 de 10 bien, 1 error en silencio, 2 avisos) · [feature: conversor-planillas] [feasibility] el convertidor lee sin reacomodar al menos 8 de cada 10 planillas reales.
- T2, la rutina del día por WhatsApp hecha a mano — not run · [feature: conversor-planillas] [value] el alumno deja de seguir versiones viejas y bajan las dudas.
- T3, cobrar el primer mes — not run · [feature: conversor-planillas] [viability] el trainer paga aunque su contenido siga en la planilla.
- riskiest belief not tested (declared): la factibilidad de T1 con planillas reales. El ensayo solo sirvió para revisar la regla de decisión.

Esta spec mantiene lo que diseñaron las pruebas: el trainer no toca la planilla, nadie toca el contenido, la rutina del día llega como imagen por WhatsApp y el segmento son trainers con alumnos que entrenan sin ellos. La historia "Avisar en vez de mandar algo equivocado" agrega que el trainer puede responder el aviso; eso corresponde a la versión `change` de la regla de T1 y no está cubierto por ninguna prueba. Quedan dos creencias abiertas distintas: que el aviso evita el envío equivocado y que atenderlo no le suma carga al trainer (ver Creencias).

Métricas: `notas/ensayo/features/conversor-planillas/metrics.md`

## Supuestos

Las creencias viven en `docs/product/overview.md`. Las del convertidor están propuestas en `notas/ensayo/solutions.md` y todavía **no están registradas**: registrarlas requiere la aprobación de la PM.

Ya registradas:
- [product] [value] Armar, actualizar y enviar rutinas le cuesta al trainer más de 3 horas por semana, y esa es la parte del trabajo que más quiere quitarse de encima. (creencia 1; en el ensayo, solo vale para trainers con alumnos que entrenan solos)
- [opportunity: rutinas-a-mano] [viability] Un trainer que deja de perder ese tiempo sigue pagando la suscripción al tercer mes. (creencia 4)
- [product] [value] Los alumnos prefieren recibir y seguir la rutina dentro de WhatsApp antes que en una app aparte, y la consultan ahí mientras entrenan. (creencia 5)

Propuestas, sin registrar (ensayo):
- [feature: conversor-planillas] [feasibility] El convertidor lee, sin que el trainer reacomode nada, al menos 8 de cada 10 planillas reales de trainers del segmento (Excel o Sheets, como las tienen hoy).
- [feature: conversor-planillas] [value] Cuando la rutina del día le llega al alumno por WhatsApp desde la planilla del trainer, el alumno deja de seguir versiones viejas y bajan las dudas sobre la rutina.
- [feature: conversor-planillas] [viability] El trainer paga por el convertidor aunque su contenido siga en la planilla.

Nuevas, surgidas al escribir la spec (propuestas, sin registrar):
- [feature: conversor-planillas] [value] El aviso evita el envío equivocado: cuando el convertidor no puede leer algo, el alumno no recibe una rutina con un dato mal, y lo que sale después de la respuesta del trainer es correcto. Se lee en el Nivel 2, cuando la respuesta destraba el envío.
- [feature: conversor-planillas] [usability] Atender los avisos no se vuelve una carga para el trainer: recibe menos de 2 por semana por cada 10 alumnos y los responde antes de la hora de envío.
  - Señales del ensayo del Nivel 1 (synthetic, rehearsal; no prueban la creencia): en `reviews/2026-12-16-2200-metrics.md`, 3 de 5 trainers superan el umbral (Sofía 2,9, Natalia 2,7 y Diego 3,3 avisos cada 10 alumnos, este último con la semana incompleta; Carolina 0,6 y Marcelo 1,1). En `reviews/2026-12-16-2224-feedback.md`, el tema "los avisos no dicen qué falta ni de qué alumno" (16 entradas, en aumento desde el 10/12, severidad alta) muestra avisos que el trainer no puede responder.
- [feature: conversor-planillas] [feasibility] Enviar la rutina del día por la plataforma de WhatsApp de Meta cuesta menos de lo que paga el trainer por mes y entra en el límite de 250 contactos por día sin verificar el negocio.
- [feature: conversor-planillas] [viability] Leer y enviar rutinas con datos de salud cumple la Ley 25.326 con el consentimiento del alumno. — owner: legal

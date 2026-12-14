---
created: 2026-12-10 22:13
opportunity: rutinas-a-mano
status: chosen
chosen: conversor-planillas
tests: notas/ensayo/solution-tests.md
---

# Soluciones para: el trainer rehace y reenvía las rutinas a mano

> La evidencia de usuarios de esta ronda es sintética: la encuesta y las 12 entrevistas del ensayo en `notas/ensayo/` (sus transcripciones dicen `source: real`, pero son simuladas). Ninguna celda de deseable llega a `strong`. No hay evidencia de trainers reales. Por eso este archivo vive en `notas/ensayo/` y no en la carpeta de la oportunidad: no anota el brief, no actualiza `tree.md` y no registra creencias en `overview.md`.

## Qué dice la evidencia ahora

- Las 5 creencias de `overview.md` siguen sin verificar con trainers reales.
- En el ensayo, el dolor de las rutinas aparece cuando el alumno entrena sin el trainer: online, en turnos rotativos o adultos mayores en su casa. No aparece en el presencial, en grupo ni en quien usa plantillas. La creencia 1 podría valer solo para ese subgrupo (synthetic, ensayo: insights y encuesta).
- Cobrar compite con las rutinas como lo primero que se quieren sacar de encima: 5 de 12 lo ponen primero (synthetic, ensayo). Es una señal para una oportunidad vecina.
- La investigación secundaria trae una señal débil en contra de que las rutinas sean lo que más se quieren sacar de encima. Además, ubica la carga inicial como el freno más repetido para cambiar de herramienta (secondary).
- Sigue abierto cuánto tiempo real lleva, medido y no declarado (el registro por audio), y si el trainer paga.

## Punto de partida: lo que hacen hoy

El trainer arma en Excel, Sheets, Word o un cuaderno. Manda la rutina como link, PDF o foto, o la da impresa. El alumno se hace una copia (captura, foto, PDF descargado o papel) en 10 de 12 casos, porque no hay señal, el Sheets no se lee en el celular o prefiere el papel. Esa copia queda vieja: en 5 de 12 casos el alumno siguió una versión anterior. Las dudas vuelven por WhatsApp y por audio (synthetic, ensayo; coincide con Gustavo y Romina, `synthetic` corregidas por la PM, `unverified`).

Los trainers ya tienen arreglos caseros: la pestaña nueva primero, un archivo por fase, la fecha en el nombre, sacar la hoja vieja de la heladera, un video por ejercicio, un audio estándar que explica cómo leer la planilla. Cualquier alternativa tiene que ganarles a ellos.

## Alternativas

### A1. Herramienta nueva para armar y mandar (`app-armado-envio`)
Reúne tres ideas del brief: la idea original, un link por WhatsApp a una web con registro de series, y armar desde el celular del trainer. El trainer deja su planilla y arma en la herramienta, y el alumno recibe la rutina por WhatsApp sin descargar nada. Ataca el armado, el envío y la lectura. Es para Lucía Benítez y Gustavo Ferreyra (primary), y llega a Romina Sosa (secondary). Reemplaza la planilla entera. Se fusionaron porque a las tres las mata la misma creencia, que el trainer deje la planilla. Si se arma en el celular o en la computadora, y si el alumno la sigue en el chat o en una web, son decisiones de diseño dentro de A1.

### A2. Convertidor de planillas (`conversor-planillas`)
El trainer sigue armando en su Excel o Sheets, tal como lo tiene. El convertidor lee la planilla y le manda al alumno, por WhatsApp, la rutina del día como imagen o PDF. Queda en el chat, se ve sin señal y siempre se sabe cuál es la versión vigente. Nadie toca el contenido. Ataca el envío, la copia vieja y parte de las dudas, no el armado. Es para Lucía Benítez (primary) y Romina Sosa (secondary). Reemplaza mandar el link, la captura y el PDF uno por uno. No sirve para quien arma en Word o en un cuaderno.

### A3. Plantilla de Sheets para el celular (`plantilla-movil`)
Una plantilla de Sheets que se lee bien en el teléfono, más la costumbre de mandar siempre el mismo link. No es software nuevo y es lo más chico que podría funcionar. Ataca la lectura y las versiones. Es para Gustavo Ferreyra y Romina Sosa. Reemplaza el formato actual de la planilla.

### A4. Programas base por nivel (`programas-base`)
El trainer arma de 4 a 6 programas por nivel u objetivo y los ajusta para cada alumno, en lugar de armar cada rutina de cero. Saca la necesidad de armar tanto. No es software. Ataca el volumen de armado. Es para Lucía Benítez y Gustavo Ferreyra. Reemplaza la rutina hecha de cero para cada alumno.

### A5. Explicación pegada a cada ejercicio (`explicacion-ejercicio`)
Un video corto o un glosario en español, con una alternativa por si no está la máquina, enlazado desde la rutina que ya usan. Ataca la parte de explicar y las dudas, no el armado. Es para trainers con alumnos que entrenan solos (Lucía Benítez) y para Romina Sosa. Reemplaza los audios explicando y las dudas de la noche. La agregó la IA a partir de las entrevistas del ensayo; no estaba entre las ideas del brief.

## Comparación

| Alternativa | Deseable | Factible | Viable | Creencia más riesgosa |
|---|---|---|---|---|
| A1 | weak: los 4 que probaron una herramienta parecida la dejaron (3 por la carga, 1 por los alumnos); sin señal no cargaba (synthetic, ensayo) | to check with tech; los competidores construyeron algo parecido (secondary, research 2026-12-06-1112) | weak: el mercado está ocupado (Rutina.ar ARS 25.000–45.000, Clubbi gratis) y no está claro con qué se diferencia (secondary) | El trainer carga sin ayuda al menos la mitad de sus alumnos en el primer mes (creencia 2) |
| A2 | mixed: pain evidenced, relief not tested. Copia vieja en 10 de 12; los requisitos de quienes dejaron una herramienta coinciden con lo que hace A2 (synthetic, ensayo) | to check with tech; ProfeFit convierte Excel y PDF con IA (secondary); las planillas son muy distintas entre sí (macros, un archivo por alumno, pestañas) (synthetic, ensayo); límites y costo de WhatsApp (brief) | mixed: casi nadie lo ofrece, solo ProfeFit en euros (secondary); 6 de 12 nunca pagaron una herramienta y dejarlo es fácil, lo que pone en riesgo la creencia 4 (synthetic, ensayo) | Convierte al menos 8 de cada 10 planillas reales del segmento sin que el trainer reacomode nada |
| A3 | weak: las copias se hacen por cosas del Sheets, como la falta de señal y el inicio de sesión (synthetic, ensayo) | strong: no hay nada que construir (assumption) | weak: es difícil cobrar suscripción por una plantilla (assumption) | El alumno la usa en el celular dentro del gimnasio sin hacerse una copia |
| A4 | mixed: quien ya trabaja así le dedica poco tiempo (Ezequiel, Romina, Gonzalo), pero los que más sufren adaptan alumno por alumno (synthetic, ensayo) | mixed: armarlo cuesta, "un verano entero" (synthetic, ensayo) | weak: venta única o consultoría, no suscripción (assumption) | Un trainer con alumnos que entrenan solos trabaja con 4 a 6 programas base sin sentir que pierde la personalización |
| A5 | mixed: quien ya lo hace recibe pocas dudas (Ezequiel); vocabulario en 7 de 12 (synthetic, ensayo) | to check with tech: hace falta una biblioteca en español con los nombres que usan los trainers | weak: sola es un complemento (assumption) | Con la explicación al lado del ejercicio, las dudas por semana bajan a la mitad |

## Decisión

La PM eligió A2 para pasar a prueba el 2026-12-10, y coincide con la recomendación. Motivos: es la única que cumple los tres requisitos de quienes dejaron una herramienta (leer la planilla tal como está, que el alumno no se baje nada, que nadie toque el contenido), ataca la consecuencia más grave (el alumno que sigue una versión vieja) y casi nadie más la ofrece.

Límite: A2 no baja el tiempo de armar. Si el registro de tiempo muestra que las horas están en armar y no en mandar y explicar, A2 alivia poco, y A4 o A5 pasan adelante.

## A probar

- A2: "Convierte al menos 8 de cada 10 planillas reales del segmento sin que el trainer reacomode nada". Es la que la mata: si el trainer tiene que reacomodar su planilla, A2 vuelve a tener el problema de la carga inicial que hizo abandonar todas las herramientas anteriores. Diseñada en `notas/ensayo/solution-tests.md` (T1 factibilidad, T2 valor, T3 viabilidad).

## Propuesta de valor: A2, convertidor de planillas

- **Dolor que alivia:** el alumno entrena con una copia que queda vieja (10 de 12 hacen copia, 5 de 12 siguieron una versión anterior, con una contractura en un caso), y las dudas vuelven al trainer a cualquier hora (synthetic, ensayo).
- **Lo que gana:** el trainer actualiza su planilla como siempre y el alumno tiene en el chat la rutina vigente del día, aunque no tenga señal. Se terminan las capturas, los PDF uno por uno y el "¿cuál era la de esta semana?".
- **Reemplaza:** mandar el link, la captura y el PDF uno por uno, y los arreglos caseros para marcar la versión nueva. Cambiaría porque no tiene que cargar nada de nuevo, el alumno no se baja nada y el contenido sigue siendo suyo.
- **Deliberadamente no:** no arma rutinas, no sugiere ejercicios, no toca el contenido, no le pide al alumno que instale nada, no registra cargas ni cobra cuotas, y no sirve para rutinas en Word o en cuaderno.

## Creencias

- [product] [value] Armar, actualizar y enviar rutinas le cuesta al trainer más de 3 horas por semana, y esa es la parte del trabajo que más quiere quitarse de encima. (creencia 1, registrada)
- [opportunity: rutinas-a-mano] [viability] Un trainer que deja de perder ese tiempo sigue pagando la suscripción al tercer mes. (creencia 4, registrada)
- [feature: conversor-planillas] [feasibility] El convertidor lee, sin que el trainer reacomode nada, al menos 8 de cada 10 planillas reales de trainers del segmento (Excel o Sheets, como las tienen hoy). La demostraría falsa: con 10 planillas reales, menos de 8 salen bien convertidas sin cambios del trainer. (propuesta, sin registrar: ensayo)
- [feature: conversor-planillas] [value] Cuando la rutina del día le llega al alumno por WhatsApp desde la planilla del trainer, el alumno deja de seguir versiones viejas y bajan las dudas sobre la rutina. La demostraría falsa: en 2 semanas con trainers del segmento, las dudas por semana no bajan al menos un tercio, o hay alumnos que siguen entrenando con una versión anterior. (propuesta, sin registrar: ensayo)
- [feature: conversor-planillas] [viability] El trainer paga por el convertidor aunque su contenido siga en la planilla. La demostraría falsa: menos de 3 de cada 10 trainers que lo usan pagan el primer mes. (propuesta, sin registrar: ensayo)

## Descartadas o en pausa

- Servicio de armado delegado (`armado-delegado`): discarded. Una persona armaba la rutina a partir de un audio del trainer. 4 de 12 entrevistados dicen que nadie toca el contenido ("si otro arma la rutina no es mía", Natalia; "Los ejercicios no", Silvia) (synthetic, ensayo). La delegación que aceptan es la de la forma, y eso es A2 hecho por una persona.
- A1: parked. Es la idea original. Volvería si una prueba muestra que el trainer carga sus alumnos sin ayuda, o si A2 no logra leer las planillas.
- A3: parked. Choca con las causas de la copia (falta de señal e inicio de sesión). Volvería como formato de salida si A2 resultara inviable.
- A4: parked. Volvería si el registro de tiempo muestra que las horas están en armar.
- A5: parked como complemento de A2. Volvería si las dudas de vocabulario y de equipamiento pesan más que la copia vieja.

## Resultado

{Lo completa /analyze-solution-tests.}

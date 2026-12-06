---
created: 2026-12-06 11:25
status: framed
segment: personal trainers independientes en Argentina, con 10–50 alumnos activos, presenciales u online, que arman rutinas en Excel o Google Sheets, se comunican por WhatsApp desde el celular y tienen poca soltura con la tecnología
personas: gustavo-ferreyra, lucia-benitez, romina-sosa, diego-alvarez
---

# Oportunidad: el trainer rehace y reenvía las rutinas a mano

El trainer independiente rehace y reenvía cada rutina a mano, alumno por alumno, y como el alumno no puede usarla cómodo en el celular, las consultas vuelven al trainer por WhatsApp. Por qué ahora: hay oferta local nueva atacando el problema, pero la planilla sigue siendo lo que se usa.

## Segmento y personas

- Gustavo Ferreyra (primary): sufre el problema. Arma las rutinas los domingos, manda el link de la planilla uno por uno y responde dudas entre clases.
- Lucía Benítez (primary): sufre el problema. Además pasa a mano los pesos que le mandan sus alumnos online. Ya abandonó una app.
- Romina Sosa (secondary): sufre la parte del alumno. Le saca captura a la planilla y no sabe cuándo cambió la rutina. Sus dudas suman al costo del trainer.
- Diego Álvarez (negative): no sufre el problema. Marca el límite: un estudio con más de 50 alumnos y varios profes queda afuera.
- Falta: ninguna.

## Señales

| Señal | Procedencia | Fuente |
|---|---|---|
| Los trainers copian ejercicios entre planillas, no tienen historial por alumno, mandan las rutinas una por una por WhatsApp y al alumno le cuesta leerlas en el gimnasio | unverified | Conversaciones con trainers, sin notas guardadas |
| Hay al menos 6 competidores locales que atacan el problema; ninguno publica cuántos usuarios tiene | secondary | docs/product/evidence/research/2026-12-06-1112-competencia-precios-y-formato-de-rutina.md |
| Según Rutina+, el 80% de los trainers sigue mandando rutinas por chat (dato propio, sin método) | secondary | ídem |
| Según el blog de Trainerize, la planilla deja de alcanzar entre los 8 y los 12 clientes (dato de un proveedor) | secondary | ídem |
| Cargar todo de cero es un motivo de abandono que se repite; los competidores responden cargando los datos ellos o importándolos con IA | secondary | ídem |
| WhatsApp llega al 93,5% de los usuarios de internet en Argentina | secondary | DataReportal 2025, citado en ídem |
| Los trainers que más ganan liberan unas 10 horas por semana delegando tareas administrativas (EE.UU., no mide rutinas) | secondary | NASM, The State of the Personal Trainer 2026 |
| El trainer manda el link de la planilla, el alumno le saca captura y las dudas vuelven al trainer | synthetic | docs/product/personas/gustavo-ferreyra.md, docs/product/personas/romina-sosa.md |

## Resultado de negocio

Ingresos recurrentes: trainers del segmento que pagan la suscripción mensual el primer mes y siguen pagando al tercero. En el sector cuesta trasladar la inflación a los precios (el 43% de los gimnasios no subió su cuota con 7,8% de inflación), así que sin renovación el ingreso en pesos se desvaloriza.

## Restricciones

- El trainer tiene que poder usarla después de una única sesión de acompañamiento.
- El alumno no descarga nada. La rutina se lee bien en el celular, sobre todo en Android (~82%).
- El trainer la usa desde el celular entre clase y clase; la carga inicial puede hacerse en la computadora.
- Tiene que convivir con las rutinas que ya están en Excel o Google Sheets.
- WhatsApp: el envío automático usa la plataforma de Meta, que cobra por mensaje (utility ~USD 0,03 en Argentina) y limita a 250 contactos por día sin verificar el negocio. El envío manual es gratis pero no automatiza nada.
- Cobro en pesos con medios locales. Mercado Pago Suscripciones cobra entre 1,49% y 6,99% + IVA, según cuándo se acredita.
- Las rutinas pueden incluir datos de salud, que la Ley 25.326 considera sensibles. Hay que confirmar el alcance con un abogado.
- Presupuesto: a definir. Plazo: decidir si se sigue con la creencia 1 resuelta antes del 2027-01-03.

## Creencias

Referencias a docs/product/overview.md. Este archivo no tiene una lista propia.

- Valor: [product] [value] Armar, actualizar y enviar rutinas le cuesta al trainer más de 3 horas por semana, y esa es la parte del trabajo que más quiere quitarse de encima. (creencia 1)
- Viabilidad: [opportunity: rutinas-a-mano] [viability] Un trainer que deja de perder ese tiempo sigue pagando la suscripción al tercer mes. (creencia 4)
- También tocan esta oportunidad: la creencia 2 (dejar la planilla), la 3 (pagar al menos el valor de una clase) y la 5 (el alumno y WhatsApp).

## Plan de investigación

| Creencia | Instrumento | Decisión que desbloquea | Para cuándo |
|---|---|---|---|
| 1. Más de 3 h por semana y es lo que más quiere quitarse de encima | Encuesta corta para reclutar y contar (cuántos alumnos, planilla o app, cuánto cobran, cuántos mensajes de alumnos sobre la rutina reciben por semana), y después entrevistas a 5–8 trainers: primero ordenan sus tareas sin nombrar las rutinas, y durante 1–2 semanas mandan un audio de WhatsApp al final del día con el tiempo dedicado a rutinas y la cantidad de consultas de alumnos sobre la rutina que recibieron | Seguir con la oportunidad o abandonarla antes de gastar en un piloto. El conteo de consultas da una segunda medida del dolor, además del tiempo | 2027-01-03 |
| 2. Dejaría la planilla | Las mismas entrevistas: si conocen o probaron Clubbi, Rutina.ar o ProfeFit, y por qué no las adoptaron o las dejaron | Si cualquier solución tiene que traer las planillas existentes o cargarlas por el trainer | 2027-01-03 |
| 3. Paga al menos el valor de una clase | Piloto con pago real por Mercado Pago (ya hay investigación secundaria: el mercado cobra ARS 25.000–45.000) | Precio y si el negocio cierra | A definir si la creencia 1 se sostiene |
| 4. Sigue pagando al tercer mes | Piloto, mes 3 | Seguir invirtiendo | A definir si la creencia 1 se sostiene |
| 5. El alumno y WhatsApp | Piloto: apertura de la rutina, y preguntas semanales a los alumnos | Formato de entrega | A definir si la creencia 1 se sostiene |

## Ideas candidatas (no evaluadas)

- Una app que arma rutinas y las manda por WhatsApp, sin que el alumno descargue nada (la idea original).
- Importar las planillas existentes con IA o con carga asistida por una persona (surgió en la investigación).
- Un link por WhatsApp a una web con registro de series y modo sin señal (lo que hacen Rutina.ar y ProfeFit).
- Armar y actualizar la rutina desde el celular del trainer (espacio que nadie cubre, según la investigación).

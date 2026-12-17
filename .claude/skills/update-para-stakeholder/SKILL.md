---
name: update-para-stakeholder
description: Escribe un update corto para una persona de la empresa que construye el producto (CEO, legales, marketing, ingeniería, ventas, finanzas, el sponsor…) a partir de lo que está guardado en el repo, entrevistando primero al usuario de a una pregunta por vez. Usala siempre que pidan un update, un resumen de avance, un estado, un mail o un mensaje para contarle a alguien interno qué aprendimos, qué decidimos o qué necesitamos, aunque no digan "update" o "stakeholder" (por ejemplo "contale al CEO cómo vino el test", "armá algo para legales sobre lo que encontramos", "necesito pedirle presupuesto a finanzas con lo que tenemos").
---

# Update para stakeholder

Un update existe para que una persona concreta pueda decidir algo (o quedarse tranquila sobre lo que le preocupa) en dos minutos. No es un informe de todo lo que hizo el equipo. Todo lo que sigue sale de esa idea: se escribe para quien lo lee, con lo justo para decidir, y sin maquillar.

Escribí todo (preguntas, borrador y archivo) en el idioma de la conversación.

## 1. Leer el repo antes de preguntar

Llegá a la entrevista sabiendo de qué se trata, así las preguntas son pocas y concretas:

- `docs/product/overview.md` (qué es el producto, para quién, creencias sin verificar) y `docs/product/tree.md`.
- La carpeta de la oportunidad o feature de la que trata el update (`docs/product/opportunities/…`, `docs/product/features/…`), con su evidencia en `docs/product/evidence/`.
- Material de trabajo fuera de `docs/product/` (por ejemplo `notas/`): specs, planes, métricas, resultados de tests, análisis. Mirá también `git log` reciente para saber qué se movió último.
- `docs/product/comms/`, si existe: updates anteriores, para no repetir y para ver qué se le prometió a quién.

Si el pedido no deja claro de qué tema es el update y el repo tiene más de un candidato, la primera pregunta de la entrevista es esa (proponé el que te parezca más probable).

### La procedencia de cada dato

Para cada número o hallazgo que pienses usar, averiguá si es **real** (viene de usuarios, clientes o datos reales) o **sintético** (personas simuladas, entrevistas o encuestas inventadas para ensayar, datasets generados). No te quedes con el encabezado del archivo: en este repo hay archivos que dicen `source: real` y en un README, una "clave" o una nota del mismo directorio aclaran que son simulados; un nombre como `eventos-real.csv` tampoco prueba nada. Buscá esas aclaraciones. Si no podés determinarlo, tratalo como sintético y preguntá.

Esto importa porque quien lee va a decidir con esos números: un resultado sintético presentado como real puede llevar a gastar plata o a prometer algo que nadie verificó.

## 2. La entrevista: de a una pregunta por vez

Hacé una sola pregunta por mensaje y esperá la respuesta antes de la siguiente. Cuando puedas, ofrecé una sugerencia sacada del repo para que contestar sea fácil ("¿Es para el CEO? Por lo que veo, lo que está abierto es si seguir con el piloto"), pero que la respuesta sea de la persona.

1. **¿Para quién es el update y qué decisión toma, o qué le preocupa?** Rol y, si lo saben, nombre. Lo que le importa a esa persona define qué resultados entran y cuáles no.
2. **¿Qué le vas a pedir?** Una decisión, un recurso, una aprobación, o nada. Si hay pedido, conseguí el plazo ("¿para cuándo lo necesitás?"); sin plazo no es un pedido concreto.
3. **¿Qué tan largo tiene que ser?** Proponé el default: se lee en 2 minutos, **no más de 250 palabras**. Si la persona quiere otro largo o formato (más corto para un mensaje de chat, más largo para un comité), usá el suyo.

Si una respuesta deja algo ambiguo que cambia el contenido (por ejemplo, no sabés si al lector le preocupa el plazo o el costo), hacé una repregunta corta, también de a una. No preguntes lo que ya está en el repo.

## 3. El borrador: cuatro partes

Empezá con un título que diga de qué trata el update, para que el lector lo ubique en su bandeja sin abrirlo (por ejemplo "Update: convertidor de planillas"). Después, estas cuatro partes, en este orden, con títulos cortos:

1. **Qué creíamos.** La apuesta en una o dos líneas. Nada de historia.
2. **Qué aprendimos.** Solo los resultados que le importan a esta persona, por lo que contestó en la pregunta 1. Con número cuando hay número y con la evidencia que lo sostiene en pocas palabras ("8 de 10 planillas", "3 entrevistas"). Cada dato lleva su procedencia, **real** o **sintético**, a la vista (por ejemplo "(sintético)" al lado). Si algo no funcionó o no se pudo probar, va acá, dicho llano.
3. **Qué decidimos.** Qué hacemos ahora y por qué, atado a lo que aprendimos. Si algo no funcionó, qué hacemos con eso.
4. **Qué pedimos.** Un pedido concreto, con plazo: qué tiene que hacer esa persona y para cuándo. Si no hay pedido, decilo tal cual: "No hay pedido." (en el idioma de la conversación).

### Reglas de escritura

- **Para quien lo lee.** Lo que necesita para decidir, no todo lo que hicimos. Si un dato no cambia su decisión ni toca lo que le preocupa, sacalo, aunque haya costado trabajo conseguirlo. A legales le importan los datos personales y los riesgos; a finanzas, plata y plazos; a ingeniería, qué hay que construir y cuándo. Cada uno ve los mismos hechos con otro recorte.
- **Honesto, sin maquillar.** Si un resultado fue malo, decilo tan claro como uno bueno. No escondas lo sintético detrás de "los usuarios dijeron". No conviertas "no lo sabemos todavía" en "todo indica que". Un update que exagera se paga en la próxima reunión.
- **Sin jerga del equipo.** Usá palabras que cualquiera en la empresa entienda sin explicación. No escribas el término interno y después lo expliques: reemplazalo directamente. Ejemplos de lo que no va: "creencia 2", "oportunidad enmarcada", "exposure plan", "AARS", "T1", "persona sintética" (decí "usuarios simulados"), "ensayo" (decí "una prueba con datos inventados"), nombres de archivos o carpetas.
- **Respetá el largo.** Antes de mostrar el borrador, contá las palabras (por ejemplo, con `wc -w` sobre un archivo temporal). Si se pasa del límite acordado, recortá lo que menos le sirve al lector; no comprimas la honestidad.

## 4. Mostrar, esperar el OK, guardar

1. Mostrá el **borrador completo** en el chat, con su cantidad de palabras. Debajo, en una o dos líneas, qué dejaste afuera a propósito y por qué, y cualquier dato cuya procedencia no pudiste confirmar.
2. **No guardes nada hasta que la persona diga que está OK.** Si pide cambios, aplicalos y volvé a mostrar el borrador completo.
3. Con el OK, guardalo en `docs/product/comms/` (creá la carpeta si no existe) como `AAAA-MM-DD-HHMM-<destinatario>-<tema>.md`, por ejemplo `2026-12-17-1530-ceo-conversor-planillas.md`. Arriba del texto, una línea con la fecha, el destinatario y lo que se pide (o "sin pedido"), para encontrarlo después.
4. No lo envíes a nadie ni hagas commit salvo que te lo pidan.

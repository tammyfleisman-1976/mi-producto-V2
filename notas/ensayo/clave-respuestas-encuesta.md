# Clave del dataset sintético

- **Dataset:** notas/ensayo/respuestas_encuesta.csv
- **Encuesta:** docs/product/evidence/surveys/2026-12-09-0944-reclutamiento-y-conteo-trainers.md
- **Análisis contrastado:** notas/ensayo/2026-12-10-2151-analisis-encuesta-trainers.md

> Datos sintéticos generados para practicar el análisis. No es evidencia. Los nombres y contactos son ficticios.

## Qué historia cuenta cada objetivo

| Objetivo | Resultado plantado | ¿Lo encontró el análisis? |
|---|---|---|
| 1. Perfil y recorte | **Confirma.** La mayoría cae en 10–50 y alcanza para reclutar. | Sí |
| 2. Herramienta actual | **Confirma.** Dominan la planilla y WhatsApp, y hay un grupo real que dejó una app. Matiz: la captura casi empata con el link. | Sí, incluido el matiz |
| 3. Tamaño del dolor (creencia 1) | **Refuta** para el segmento tal como está definido. Solo se cumple en el subgrupo online. | Sí, es el hallazgo principal |
| 4. Precio de referencia | **Inconcluso.** Las respuestas quedan dispersas, hay "Cobro de otra forma" y muchos online no dan clase presencial. | Sí |

## Patrones plantados

1. **El dolor depende de la modalidad, no de la cantidad de alumnos.** Al principio se planteó como "online con 20 o más alumnos", pero R20 y R29 tienen 10–19 alumnos y el mismo dolor, así que lo que cuenta es la modalidad. El análisis lo encontró.
2. **El abandono de apps es online y llega casi todo por Instagram.** Las apps eran extranjeras y cobraban en dólares, o los alumnos no las abrían. El contrapunto es R39, presencial, que la dejó porque no la necesitaba. El análisis lo encontró.
3. **Mandar captura o PDF trae más consultas, también entre los presenciales** (R11, R22 y R39). El análisis lo encontró. Lo trató como pregunta y no como hallazgo porque la modalidad se cruza con el formato, y esa es la lectura correcta.

**Sesgo de canal plantado a propósito**, siguiendo los sesgos que la propia guía anticipa: WhatsApp trae conocidos de CABA y la provincia de Buenos Aires, casi todos presenciales. Instagram trae gente del interior, casi toda online. Por eso el patrón 1 se mezcla con el canal. El análisis lo marcó.

**Ruido plantado:**
- R14 es la incoherencia.
- R21 es el que respondió por inercia: 98 segundos, y dice que paga Clubbi sin nombrar ninguna app en Q3 ni en Q4.
- R26 se parece a Diego y pasó el filtro.
- R16 es el "Otro" que hay que revisar a mano.
- R19 y R09 son los contraejemplos online sin dolor.

**Un error del simulador que el análisis no detectó:** hay respuestas fechadas entre el 14 y el 16 de diciembre, después del día en que se generaron (10 de diciembre). Con datos reales, eso tendría que haber saltado como problema de calidad.

## Los 40 perfiles

| ID | Canal | Provincia | Alumnos | Modalidad | Herramienta y envío | Actitud | Esfuerzo | Papel en la historia |
|---|---|---|---|---|---|---|---|---|
| R01 | WhatsApp | CABA | 20–29 | mayoría presencial | Excel y Sheets, link | conforme | atento | Contradictor: lo que le pesa es cobrar |
| R02 | WhatsApp | — | — | — | El gimnasio arma las rutinas | — | apurado | Descalificado en S1 |
| R03 | WhatsApp | Bs. As. | 10–19 | presencial | Notas y papel | indiferente | atento | Presencial sin dolor; cancelaciones |
| R04 | WhatsApp | CABA | 30–50 | mitad y mitad | Sheets, link y captura | frustrado | atento | Confirma; dejó Trainerize (dólares, alumnos no la abrían) |
| R05 | WhatsApp | Bs. As. | 5–9 | presencial | Papel | conforme | por inercia | Borde, debajo del segmento |
| R06 | WhatsApp | CABA | 10–19 | mayoría presencial | Excel, PDF | conforme | atento | Estacionalidad de diciembre |
| R07 | Reenvío | Bs. As. | 20–29 | mayoría online | Capturas y PDF | frustrado | atento | Confirma; patrón de capturas |
| R08 | WhatsApp | CABA | 10–19 | presencial | Excel, link | indiferente | apurado | Presencial sin dolor |
| R09 | Instagram | Santa Fe | 30–50 | todo online | Paga Everfit | ya se pasó a una app | atento | Contraejemplo online: la app le resolvió las rutinas |
| R10 | Instagram | Fuera de Argentina | — | — | — | — | apurado | Descalificado en S3 |
| R11 | WhatsApp | Bs. As. | 20–29 | mayoría presencial | Capturas | conforme | atento | Capturas en presencial con más consultas |
| R12 | Reenvío | — | — | — | Empleado de gimnasio | — | apurado | Descalificado en S2 |
| R13 | Instagram | Mendoza | 10–19 | mitad y mitad | Volvió a la planilla | ya se pasó a otra cosa | atento | Contradictor online; dejó dos apps |
| R14 | WhatsApp | CABA | menos de 5 | todo online | Sheets | entusiasta | apurado | Ruido: respuestas incoherentes |
| R15 | Instagram | Córdoba | 20–29 | mayoría online | PDF | frustrado | atento | Confirma; dejó Everfit, cobra en dólares |
| R16 | WhatsApp | CABA | 10–19 | presencial | Papel | conforme | atento | "Otro" en S2: club de barrio |
| R17 | Instagram | Tucumán | 30–50 | mayoría online | Capturas y chat | frustrado | apurado | Confirma; consultas; dejó ProfeFit |
| R18 | Reenvío | Bs. As. | 5–9 | mayoría presencial | Word, PDF | indiferente | por inercia | Borde; respuestas "No sé" |
| R19 | WhatsApp | CABA | 20–29 | mitad y mitad | Rutina+ gratis | entusiasta | atento | Contraejemplo explícito: usa plantillas |
| R20 | Instagram | Santa Fe | 10–19 | mayoría online | Capturas | frustrado | atento | Confirma con 10–19 alumnos |
| R21 | WhatsApp | CABA | 10–19 | presencial | Excel | indiferente | por inercia | Ruido: 98 s, contradicción con Clubbi |
| R22 | Reenvío | Bs. As. | 30–50 | mayoría presencial | Capturas y PDF | conforme | atento | Agenda; capturas con más consultas |
| R23 | Instagram | — | — | — | Dueño de estudio | — | apurado | Descalificado en S2 |
| R24 | WhatsApp | CABA | 10–19 | mayoría presencial | Sheets, link | conforme | atento | Retención; se va de vacaciones (R1 = No) |
| R25 | Instagram | Córdoba | 20–29 | todo online | PDF y capturas | frustrado | atento | Confirma; dos apps en dólares; rechaza la charla |
| R26 | Reenvío | Bs. As. | más de 50 | mayoría presencial | Paga FitHub | conforme | apurado | Parecido a Diego que pasó el filtro |
| R27 | Instagram | Mendoza | 20–29 | mitad y mitad | Sheets, link | indiferente | abandonó | Parcial después de Q7 |
| R28 | WhatsApp | CABA | 5–9 | mitad y mitad | Notas, chat | entusiasta | apurado | Recién empieza; conseguir alumnos |
| R29 | Instagram | Neuquén | 10–19 | mayoría online | Capturas | frustrado | apurado | Confirma; dejó una app sin nombre |
| R30 | Reenvío | CABA | 10–19 | presencial | Papel y chat | conforme | atento | Cobrar y monotributo |
| R31 | WhatsApp | Bs. As. | 30–50 | mayoría presencial | Clubbi gratis | entusiasta | atento | Herramientas desparramadas |
| R32 | Instagram | Salta | 20–29 | mayoría presencial | Excel, PDF | indiferente | apurado | Precio bajo del interior |
| R33 | Reenvío | CABA | 20–29 | mayoría online | Capturas | frustrado | abandonó | Parcial después de Q10; confirma |
| R34 | Instagram | Santa Fe | más de 50 | todo online | Paga Trainerize | ya se pasó a una app | atento | Borde de arriba; conseguir alumnos |
| R35 | WhatsApp | CABA | 10–19 | mayoría presencial | Excel y Sheets | indiferente | apurado | Respuesta "No sé" en horas |
| R36 | Instagram | Mendoza | 30–50 | mitad y mitad | Capturas y chat | frustrado | atento | Confirma sin haber probado nunca una app |
| R37 | Reenvío | Bs. As. | 10–19 | presencial | Notas, chat | conforme | apurado | "Me organizo bien" |
| R38 | WhatsApp | CABA | menos de 5 | mayoría online | Word, PDF | entusiasta | atento | Recién empieza online |
| R39 | Instagram | Córdoba | 20–29 | presencial | Volvió al papel | ya se pasó a otra cosa | atento | Dejó Rutina.ar porque en presencial no la necesita |
| R40 | WhatsApp | CABA | 20–29 | mayoría presencial | Sheets, link | conforme | atento | Presencial sin dolor |

**Resumen:** el análisis encontró los tres patrones y los cuatro resultados de los objetivos. Marcó como sospechosos a R14, R21 y R26. Lo único que se le pasó fueron las fechas posteriores al día de generación.

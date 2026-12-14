# Set de entrada: las 10 planillas

## Cuántas y cuáles

- **10 planillas de 10 trainers distintos** del segmento (independientes, 10–50 alumnos, Excel o Sheets). Una por trainer.
- Variedad mínima, para que la prueba no salga bien solo porque todas se parecen:
  - al menos 2 con **un archivo por alumno**,
  - al menos 2 con **pestañas por semana o por fase**,
  - al menos 1 con **macros o fórmulas** (por ejemplo, cargas calculadas),
  - el resto, como vengan.
- Si a la semana no se llega a 10, la prueba se corre con las que haya y se registra la cantidad en la captura: con menos de 10, el resultado se lee como `inconclusive` salvo que ya sea imposible llegar a 8 o ya estén aseguradas 8.

## Cómo se guardan

- Id por planilla: `P01` … `P10`, en el orden en que llegan.
- Formato tal cual llega: `.xlsx`, `.xlsm`, `.xls`, o un Sheets descargado como `.xlsx` (Archivo → Descargar → Microsoft Excel). No se abre ni se vuelve a guardar desde otro programa.
- Carpeta **fuera del repo** (por ejemplo, una carpeta privada de Drive o del disco). No se suben a git.
- Anonimización: solo la que hizo el trainer (nombres por "Alumno N", sin datos de salud). Si llega con datos de salud, se le pide que la vuelva a mandar sin ellos; no se edita del lado nuestro, porque editarla sería "reacomodarla".

## Qué se registra de cada planilla antes de correr

En la captura: formato (`xlsx`, `xlsm`, `sheets`), estructura (`un archivo por alumno`, `pestañas por semana/fase`, `una hoja con todo`, `otra: …`), si tiene fórmulas o macros, y la procedencia (`real` si viene de un trainer del segmento; `synthetic` si es inventada o de un colega que hace el rol).

# Calificar en pareja y corregir la rúbrica

Curso: Criterios de éxito y rúbricas. Los pasos completos están en la lección, en AgentikCert.

## Qué trae esta carpeta

- `respuestas2.csv`: las ocho respuestas de la segunda ronda.
- `nota.md`: la plantilla de tu nota, con los apartados de la lección.

El código está en la lección: cópialo en archivos con los nombres de abajo.

## Qué entregas

Guarda todo en esta carpeta, con estos nombres:

- `acuerdo.py`
- `rubrica.md`: tu rúbrica, ya corregida.
- `ronda1_a.csv`: la calificación de la persona A en la ronda 1: doce respuestas, con `si`, `no` o `na` en cada criterio.
- `ronda1_b.csv`: la calificación de la persona B en la ronda 1: doce respuestas, con `si`, `no` o `na` en cada criterio.
- `ronda2_a.csv`: la calificación de la persona A en la ronda 2: ocho respuestas, con `si`, `no` o `na` en cada criterio.
- `ronda2_b.csv`: la calificación de la persona B en la ronda 2: ocho respuestas, con `si`, `no` o `na` en cada criterio.
- `desacuerdos.csv`: cada desacuerdo, con `id`, `criterio`, `a`, `b`, `causa` y `decision`.
- `nota.md`, completa.

## Ten en cuenta

- Copia `datos.txt` desde `crit-m1-l3`.
- Copia `respuestas.csv` desde `crit-m1-l3`.

## Cómo se revisa

Desde la carpeta principal del repositorio:

```bash
python check.py crit-m3-l4
```

La revisión confirma que tus entregables están completos y con el formato correcto. No ejecuta tu código, no usa tu API key y no juzga la calidad de tus conclusiones.

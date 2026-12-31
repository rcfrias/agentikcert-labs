# Calibra un juez contra dos personas

Curso: Evaluadores y LLM como juez. Los pasos completos están en la lección, en AgentikCert.

## Qué trae esta carpeta

- `etiquetas.csv`: 100 respuestas con las etiquetas de dos personas y el puntaje del juez.
- `desacuerdos.csv`: los diez casos donde no coincidieron; te faltan `final` y `motivo`.
- `nota.md`: la plantilla de tu nota, con los apartados de la lección.

El código está en la lección: cópialo en archivos con los nombres de abajo.

## Qué entregas

Guarda todo en esta carpeta, con estos nombres:

- `acuerdo.py`
- `calibrar.py`
- `desacuerdos.csv`: los diez desacuerdos, con `final` (`si` o `no`) y `motivo`.
- `salida.txt`: la salida de `calibrar.py`.
- `nota.md`, completa.

## Cómo se revisa

Desde la carpeta principal del repositorio:

```bash
python check.py juez-m3-l3
```

La revisión confirma que tus entregables están completos y con el formato correcto. No ejecuta tu código, no usa tu API key y no juzga la calidad de tus conclusiones.

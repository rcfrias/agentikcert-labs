# Reescribir un prompt de clasificación de tickets

Curso: Prompt engineering y salidas estructuradas. Los pasos completos están en la lección, en AgentikCert.

## Qué trae esta carpeta

- `prompt_v1.txt`: el prompt que vas a mejorar.
- `tickets.json`: los 20 tickets de prueba con su categoría correcta.
- `evaluar.py`: mide consistencia y exactitud. Conéctalo con el modelo que uses.
- `plantilla-sistema.txt` y `plantilla-usuario.txt`: una base para tu versión 2.

## Qué entregas

Guarda todo en esta carpeta, con estos nombres:

- `prompt_v2.txt`: tu prompt, con las seis categorías escritas.
- `resultados_v1.json` y `resultados_v2.json`: lo que devuelve `evaluar.py` con cada versión (`consistencia`, `exactitud` y `detalle` con los 20 tickets). La versión 2 no puede ser menos consistente que la 1.
- `informe.md`: de 80 a 500 palabras, con una lista de al menos 4 problemas del prompt original y la tabla de resultados.

## Cómo se revisa

Desde la carpeta principal del repositorio:

```bash
python check.py prom-m1-l4
```

La revisión confirma que tus entregables están completos y con el formato correcto. No usa tu API key y no juzga la calidad de tus conclusiones.

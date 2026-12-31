# Construir un conjunto de evaluación versionado

Curso: Evaluación de agentes. Los pasos completos están en la lección, en AgentikCert.

## Qué trae esta carpeta

- `llm.py`: el archivo de apoyo que llama a tu modelo. Ya está listo; no lo cambies.
- `nota.md`: la plantilla de tu nota, con los apartados de la lección.

El código está en la lección: cópialo en archivos con los nombres de abajo.

## Qué entregas

Guarda todo en esta carpeta, con estos nombres:

- `caso.py`
- `sinteticos.py`
- `manuales.py`
- `construir.py`
- `casos.jsonl`: tu conjunto de casos, uno por línea.
- `manifiesto.json`: el manifiesto que escribe `construir.py`.
- `nota.md`, completa.

## Ten en cuenta

- Copia también `etiquetas.csv` y las trazas de `eva-m1-l3`: de ahí salen tus primeros casos.

## Cómo se revisa

Desde la carpeta principal del repositorio:

```bash
python check.py eva-m2-l4
```

La revisión confirma que tus entregables están completos y con el formato correcto. No ejecuta tu código, no usa tu API key y no juzga la calidad de tus conclusiones.

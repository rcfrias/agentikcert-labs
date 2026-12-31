# Evalúa la fidelidad y diagnostica

Curso: Evaluación de RAG y desarrollo guiado por evaluaciones. Los pasos completos están en la lección, en AgentikCert.

## Qué trae esta carpeta

- `casos.csv`: 12 respuestas con su contexto y la revisión de una persona.
- `nota.md`: la plantilla de tu nota, con los apartados de la lección.

El código está en la lección: cópialo en archivos con los nombres de abajo.

## Qué entregas

Guarda todo en esta carpeta, con estos nombres:

- `fidelidad.py`
- `diagnostico.py`
- `revisiones.jsonl`: la revisión de cada respuesta, una por línea; lo crea `fidelidad.py`.
- `salida.txt`: la salida de `diagnostico.py`.
- `nota.md`, completa.

## Ten en cuenta

- Este laboratorio llama a un modelo. Guarda tu API key en la variable `OPENAI_API_KEY`, nunca en un archivo.

## Cómo se revisa

Desde la carpeta principal del repositorio:

```bash
python check.py edd-m2-l4
```

La revisión confirma que tus entregables están completos y con el formato correcto. No ejecuta tu código, no usa tu API key y no juzga la calidad de tus conclusiones.

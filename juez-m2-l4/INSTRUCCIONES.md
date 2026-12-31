# Experimento de sesgos en tu juez

Curso: Evaluadores y LLM como juez. Los pasos completos están en la lección, en AgentikCert.

## Qué trae esta carpeta

- `politica.txt`: la política de devoluciones.
- `pares.csv`: 12 pares de respuestas.
- `nota.md`: la plantilla de tu nota, con los apartados de la lección.

El código está en la lección: cópialo en archivos con los nombres de abajo.

## Qué entregas

Guarda todo en esta carpeta, con estos nombres:

- `experimento.py`
- `resumir.py`
- `resultados_simple.csv`: las 24 comparaciones con la instrucción simple; lo crea `experimento.py simple`.
- `resultados_criterio.csv`: las 24 comparaciones con la instrucción con criterio; lo crea `experimento.py criterio`.
- `salida.txt`: la salida de `resumir.py`.
- `nota.md`, completa.

## Ten en cuenta

- Este laboratorio llama a un modelo. Guarda tu API key en la variable `OPENAI_API_KEY`, nunca en un archivo.

## Cómo se revisa

Desde la carpeta principal del repositorio:

```bash
python check.py juez-m2-l4
```

La revisión confirma que tus entregables están completos y con el formato correcto. No ejecuta tu código, no usa tu API key y no juzga la calidad de tus conclusiones.

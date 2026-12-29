# Suite de evaluación y trazas para tu agente

Curso: Tool use y function calling. Los pasos completos están en la lección, en AgentikCert.

## Qué trae esta carpeta

- `tracer.py`: guarda cada paso del agente.
- `agente.py`: el fragmento que muestra dónde registrar las trazas.
- `evals/run_evals.py`: el evaluador.
- `evals/cases.ejemplo.jsonl`: el formato de los casos.
- `plantilla-informe.md`: la estructura del informe.

## Qué entregas

Guarda todo en esta carpeta, con estos nombres:

- `evals/cases.jsonl`: 20 casos. Son 8 de `happy_path`, 3 de `multi_step`, 3 de `no_tool`, 3 de `ambiguity` y 3 de `security`.
- `evals/traces.jsonl`: trazas con pasos de tipo `llm` y `tool`.
- `evals/resultados_antes.json` y `evals/resultados_despues.json`.
- `INFORME.md`: con los títulos Resumen, Métricas, Fallos encontrados, Mejora aplicada y Siguiente paso.

## Ten en cuenta

- `agente.py` no corre por sí solo: intégralo con tu agente del laboratorio anterior y agrega sus imports.
- La revisión también prueba el evaluador.

## Cómo se revisa

Desde la carpeta principal del repositorio:

```bash
python check.py tool-m5-l3
```

La revisión confirma que tus entregables están completos y con el formato correcto. No usa tu API key y no juzga la calidad de tus conclusiones.

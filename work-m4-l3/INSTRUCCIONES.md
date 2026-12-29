# Implementar el mismo caso como workflow y como agente

Curso: Workflows vs agentes. Los pasos completos están en la lección, en AgentikCert.

## Qué trae esta carpeta

- `llm.py`: complétalo con la llamada a tu proveedor.
- `workflow.py` y `agente.py`: las dos versiones del mismo caso.
- `dataset.ejemplo.jsonl`: el formato de los tickets.

## Qué entregas

Guarda todo en esta carpeta, con estos nombres:

- `dataset.jsonl`: de 20 a 30 tickets con `id`, `texto`, `categoria`, `requiere_datos` y `notas`. Incluye las categorías `facturacion`, `tecnico`, `cuenta` y `escalar_humano`.
- `evaluar.py`: tu script que corre las dos versiones.
- `decision.md`: la tabla con las columnas Workflow y Agente, y una nota de 200 a 400 palabras.

## Ten en cuenta

- A `workflow.py` y `agente.py` les faltan los imports y las funciones de tu caso: complétalos antes de correrlos.

## Cómo se revisa

Desde la carpeta principal del repositorio:

```bash
python check.py work-m4-l3
```

La revisión confirma que tus entregables están completos y con el formato correcto. No usa tu API key y no juzga la calidad de tus conclusiones.

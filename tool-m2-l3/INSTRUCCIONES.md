# Refactorizar un catálogo de herramientas mal diseñado

Curso: Tool use y function calling. Los pasos completos están en la lección, en AgentikCert.

## Qué trae esta carpeta

- `catalogo_inicial.py`: el catálogo que vas a corregir.
- `harness.py`: mide qué herramienta elige el modelo.
- `eval_set.ejemplo.jsonl`: el formato de las peticiones.

## Qué entregas

Guarda todo en esta carpeta, con estos nombres:

- `eval_set.jsonl`: al menos 25 peticiones con `id` y `peticion`.
- `catalogo_final.py`: una lista con tus herramientas. Cada una con una descripción de 10 palabras o más, un esquema coherente y todos sus parámetros descritos.
- `baseline.json` y un `iteracion_1.json`, `iteracion_2.json`… por cada iteración.
- `informe.md`: la matriz de confusión inicial y la final, y el título Conclusiones.

## Cómo se revisa

Desde la carpeta principal del repositorio:

```bash
python check.py tool-m2-l3
```

La revisión confirma que tus entregables están completos y con el formato correcto. No usa tu API key y no juzga la calidad de tus conclusiones.

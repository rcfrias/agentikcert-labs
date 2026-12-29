# Suite de regresión para un prompt estructurado

Curso: Prompt engineering y salidas estructuradas. Los pasos completos están en la lección, en AgentikCert.

## Qué trae esta carpeta

- `evaluar.py` y `metricas.py`: corren los casos y calculan las métricas.
- `casos.ejemplo.jsonl`: el formato de los casos.

## Qué entregas

Guarda todo en esta carpeta, con estos nombres:

- `casos.jsonl`: 30 casos con `id`, `tipo`, `entrada`, `esperado` (`categoria`, `prioridad`, `producto`, `requiere_humano`) y `justificacion`. Son 12 de tipo `tipico`, 8 `limite`, 5 `adversarial` y 5 `sin_informacion`.
- `comparar.py`: tu script que compara dos versiones.
- `resultados_v1.json` y `resultados_v2.json`.
- `REGRESION.md`: de 80 a 600 palabras, con la tabla de métricas y tu decisión de desplegar o no.

## Ten en cuenta

- `evaluar.py` importa `ejecutar_pipeline` y `ESQUEMA` de `pipeline.py`. Ese archivo lo escribes tú, a partir de tu extractor del módulo anterior.

## Cómo se revisa

Desde la carpeta principal del repositorio:

```bash
python check.py prom-m4-l4
```

La revisión confirma que tus entregables están completos y con el formato correcto. No usa tu API key y no juzga la calidad de tus conclusiones.

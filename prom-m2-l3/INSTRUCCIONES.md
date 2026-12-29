# Extracción de datos de facturas con few-shot

Curso: Prompt engineering y salidas estructuradas. Los pasos completos están en la lección, en AgentikCert.

## Qué trae esta carpeta

- `evaluar.py`: calcula los aciertos por campo.
- `plantilla-prompt.txt` y `plantilla-ejemplos.txt`: una base para tus prompts.
- `facturas.ejemplo.jsonl`: el formato de las facturas.

## Qué entregas

Guarda todo en esta carpeta, con estos nombres:

- `facturas.jsonl`: al menos 20 facturas inventadas, con `id`, `texto` y `esperado` (`proveedor`, `fecha`, `importe_total`, `impuestos`).
- `dev.jsonl` (5 o 6 facturas) y `test.jsonl` (el resto), sin repetir ninguna.
- `prompt_v0.txt` y `prompt_v1.txt`.
- `informe.md`: la tabla de resultados y una nota de 40 a 200 palabras.

## Ten en cuenta

- `evaluar.py` importa `llamar_modelo` de `mi_llm.py`. Ese archivo lo escribes tú, con el proveedor que uses.
- No uses facturas reales de clientes.

## Cómo se revisa

Desde la carpeta principal del repositorio:

```bash
python check.py prom-m2-l3
```

La revisión confirma que tus entregables están completos y con el formato correcto. No usa tu API key y no juzga la calidad de tus conclusiones.

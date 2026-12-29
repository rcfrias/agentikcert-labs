# Pipeline de extracción con esquema validado

Curso: Prompt engineering y salidas estructuradas. Los pasos completos están en la lección, en AgentikCert.

## Qué trae esta carpeta

- `schema.py`: el esquema de Pydantic.
- `llm.py`: complétalo con la llamada a tu proveedor.
- `extractor.py`: extrae, valida y reintenta.
- `run_batch.py`: procesa todos los correos.

## Qué entregas

Guarda todo en esta carpeta, con estos nombres:

- `correos.jsonl`: al menos 15 correos, cada línea con `texto`.
- `resultados.jsonl`: un resultado por correo, con `ok` e `intentos`.
- `README.md`: tu documentación, de 100 a 900 palabras, con la tabla de resultados.

## Ten en cuenta

- La revisión también prueba tu `extractor.py` con respuestas simuladas.

## Cómo se revisa

Desde la carpeta principal del repositorio:

```bash
python check.py prom-m3-l4
```

La revisión confirma que tus entregables están completos y con el formato correcto. No usa tu API key y no juzga la calidad de tus conclusiones.

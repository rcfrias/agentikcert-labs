# Guardrails en paralelo y revisión de código por votación

Curso: Patrones de orquestación agéntica. Los pasos completos están en la lección, en AgentikCert.

## Qué trae esta carpeta

- `nota.md`: la plantilla de tu nota, con los apartados de la lección.

El código está en la lección: cópialo en archivos con los nombres de abajo.

## Qué entregas

Guarda todo en esta carpeta, con estos nombres:

- `llm_async.py`
- `guardrail.py`
- `votacion.py`
- `fragmentos.jsonl`: 12 fragmentos, uno por línea, con `id`, `codigo` y `esperado` (`bloquear` o `continuar`).
- `salida.txt`: la salida de `votacion.py`.
- `nota.md`, completa.

## Cómo se revisa

Desde la carpeta principal del repositorio:

```bash
python check.py orq-m3-l2
```

La revisión confirma que tus entregables están completos y con el formato correcto. No ejecuta tu código, no usa tu API key y no juzga la calidad de tus conclusiones.

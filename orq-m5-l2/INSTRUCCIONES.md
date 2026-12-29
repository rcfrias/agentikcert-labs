# Simplifica una arquitectura sobredimensionada

Curso: Patrones de orquestación agéntica. Los pasos completos están en la lección, en AgentikCert.

## Qué trae esta carpeta

- `politicas.txt`: las políticas del hotel que consulta tu flujo.
- `decision.md`: la plantilla de tu documento final, con los apartados de la lección.

El código está en la lección: cópialo en archivos con los nombres de abajo.

## Qué entregas

Guarda todo en esta carpeta, con estos nombres:

- `flujo.py`
- `ablacion.py`
- `casos.jsonl`: 20 casos, uno por línea, con `id`, `mensaje`, `debe`, `no_debe` y `persona`.
- `salida.txt`: la salida de `ablacion.py`, con la tabla de resultados.
- `decision.md`, completa.

## Ten en cuenta

- Copia `llm.py` desde `orq-m2-l2`.

## Cómo se revisa

Desde la carpeta principal del repositorio:

```bash
python check.py orq-m5-l2
```

La revisión confirma que tus entregables están completos y con el formato correcto. No ejecuta tu código, no usa tu API key y no juzga la calidad de tus conclusiones.

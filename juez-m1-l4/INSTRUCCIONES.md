# Tres evaluadores en código y sus pruebas

Curso: Evaluadores y LLM como juez. Los pasos completos están en la lección, en AgentikCert.

## Qué trae esta carpeta

- `ejemplos.jsonl`: 24 respuestas ya etiquetadas, ocho por evaluador.
- `nota.md`: la plantilla de tu nota, con los apartados de la lección.

El código está en la lección: cópialo en archivos con los nombres de abajo.

## Qué entregas

Guarda todo en esta carpeta, con estos nombres:

- `evaluadores_v1.py`
- `evaluadores_v2.py`
- `probar.py`
- `mis_ejemplos.jsonl`: tus seis ejemplos, `x1` a `x6`, uno por línea.
- `salida_v1.txt`: la salida de `probar.py evaluadores_v1`, con tus ejemplos.
- `salida_v2.txt`: la salida de `probar.py evaluadores_v2`, con tus ejemplos.
- `nota.md`, completa.

## Cómo se revisa

Desde la carpeta principal del repositorio:

```bash
python check.py juez-m1-l4
```

La revisión confirma que tus entregables están completos y con el formato correcto. No ejecuta tu código, no usa tu API key y no juzga la calidad de tus conclusiones.

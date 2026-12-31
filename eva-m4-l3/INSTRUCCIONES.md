# Construir y calibrar un juez de trayectorias

Curso: Evaluación de agentes. Los pasos completos están en la lección, en AgentikCert.

## Qué trae esta carpeta

- `llm.py`: el archivo de apoyo que llama a tu modelo. Ya está listo; no lo cambies.
- `nota.md`: la plantilla de tu nota, con los apartados de la lección.

El código está en la lección: cópialo en archivos con los nombres de abajo.

## Qué entregas

Guarda todo en esta carpeta, con estos nombres:

- `preparar.py`
- `etiquetar.py`
- `juez.py`
- `concordancia.py`
- `etiquetas.jsonl`: tus etiquetas, una por línea, con `id`, `fiel` y `nota`.
- `salida.txt`: la salida de `concordancia.py`.
- `nota.md`, completa.

## Ten en cuenta

- Copia `corridas.jsonl` desde `eva-m3-l3`.

## Cómo se revisa

Desde la carpeta principal del repositorio:

```bash
python check.py eva-m4-l3
```

La revisión confirma que tus entregables están completos y con el formato correcto. No ejecuta tu código, no usa tu API key y no juzga la calidad de tus conclusiones.

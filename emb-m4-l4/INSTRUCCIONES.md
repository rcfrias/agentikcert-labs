# Detecta tickets repetidos y etiqueta por ejemplos

Curso: Embeddings y búsqueda semántica. Los pasos completos están en la lección, en AgentikCert.

## Qué trae esta carpeta

- `ejemplos.csv`: los primeros ocho ejemplos; tú completas los 24.
- `tickets.csv`: los primeros ocho tickets; tú completas los demás.
- `nota.md`: la plantilla de tu nota, con los apartados de la lección.

El código está en la lección: cópialo en archivos con los nombres de abajo.

## Qué entregas

Guarda todo en esta carpeta, con estos nombres:

- `etiquetar_por_vecinos.py`
- `procesar.py`
- `ejemplos.csv`: 24 ejemplos, con `texto` y `etiqueta`.
- `tickets.csv`: 20 tickets o más, con `id`, `hora`, `texto` y `correcta`.
- `resultado.csv`: el resultado que escribe `procesar.py`.
- `nota.md`, completa.

## Ten en cuenta

- Copia `vectores.py` desde `emb-m1-l3`.
- El código de `etiquetar_por_vecinos.py` está en la lección anterior a este laboratorio.

## Cómo se revisa

Desde la carpeta principal del repositorio:

```bash
python check.py emb-m4-l4
```

La revisión confirma que tus entregables están completos y con el formato correcto. No ejecuta tu código, no usa tu API key y no juzga la calidad de tus conclusiones.

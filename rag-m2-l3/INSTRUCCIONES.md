# Convierte cuatro políticas en fragmentos con ubicación

Curso: Tu primer RAG con fuentes citadas. Los pasos completos están en la lección, en AgentikCert.

## Qué trae esta carpeta

- `documentos/devoluciones-v2.md`: la política de devoluciones anterior.
- `documentos/garantia-v2.md`: la política de garantía.
- `documentos/envios-v4.md`: la política de envíos.
- `nota.md`: la plantilla de tu nota, con los apartados de la lección.

El código está en la lección: cópialo en archivos con los nombres de abajo.

## Qué entregas

Guarda todo en esta carpeta, con estos nombres:

- `vectores.py`
- `fragmentar.py`
- `recuperar.py`
- `documentos/*.md`: los documentos que vas a fragmentar, incluida la política del laboratorio anterior, guardada como `devoluciones-v3.md`.
- `fragmentos.json`: los fragmentos que escribe `fragmentar.py`.
- `nota.md`, completa.

## Ten en cuenta

- La cuarta política es `politica.txt`, de `rag-m1-l3`. Cópiala a `documentos` con el nombre `devoluciones-v3.md`.

## Cómo se revisa

Desde la carpeta principal del repositorio:

```bash
python check.py rag-m2-l3
```

La revisión confirma que tus entregables están completos y con el formato correcto. No ejecuta tu código, no usa tu API key y no juzga la calidad de tus conclusiones.

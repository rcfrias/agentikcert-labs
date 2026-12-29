# RAG con citas sobre políticas internas en español

Curso: Contexto, memoria y RAG para agentes. Los pasos completos están en la lección, en AgentikCert.

## Qué trae esta carpeta

- `politicas/viaticos.md`: una política de ejemplo, con sus metadatos.
- `nota.md`: la plantilla de tu nota, con los apartados de la lección.

El código está en la lección: cópialo en archivos con los nombres de abajo.

## Qué entregas

Guarda todo en esta carpeta, con estos nombres:

- `indexar.py`
- `buscar.py`
- `comparar.py`
- `responder.py`
- `politicas/*.md`: tus políticas en Markdown, seis o más, con el formato de `viaticos.md`.
- `preguntas.json`: 15 preguntas de prueba, cada una con su `tipo`.
- `salida.txt`: la salida de `comparar.py`, con la tabla de los tres métodos.
- `nota.md`, completa.

## Ten en cuenta

- Copia `llm.py` desde `ctx-m1-l3`.

## Cómo se revisa

Desde la carpeta principal del repositorio:

```bash
python check.py ctx-m3-l3
```

La revisión confirma que tus entregables están completos y con el formato correcto. No ejecuta tu código, no usa tu API key y no juzga la calidad de tus conclusiones.

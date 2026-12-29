# Evalúa y endurece tu pipeline de RAG

Curso: Contexto, memoria y RAG para agentes. Los pasos completos están en la lección, en AgentikCert.

## Qué trae esta carpeta

- `nota.md`: la plantilla de tu nota, con los apartados de la lección.

El código está en la lección: cópialo en archivos con los nombres de abajo.

## Qué entregas

Guarda todo en esta carpeta, con estos nombres:

- `evaluar.py`
- `test_seguridad.py`
- `casos.json`: 24 casos, con `pregunta`, `tipo` y `reserva`.
- `informe-antes.txt`: el informe de `evaluar.py` antes de tus cambios.
- `informe-despues.txt`: el informe después de tus cambios.
- `nota.md`, completa.

## Ten en cuenta

- Copia `llm.py` desde `ctx-m1-l3`.
- Copia `buscar.py` desde `ctx-m3-l3`.
- Copia `responder.py` desde `ctx-m3-l3`.
- Copia también la carpeta `politicas` y el índice que creaste en `ctx-m3-l3`: `buscar.py` los necesita.

## Cómo se revisa

Desde la carpeta principal del repositorio:

```bash
python check.py ctx-m5-l3
```

La revisión confirma que tus entregables están completos y con el formato correcto. No ejecuta tu código, no usa tu API key y no juzga la calidad de tus conclusiones.

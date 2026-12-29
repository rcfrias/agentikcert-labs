# Prueba, corrige y documenta tu RAG

Curso: Tu primer RAG con fuentes citadas. Los pasos completos están en la lección, en AgentikCert.

## Qué trae esta carpeta

- `casos.csv`: los primeros seis casos; tú completas los 15.
- `ficha.md`: la plantilla de tu documento final, con los apartados de la lección.

El código está en la lección: cópialo en archivos con los nombres de abajo.

## Qué entregas

Guarda todo en esta carpeta, con estos nombres:

- `probar.py`
- `casos.csv`: 15 casos, con `id`, `pregunta`, `estado`, `fuentes` y `dato`.
- `corrida-antes.jsonl`: la corrida antes de tu cambio.
- `corrida-despues.jsonl`: la corrida después de tu cambio.
- `comparacion.txt`: la tabla que compara las dos corridas.
- `ficha.md`, completa.

## Ten en cuenta

- Copia `rag.py` desde `rag-m3-l4`.
- Copia `verificar.py` desde `rag-m3-l4`.
- Copia `recuperar.py` desde `rag-m2-l3`.
- Copia `vectores.py` desde `rag-m2-l3`.
- Copia `fragmentos.json` desde `rag-m2-l3`.

## Cómo se revisa

Desde la carpeta principal del repositorio:

```bash
python check.py rag-m4-l4
```

La revisión confirma que tus entregables están completos y con el formato correcto. No ejecuta tu código, no usa tu API key y no juzga la calidad de tus conclusiones.

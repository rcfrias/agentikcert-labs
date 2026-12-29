# Reunir 24 casos con un mapa de cobertura

Curso: Conjuntos de prueba y análisis de errores. Los pasos completos están en la lección, en AgentikCert.

## Qué trae esta carpeta

- `datos.txt`: la hoja de datos de la tienda, contra la que se revisan las respuestas.
- `mapa.csv`: cuántos casos necesitas por situación y dificultad.
- `nota.md`: la plantilla de tu nota, con los apartados de la lección.

El código está en la lección: cópialo en archivos con los nombres de abajo.

## Qué entregas

Guarda todo en esta carpeta, con estos nombres:

- `cobertura.py`
- `casos.csv`: 24 casos, con `id`, `grupo`, `situacion`, `dificultad` (`normal` o `dificil`), `origen` (`real`, `experto` o `escrito`), `pedido` y `mensaje`.
- `salida.txt`: la salida de `cobertura.py`.
- `nota.md`, completa.

## Cómo se revisa

Desde la carpeta principal del repositorio:

```bash
python check.py conj-m1-l4
```

La revisión confirma que tus entregables están completos y con el formato correcto. No ejecuta tu código, no usa tu API key y no juzga la calidad de tus conclusiones.

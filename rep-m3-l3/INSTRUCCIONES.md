# Genera y filtra 24 casos sintéticos

Curso: Conjuntos de prueba representativos (y casos límite). Los pasos completos están en la lección, en AgentikCert.

## Qué trae esta carpeta

- `reales.csv`: 12 mensajes de partida, que en el ejercicio cuentan como reales.
- `nota.md`: la plantilla de tu nota, con los apartados de la lección.

El código está en la lección: cópialo en archivos con los nombres de abajo.

## Qué entregas

Guarda todo en esta carpeta, con estos nombres:

- `especificar.py`
- `generar.py`
- `filtrar.py`
- `comparar.py`
- `sinteticos.csv`: los mensajes generados; lo crea `generar.py`.
- `filtrados.csv`: los mismos mensajes con el motivo de descarte; lo crea `filtrar.py`.
- `ciego.csv`: la lectura a ciegas, con `creo_que_es` y `situacion_leida` llenas.
- `salida.txt`: la salida de `comparar.py`.
- `nota.md`, completa.

## Ten en cuenta

- Este laboratorio llama a un modelo. Guarda tu API key en la variable `OPENAI_API_KEY`, nunca en un archivo.
- No abras `clave.csv` antes de terminar la lectura a ciegas.

## Cómo se revisa

Desde la carpeta principal del repositorio:

```bash
python check.py rep-m3-l3
```

La revisión confirma que tus entregables están completos y con el formato correcto. No ejecuta tu código, no usa tu API key y no juzga la calidad de tus conclusiones.

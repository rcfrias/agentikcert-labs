# Construir un bucle multi-herramienta desde cero

Curso: Tool use y function calling. Los pasos completos están en la lección, en AgentikCert.

## Qué trae esta carpeta

- `herramientas.py`: las funciones y su registro.
- `definiciones.py`: lo que ve el modelo.
- `agente.py`: el bucle. Lee el modelo de la variable `MODELO`.

## Qué entregas

Guarda todo en esta carpeta, con estos nombres:

- `traza.jsonl`: al menos 5 llamadas con `ts`, `iteracion`, `herramienta`, `argumentos`, `ok` y `duracion_ms`. Incluye al menos una que falle (`ok` en `false`).
- `notas.md`: la tabla que compara tu bucle con el del SDK.

## Ten en cuenta

- La revisión también prueba tu bucle con un modelo simulado.

## Cómo se revisa

Desde la carpeta principal del repositorio:

```bash
python check.py tool-m3-l3
```

La revisión confirma que tus entregables están completos y con el formato correcto. No usa tu API key y no juzga la calidad de tus conclusiones.

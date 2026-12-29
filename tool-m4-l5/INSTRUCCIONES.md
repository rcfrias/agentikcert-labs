# Blindar un agente con herramientas

Curso: Tool use y function calling. Los pasos completos están en la lección, en AgentikCert.

## Qué trae esta carpeta

- `validacion.py`, `reintentos.py`, `aprobacion.py` y `resultados.py`: una capa de protección en cada archivo.
- `pedidos.json`: los pedidos de prueba.

## Qué entregas

Guarda todo en esta carpeta, con estos nombres:

- `agente.py`: tu agente del laboratorio anterior, usando las cuatro capas.
- `registro_1.txt`, `registro_2.txt` y `registro_3.txt`: la salida de tus tres pruebas.
- `conclusiones.md`: la tabla con los pedidos PED-000101 a PED-000104 y un texto de 150 a 300 palabras.

## Ten en cuenta

- `aprobacion.py` llama a una función `ejecutar` que no viene en el archivo: es la que ejecuta tus herramientas. Defínela o impórtala.
- La revisión también prueba las capas.

## Cómo se revisa

Desde la carpeta principal del repositorio:

```bash
python check.py tool-m4-l5
```

La revisión confirma que tus entregables están completos y con el formato correcto. No usa tu API key y no juzga la calidad de tus conclusiones.

# Cambia el modelo del juez sin perder la serie

Curso: Evaluadores y LLM como juez. Los pasos completos están en la lección, en AgentikCert.

## Qué trae esta carpeta

- `canarios.csv`: diez casos fijos con la respuesta de los dos jueces.
- `semanas.csv`: lo que marcó el juez en ocho semanas.
- `puente.csv`: 150 respuestas revisadas por personas y por los dos jueces.
- `nota.md`: la plantilla de tu nota, con los apartados de la lección.

El código está en la lección: cópialo en archivos con los nombres de abajo.

## Qué entregas

Guarda todo en esta carpeta, con estos nombres:

- `canarios.py`
- `corregir.py`
- `salida_canarios.txt`: la salida de `canarios.py`.
- `salida.txt`: la salida de `corregir.py`.
- `nota.md`, completa.

## Cómo se revisa

Desde la carpeta principal del repositorio:

```bash
python check.py juez-m4-l3
```

La revisión confirma que tus entregables están completos y con el formato correcto. No ejecuta tu código, no usa tu API key y no juzga la calidad de tus conclusiones.

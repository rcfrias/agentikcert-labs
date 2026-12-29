# Tu primera llamada a la API y anatomía de la respuesta

Curso: Fundamentos de LLMs para builders. Los pasos completos están en la lección, en AgentikCert.

## Qué trae esta carpeta

- `lab_api.py`: las llamadas de los experimentos. Cambia `MODELO` por el modelo que uses.

## Qué entregas

Guarda todo en esta carpeta, con estos nombres:

- `registro_llamadas.csv`: al menos 6 llamadas de 3 experimentos distintos o más. Columnas: `fecha`, `experimento`, `modelo`, `n_mensajes`, `parametros`, `tokens_entrada`, `tokens_salida`, `finish_reason`, `latencia_s`, `respuesta`.
- `respuestas.md`: tus respuestas a las tres preguntas, en 5 a 8 líneas.

## Cómo se revisa

Desde la carpeta principal del repositorio:

```bash
python check.py fund-m1-l3
```

La revisión confirma que tus entregables están completos y con el formato correcto. No usa tu API key y no juzga la calidad de tus conclusiones.

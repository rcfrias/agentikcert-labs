# Calculadora de costo y latencia para un caso real

Curso: Fundamentos de LLMs para builders. Los pasos completos están en la lección, en AgentikCert.

## Qué trae esta carpeta

- `medir.py`: mide tokens, costo y latencia. Llena `MODELOS` con tus dos modelos y sus precios vigentes.
- `correos.ejemplo.jsonl`: el formato de los correos.

## Qué entregas

Guarda todo en esta carpeta, con estos nombres:

- `correos.jsonl`: de 20 a 30 correos, cada línea con `id` y `texto`.
- `resultados.csv`: columnas `modelo`, `id`, `tokens_in`, `tokens_out`, `costo`, `ttft`, `latencia`, `resumen`. Al menos dos modelos, y cada uno con todos los correos.
- `informe.md`: la tabla comparativa y los títulos Recomendación, Costo mensual, Latencia, Calidad, Riesgos y limitaciones, y Qué vigilarías.

## Cómo se revisa

Desde la carpeta principal del repositorio:

```bash
python check.py fund-m3-l3
```

La revisión confirma que tus entregables están completos y con el formato correcto. No usa tu API key y no juzga la calidad de tus conclusiones.

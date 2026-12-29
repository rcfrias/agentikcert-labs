# Medir la variabilidad y el impacto del contexto

Curso: Fundamentos de LLMs para builders. Los pasos completos están en la lección, en AgentikCert.

## Qué trae esta carpeta

- `consistencia.py`: repite cada clasificación para medir la variabilidad.
- `ventana.py`: mide el efecto del contexto.
- `plantilla-configuracion.txt`: los 7 campos de la configuración recomendada.

## Qué entregas

Guarda todo en esta carpeta, con estos nombres:

- `tickets.csv`: de 15 a 20 tickets, con columnas `id`, `texto` y `etiqueta_esperada` (`FACTURACION`, `INCIDENCIA_TECNICA`, `ACCESO_CUENTA`, `SOLICITUD_FUNCIONALIDAD` u `OTRO`).
- `relleno.txt`: el texto de relleno para la prueba de contexto.
- `informe.md`: con los títulos Contexto, Resultados de temperatura (con tabla), Resultados de contexto, Configuración recomendada (los 7 campos llenos) y Limitaciones.

## Ten en cuenta

- Cambia `MODELO` en los dos scripts por el modelo que uses.

## Cómo se revisa

Desde la carpeta principal del repositorio:

```bash
python check.py fund-m2-l3
```

La revisión confirma que tus entregables están completos y con el formato correcto. No usa tu API key y no juzga la calidad de tus conclusiones.

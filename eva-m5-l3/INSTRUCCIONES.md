# Pipeline de evaluación automatizado

Curso: Evaluación de agentes. Los pasos completos están en la lección, en AgentikCert.

## Qué trae esta carpeta

- `nota.md`: la plantilla de tu nota, con los apartados de la lección.

El código está en la lección: cópialo en archivos con los nombres de abajo.

## Qué entregas

Guarda todo en esta carpeta, con estos nombres:

- `comparar.py`
- `test_comparar.py`
- `linea_base.json`: la línea base con la que comparas.
- `../.github/workflows/evaluacion.yml`: el flujo de GitHub Actions, en la raíz del repositorio.
- `nota.md`, completa.

## Ten en cuenta

- Copia `mundo.py` desde `eva-m3-l3`.
- Copia `agente.py` desde `eva-m3-l3`.
- Copia `evaluadores.py` desde `eva-m3-l3`.
- Copia `correr.py` desde `eva-m3-l3`.
- Copia `caso.py` desde `eva-m2-l4`.
- Copia también `casos.jsonl` y `manifiesto.json`.
- GitHub solo ejecuta los flujos que están en `.github/workflows`, en la raíz del repositorio. Como tu código vive en esta carpeta, agrega estas tres líneas al flujo de la lección, debajo de `timeout-minutes: 30` y con la misma sangría:

  ```yaml
      defaults:
        run:
          working-directory: eva-m5-l3
  ```
- En la nota, pega el enlace a la solicitud de cambio que quedó bloqueada.
- El flujo instala las dependencias desde esta carpeta. Copia aquí el archivo `requirements.txt` de la carpeta principal.

## Cómo se revisa

Desde la carpeta principal del repositorio:

```bash
python check.py eva-m5-l3
```

La revisión confirma que tus entregables están completos y con el formato correcto. No ejecuta tu código, no usa tu API key y no juzga la calidad de tus conclusiones.

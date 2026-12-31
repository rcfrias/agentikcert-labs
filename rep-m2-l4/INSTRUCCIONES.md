# Cobertura por pares y casos de frontera

Curso: Conjuntos de prueba representativos (y casos límite). Los pasos completos están en la lección, en AgentikCert.

## Qué trae esta carpeta

- `dimensiones.json`: las dimensiones y sus valores.
- `fronteras.csv`: los casos de frontera; te falta llenar `esperado`.
- `nota.md`: la plantilla de tu nota, con los apartados de la lección.

El código está en la lección: cópialo en archivos con los nombres de abajo.

## Qué entregas

Guarda todo en esta carpeta, con estos nombres:

- `sistema.py`
- `pares.py`
- `probar.py`
- `fronteras.csv`: los 10 casos de frontera, con `esperado` (`dentro`, `fuera` o `preguntar`).
- `casos.csv`: los 12 casos por pares; lo crea `pares.py` y tú llenas `mensaje` y `esperado`.
- `salida.txt`: la salida de `probar.py`.
- `nota.md`, completa.

## Ten en cuenta

- No corrijas `sistema.py`: sus defectos son parte del ejercicio.

## Cómo se revisa

Desde la carpeta principal del repositorio:

```bash
python check.py rep-m2-l4
```

La revisión confirma que tus entregables están completos y con el formato correcto. No ejecuta tu código, no usa tu API key y no juzga la calidad de tus conclusiones.

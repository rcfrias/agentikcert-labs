from openai import OpenAI
import pandas as pd
from collections import Counter

client = OpenAI()  # usa tu clave en la variable de entorno
MODELO = "tu-modelo"
CATEGORIAS = ["FACTURACION", "INCIDENCIA_TECNICA", "ACCESO_CUENTA",
              "SOLICITUD_FUNCIONALIDAD", "OTRO"]

PROMPT_SISTEMA = (
    "Clasifica el ticket en UNA de estas categorías: "
    + ", ".join(CATEGORIAS)
    + ". Responde solo con el nombre exacto de la categoría."
)

relleno = open("relleno.txt", encoding="utf-8").read()
DATO = "Nota interna: el código de autorización para reembolsos excepcionales este trimestre es AZUL-7342."
PREGUNTA = "¿Cuál es el código de autorización para reembolsos excepcionales? Responde solo con el código."
POSICIONES = [0.0, 0.25, 0.5, 0.75, 1.0]
INTENTOS = 3

def insertar(texto, dato, pos):
    corte = int(len(texto) * pos)
    # ajusta el corte al siguiente salto de línea para no partir frases
    salto = texto.find("\n", corte)
    corte = salto if salto != -1 else corte
    return texto[:corte] + "\n" + dato + "\n" + texto[corte:]

resultados = []
for pos in POSICIONES:
    contexto = insertar(relleno, DATO, pos)
    aciertos = 0
    for _ in range(INTENTOS):
        r = client.chat.completions.create(
            model=MODELO,
            temperature=0,
            messages=[{"role": "user", "content": contexto + "\n\n" + PREGUNTA}],
        )
        aciertos += "AZUL-7342" in r.choices[0].message.content
        uso = r.usage
    resultados.append({"posicion": pos, "aciertos": aciertos,
                       "tokens_entrada": uso.prompt_tokens})

print(pd.DataFrame(resultados))

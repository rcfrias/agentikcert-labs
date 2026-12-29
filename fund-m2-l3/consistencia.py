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

def clasificar(texto, temperatura):
    r = client.chat.completions.create(
        model=MODELO,
        temperature=temperatura,
        messages=[
            {"role": "system", "content": PROMPT_SISTEMA},
            {"role": "user", "content": texto},
        ],
    )
    return r.choices[0].message.content.strip()

tickets = pd.read_csv("tickets.csv")
TEMPERATURAS = [0.0, 0.5, 1.0, 1.5]
REPETICIONES = 5
filas = []

for t in TEMPERATURAS:
    for _, tk in tickets.iterrows():
        respuestas = [clasificar(tk.texto, t) for _ in range(REPETICIONES)]
        conteo = Counter(respuestas)
        mayoritaria, frecuencia = conteo.most_common(1)[0]
        filas.append({
            "temperatura": t,
            "id": tk.id,
            "consistencia": frecuencia / REPETICIONES,
            "acierto": mayoritaria == tk.etiqueta_esperada,
            "fuera_de_formato": sum(r not in CATEGORIAS for r in respuestas),
            "respuestas": respuestas,
        })

df = pd.DataFrame(filas)
print(df.groupby("temperatura")[["consistencia", "acierto", "fuera_de_formato"]].mean())

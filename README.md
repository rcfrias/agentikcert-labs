# Laboratorios de AgentikCert

Los 72 laboratorios de los cursos de AgentikCert. Cada carpeta es un laboratorio, con sus archivos de partida y sus instrucciones. Usas este mismo repositorio para todos.

## Cómo empezar

1. Haz clic en **Use this template** para crear tu propio repositorio y clónalo.
2. Instala las dependencias (Python 3.10 o más reciente):

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

   En Windows, activa el entorno con `.venv\Scripts\activate`.
3. Abre la carpeta del laboratorio que te toca, lee su `INSTRUCCIONES.md` y sigue los pasos de la lección.
4. Revisa tu avance hasta que todo pase:

   ```bash
   python check.py fund-m1-l3
   ```

   Cambia `fund-m1-l3` por la carpeta de tu laboratorio. Con `python check.py --lista` ves todos.
5. Sube tus cambios. GitHub Actions repite la revisión de los laboratorios que ya empezaste.
6. Vuelve a la lección, confirma que tus revisiones pasaron y márcala como completada.

## Tu API key

Las revisiones no necesitan API key. Para correr los scripts contra un modelo usa **tu propia** API key, en la variable de entorno de tu proveedor (`OPENAI_API_KEY` o `ANTHROPIC_API_KEY`). No la escribas en el código ni la subas al repositorio, y **nunca la pegues en AgentikCert**: la plataforma no la pide, no la recibe y no la guarda.

## Laboratorios

### Agents & Workflows: Foundations

#### Fundamentos de LLMs para builders

| Carpeta | Laboratorio |
|---|---|
| [`fund-m1-l3`](fund-m1-l3/INSTRUCCIONES.md) | Tu primera llamada a la API y anatomía de la respuesta |
| [`fund-m2-l3`](fund-m2-l3/INSTRUCCIONES.md) | Medir la variabilidad y el impacto del contexto |
| [`fund-m3-l3`](fund-m3-l3/INSTRUCCIONES.md) | Calculadora de costo y latencia para un caso real |
| [`fund-m4-l4`](fund-m4-l4/INSTRUCCIONES.md) | Evaluar la idoneidad de tres procesos de negocio |

#### Prompt engineering y salidas estructuradas

| Carpeta | Laboratorio |
|---|---|
| [`prom-m1-l4`](prom-m1-l4/INSTRUCCIONES.md) | Reescribir un prompt de clasificación de tickets |
| [`prom-m2-l3`](prom-m2-l3/INSTRUCCIONES.md) | Extracción de datos de facturas con few-shot |
| [`prom-m3-l4`](prom-m3-l4/INSTRUCCIONES.md) | Pipeline de extracción con esquema validado |
| [`prom-m4-l4`](prom-m4-l4/INSTRUCCIONES.md) | Suite de regresión para un prompt estructurado |

#### Tool use y function calling

| Carpeta | Laboratorio |
|---|---|
| [`tool-m1-l3`](tool-m1-l3/INSTRUCCIONES.md) | Tu primera llamada a herramienta |
| [`tool-m2-l3`](tool-m2-l3/INSTRUCCIONES.md) | Refactorizar un catálogo de herramientas mal diseñado |
| [`tool-m3-l3`](tool-m3-l3/INSTRUCCIONES.md) | Construir un bucle multi-herramienta desde cero |
| [`tool-m4-l5`](tool-m4-l5/INSTRUCCIONES.md) | Blindar un agente con herramientas |
| [`tool-m5-l3`](tool-m5-l3/INSTRUCCIONES.md) | Suite de evaluación y trazas para tu agente |

#### Workflows vs agentes

| Carpeta | Laboratorio |
|---|---|
| [`work-m2-l3`](work-m2-l3/INSTRUCCIONES.md) | Decidir sobre cinco casos de negocio |
| [`work-m3-l3`](work-m3-l3/INSTRUCCIONES.md) | Mapear un proceso de atención al cliente |
| [`work-m4-l3`](work-m4-l3/INSTRUCCIONES.md) | Implementar el mismo caso como workflow y como agente |
| [`work-m5-l2`](work-m5-l2/INSTRUCCIONES.md) | ADR para un proceso de tu elección |

### Agentic Workflow Architect

#### Patrones de orquestación agéntica

| Carpeta | Laboratorio |
|---|---|
| [`orq-m2-l2`](orq-m2-l2/INSTRUCCIONES.md) | Cadena de propuestas comerciales con puertas |
| [`orq-m2-l4`](orq-m2-l4/INSTRUCCIONES.md) | Router de tickets con respaldo medido |
| [`orq-m3-l2`](orq-m3-l2/INSTRUCCIONES.md) | Guardrails en paralelo y revisión de código por votación |
| [`orq-m4-l2`](orq-m4-l2/INSTRUCCIONES.md) | Orquestador que investiga con límites y trazas |
| [`orq-m4-l4`](orq-m4-l4/INSTRUCCIONES.md) | Traducción técnica con evaluador y límite de rondas |
| [`orq-m5-l2`](orq-m5-l2/INSTRUCCIONES.md) | Simplifica una arquitectura sobredimensionada |

#### Contexto, memoria y RAG para agentes

| Carpeta | Laboratorio |
|---|---|
| [`ctx-m1-l3`](ctx-m1-l3/INSTRUCCIONES.md) | Presupuesto de contexto para un agente de soporte |
| [`ctx-m2-l3`](ctx-m2-l3/INSTRUCCIONES.md) | Memoria persistente para un asistente de ventas |
| [`ctx-m3-l3`](ctx-m3-l3/INSTRUCCIONES.md) | RAG con citas sobre políticas internas en español |
| [`ctx-m4-l3`](ctx-m4-l3/INSTRUCCIONES.md) | Agente investigador con documentos, base de datos y tickets |
| [`ctx-m5-l3`](ctx-m5-l3/INSTRUCCIONES.md) | Evalúa y endurece tu pipeline de RAG |

#### Human-in-the-loop y manejo de errores

| Carpeta | Laboratorio |
|---|---|
| [`hitl-m2-l2`](hitl-m2-l2/INSTRUCCIONES.md) | Aprobación humana antes de una acción irreversible |
| [`hitl-m3-l4`](hitl-m3-l4/INSTRUCCIONES.md) | Robustecer un agente frente a fallos de herramientas |
| [`hitl-m4-l4`](hitl-m4-l4/INSTRUCCIONES.md) | Flujo completo con recuperación y escalado |

#### Evaluación de agentes

| Carpeta | Laboratorio |
|---|---|
| [`eva-m1-l3`](eva-m1-l3/INSTRUCCIONES.md) | Análisis de errores sobre trazas de un agente |
| [`eva-m2-l4`](eva-m2-l4/INSTRUCCIONES.md) | Construir un conjunto de evaluación versionado |
| [`eva-m3-l3`](eva-m3-l3/INSTRUCCIONES.md) | Implementar evaluadores deterministas en código |
| [`eva-m4-l3`](eva-m4-l3/INSTRUCCIONES.md) | Construir y calibrar un juez de trayectorias |
| [`eva-m5-l3`](eva-m5-l3/INSTRUCCIONES.md) | Pipeline de evaluación automatizado |

#### Contexto, costo y elección de modelo

| Carpeta | Laboratorio |
|---|---|
| [`costo-m1-l3`](costo-m1-l3/INSTRUCCIONES.md) | Descubre qué parte del contexto gasta más |
| [`costo-m2-l4`](costo-m2-l4/INSTRUCCIONES.md) | Ordena un contexto desordenado y mide el efecto |
| [`costo-m3-l4`](costo-m3-l4/INSTRUCCIONES.md) | Compara tres modelos con tus propios casos |
| [`costo-m4-l3`](costo-m4-l3/INSTRUCCIONES.md) | Arma una cascada y decide si vale la pena |

#### Embeddings y búsqueda semántica

| Carpeta | Laboratorio |
|---|---|
| [`emb-m1-l3`](emb-m1-l3/INSTRUCCIONES.md) | Explora qué considera parecido tu modelo |
| [`emb-m2-l4`](emb-m2-l4/INSTRUCCIONES.md) | Construye un buscador de preguntas frecuentes |
| [`emb-m3-l3`](emb-m3-l3/INSTRUCCIONES.md) | Mide tu buscador contra una búsqueda por palabras |
| [`emb-m4-l4`](emb-m4-l4/INSTRUCCIONES.md) | Detecta tickets repetidos y etiqueta por ejemplos |

#### Tu primer RAG con fuentes citadas

| Carpeta | Laboratorio |
|---|---|
| [`rag-m1-l3`](rag-m1-l3/INSTRUCCIONES.md) | La misma pregunta con documento y sin documento |
| [`rag-m2-l3`](rag-m2-l3/INSTRUCCIONES.md) | Convierte cuatro políticas en fragmentos con ubicación |
| [`rag-m3-l4`](rag-m3-l4/INSTRUCCIONES.md) | Tu RAG de punta a punta |
| [`rag-m4-l4`](rag-m4-l4/INSTRUCCIONES.md) | Prueba, corrige y documenta tu RAG |

#### Criterios de éxito y rúbricas

| Carpeta | Laboratorio |
|---|---|
| [`crit-m1-l3`](crit-m1-l3/INSTRUCCIONES.md) | Leer doce respuestas y anotar lo que falla |
| [`crit-m2-l4`](crit-m2-l4/INSTRUCCIONES.md) | Escribir la hoja de criterios y tres reglas |
| [`crit-m3-l4`](crit-m3-l4/INSTRUCCIONES.md) | Calificar en pareja y corregir la rúbrica |
| [`crit-m4-l3`](crit-m4-l3/INSTRUCCIONES.md) | Decidir entre dos versiones |

#### Conjuntos de prueba y análisis de errores

| Carpeta | Laboratorio |
|---|---|
| [`conj-m1-l4`](conj-m1-l4/INSTRUCCIONES.md) | Reunir 24 casos con un mapa de cobertura |
| [`conj-m2-l3`](conj-m2-l3/INSTRUCCIONES.md) | Completar, validar y separar el conjunto |
| [`conj-m3-l4`](conj-m3-l4/INSTRUCCIONES.md) | Analizar dieciséis registros |
| [`conj-m4-l3`](conj-m4-l3/INSTRUCCIONES.md) | Corregir una causa y comprobarla |

#### Métricas básicas y revisión humana

| Carpeta | Laboratorio |
|---|---|
| [`metr-m1-l4`](metr-m1-l4/INSTRUCCIONES.md) | Estimar las fallas de una semana |
| [`metr-m2-l4`](metr-m2-l4/INSTRUCCIONES.md) | Escoger entre dos detectores de urgencias |
| [`metr-m3-l4`](metr-m3-l4/INSTRUCCIONES.md) | Diseñar una cola de revisión |
| [`metr-m4-l2`](metr-m4-l2/INSTRUCCIONES.md) | Corregir y presentar un reporte semanal |

#### Conjuntos de prueba representativos (y casos límite)

| Carpeta | Laboratorio |
|---|---|
| [`rep-m1-l3`](rep-m1-l3/INSTRUCCIONES.md) | Una muestra de 60 entre 2,000 conversaciones |
| [`rep-m2-l4`](rep-m2-l4/INSTRUCCIONES.md) | Cobertura por pares y casos de frontera |
| [`rep-m3-l3`](rep-m3-l3/INSTRUCCIONES.md) | Genera y filtra 24 casos sintéticos |
| [`rep-m4-l4`](rep-m4-l4/INSTRUCCIONES.md) | Calcula el tamaño y escribe la ficha del conjunto |

#### Evaluadores y LLM como juez

| Carpeta | Laboratorio |
|---|---|
| [`juez-m1-l4`](juez-m1-l4/INSTRUCCIONES.md) | Tres evaluadores en código y sus pruebas |
| [`juez-m2-l4`](juez-m2-l4/INSTRUCCIONES.md) | Experimento de sesgos en tu juez |
| [`juez-m3-l3`](juez-m3-l3/INSTRUCCIONES.md) | Calibra un juez contra dos personas |
| [`juez-m4-l3`](juez-m4-l3/INSTRUCCIONES.md) | Cambia el modelo del juez sin perder la serie |

#### Evaluación de RAG y desarrollo guiado por evaluaciones

| Carpeta | Laboratorio |
|---|---|
| [`edd-m1-l3`](edd-m1-l3/INSTRUCCIONES.md) | Compara dos buscadores |
| [`edd-m2-l4`](edd-m2-l4/INSTRUCCIONES.md) | Evalúa la fidelidad y diagnostica |
| [`edd-m3-l3`](edd-m3-l3/INSTRUCCIONES.md) | Mejora un RAG en tres experimentos |
| [`edd-m4-l4`](edd-m4-l4/INSTRUCCIONES.md) | Construye una puerta de liberación |

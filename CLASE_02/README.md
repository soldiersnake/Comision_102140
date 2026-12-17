# Extractor de información técnica

Recibe un texto técnico suelto (un log de error, una descripción de arquitectura,
un mensaje de un compañero) y devuelve lo importante **ordenado y validado**:
qué tecnologías aparecen, qué tan crítico es el problema y un resumen corto.

El flujo es una cadena de LangChain:

```
texto → prompt → modelo (con el formulario) → AnalisisTecnico
```

## Requisitos

- Python 3.12 o más nuevo.

## Instalación

Desde la carpeta del proyecto:

```bash
# 1) Crear el entorno virtual (una carpeta .venv con las dependencias adentro)
python -m venv .venv

# 2) Activarlo
#    En PowerShell (Windows):
.venv\Scripts\Activate.ps1
#    En bash/macOS/Linux:
#    source .venv/bin/activate

# 3) Instalar las dependencias
pip install -r requirements.txt
```

## Configuración

Copiá `.env.example` como `.env` y editá lo que necesites:

```bash
copy .env.example .env     # Windows
# cp .env.example .env     # macOS/Linux
```

Con `LLM_PROVIDER=mock` el programa funciona sin keys y **no gasta tokens**:
usa un modelo falso que siempre responde lo mismo (ideal para probar y para clase).
Para un modelo real, poné `LLM_PROVIDER=openai` o `LLM_PROVIDER=anthropic` y
completá tu API key en el `.env` (que nunca se sube a git).

## Cómo correrlo

```bash
python main.py
```

Analiza este log de ejemplo:

```
ERROR 503 en /api/pedidos: la API en FastAPI no responde en horario pico.
Redis devuelve timeouts y PostgreSQL llegó al máximo de conexiones.
```

y muestra la salida como JSON:

```json
{
  "tecnologias": [
    "FastAPI",
    "Redis",
    "PostgreSQL"
  ],
  "nivel_de_criticidad": "alta",
  "resumen_tecnico": "API con caché en Redis y base PostgreSQL; se cae con muchas conexiones."
}
```

Si el modelo falla tras 3 intentos (o no hay red, o la key es inválida), el
programa muestra el error en el log y termina sin romperse.

## Tests

Los tests usan modelos falsos: no gastan tokens ni necesitan key.

```bash
python -m pytest -v
```

Tiene que ver `3 passed`.

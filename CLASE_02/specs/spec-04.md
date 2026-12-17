# spec-04 · El modelo (`chain.py`)

**Estado:** IMPLEMENTADO
<!-- PENDIENTE → APROBADO (lo cambia el profesor) → IMPLEMENTADO (lo cambia el agente) -->

**Paso del plan:** 4 · **Archivos que toca:** `chain.py`

## Qué se hace
Agregamos a `chain.py` el bloque del modelo: `crear_extractor()` elige el proveedor
según `LLM_PROVIDER` del `.env` (OpenAI, Anthropic o el falso) y lo deja para que
responda un `AnalisisTecnico` (`with_structured_output`). El falso (`extractor_falso`)
no llama a ninguna API: sirve para el `mock` y para los tests, sin key y sin gastar.

## Nombres que se usan
- `crear_extractor()` (en `chain.py`): nada → modelo que responde un `AnalisisTecnico`.
- `extractor_falso(mensajes)` (en `chain.py`): mensajes → siempre el mismo `AnalisisTecnico`.

## Criterios de aceptación
- [x] `crear_extractor()` devuelve, según `LLM_PROVIDER`: `ChatOpenAI(...).with_structured_output(AnalisisTecnico)` si es `openai`, `ChatAnthropic(...).with_structured_output(AnalisisTecnico)` si es `anthropic`, o `RunnableLambda(extractor_falso)` si es `mock`.
- [x] No hay keys ni nombres de modelo escritos en el código: salen de `config.py` (que lee el `.env`).
- [x] `extractor_falso(mensajes)` acepta lo que le llegue y devuelve siempre el mismo `AnalisisTecnico`, sin llamar a ninguna API (sin key, sin gastar tokens).
- [x] La verificación del paso: `python -c "from chain import crear_extractor; print(crear_extractor().invoke('hola'))"` → muestra un `AnalisisTecnico` (con el `mock` del `.env`, sin gastar tokens).
- [x] Cada bloque del código nuevo tiene su comentario en español simple (`AGENTS.md`).

## Fuera de este paso
- `crear_cadena()` y `process_text()` (paso 5): todavía no se arma la cadena ni los reintentos.
- `main.py`, `tests/` y `README.md` (pasos 6, 7 y 8).

## Commit sugerido

```bash
git add chain.py specs/spec-04.md PLAN.md
git commit -m "feat: extractor con proveedor elegible y modelo falso (spec-04)"
```

Qué cambió: se agregó a `chain.py` el bloque del modelo. `crear_extractor()`
elige el proveedor según `LLM_PROVIDER` (`openai`, `anthropic` o `mock`) y lo
deja para responder un `AnalisisTecnico`; `extractor_falso()` devuelve siempre
el mismo análisis sin llamar a ninguna API (lo usan el mock y los tests).

# spec-05 · La cadena y los reintentos (`chain.py`)

**Estado:** IMPLEMENTADO
<!-- PENDIENTE → APROBADO (lo cambia el profesor) → IMPLEMENTADO (lo cambia el agente) -->

**Paso del plan:** 5 · **Archivos que toca:** `chain.py`

## Qué se hace
Completamos `chain.py` con los últimos dos bloques. `crear_cadena(extractor=None)`
arma la cadena LCEL: `prompt | extractor` con reintentos (hasta 3 intentos si el
formulario sale mal). `process_text(texto, cadena=None)` es la función principal:
`async`, corre la cadena con `ainvoke`, escribe un log de éxito o de error y
devuelve `None` si todo falla (el programa no se cae, como pide la SPEC).

## Nombres que se usan
- `crear_cadena(extractor=None)` (en `chain.py`): un extractor opcional (los tests pasan uno falso) → la cadena `prompt | extractor.with_retry(...)`.
- `async process_text(texto, cadena=None)` (en `chain.py`): un texto → `AnalisisTecnico` o `None` si falla.

## Criterios de aceptación
- [x] `crear_cadena(extractor=None)` devuelve `prompt | extractor` con reintentos de hasta 3 intentos (`.with_retry(...)`); si no le pasan extractor, usa `crear_extractor()`.
- [x] `process_text` es `async`, usa `ainvoke` y le pasa `{'texto': texto}` a la cadena.
- [x] Con la cadena del mock, `process_text` devuelve un `AnalisisTecnico` y escribe un log de éxito.
- [x] Si el extractor falla todos los intentos (o no hay red, o la key es inválida), `process_text` escribe un log de error y devuelve `None`: el programa no se cae.
- [x] La verificación del paso: `python -c "import asyncio; from chain import process_text; print(asyncio.run(process_text('Redis no responde')))"` → muestra un `AnalisisTecnico` (el del mock, sin gastar tokens).
- [x] Cada bloque del código nuevo tiene su comentario en español simple (`AGENTS.md`).

## Fuera de este paso
- `main.py` con el ejemplo corrible (paso 6).
- `tests/` y `pytest.ini` (paso 7): ahí se prueban los reintentos y el `None` con modelos falsos.
- `README.md` (paso 8).

## Commit sugerido

```bash
git add chain.py specs/spec-05.md PLAN.md
git commit -m "feat: cadena LCEL con reintentos y process_text (spec-05)"
```

Qué cambió: se completó `chain.py`. `crear_cadena()` arma `prompt | extractor`
con `.with_retry(stop_after_attempt=3)` (hasta 3 intentos) y acepta un extractor
opcional para los tests. `process_text()` es async, usa `ainvoke`, loguea éxito
o error y devuelve `None` si todo falla: el programa no se cae.

Nota: en esta versión de `langchain-core` (1.9.5), `with_retry` cambió el
parámetro `max_attempt_number` por `stop_after_attempt`.

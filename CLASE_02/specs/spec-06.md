# spec-06 · El ejemplo (`main.py`)

**Estado:** IMPLEMENTADO
<!-- PENDIENTE → APROBADO (lo cambia el profesor) → IMPLEMENTADO (lo cambia el agente) -->

**Paso del plan:** 6 · **Archivos que toca:** `main.py`

## Qué se hace
Reemplazamos todo el contenido de `main.py`: se convierte en el ejemplo corrible.
Agarra un log de error de ejemplo (el de la SPEC), lo analiza con `process_text()`
y muestra el resultado como JSON en la consola. Si el análisis devuelve `None`
(todo falló), muestra un mensaje y no se cae.

## Nombres que se usan
- `async main()` (en `main.py`): el ejemplo que se corre — analiza un log e imprime el JSON.

## Criterios de aceptación
- [x] `main.py` ya no tiene nada de la pre-entrega 1: tiene el log de ejemplo de la SPEC y una `async main()` que lo analiza con `process_text`.
- [x] El resultado se imprime como JSON con los 3 campos (`tecnologias`, `nivel_de_criticidad`, `resumen_tecnico`).
- [x] Si el análisis devuelve `None`, `main` muestra un mensaje en la consola y termina sin explotar.
- [x] La verificación del paso: `python main.py` → muestra el JSON con los 3 campos (con el `mock` del `.env`, sin gastar tokens).
- [x] Cada bloque del código nuevo tiene su comentario en español simple (`AGENTS.md`).

## Fuera de este paso
- `tests/` y `pytest.ini` (paso 7).
- `README.md` con las instrucciones (paso 8).

## Commit sugerido

```bash
git add main.py specs/spec-06.md PLAN.md
git commit -m "feat: ejemplo corrible en main.py con salida JSON (spec-06)"
```

Qué cambió: se reemplazó `main.py`. Analiza el log de error de ejemplo de la
SPEC con `process_text()`, imprime el resultado como JSON con `model_dump_json`
y, si el análisis devuelve `None`, muestra un mensaje sin explotar.

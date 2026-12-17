# spec-07 · Los tests (`tests/` y `pytest.ini`, nuevos)

**Estado:** IMPLEMENTADO
<!-- PENDIENTE → APROBADO (lo cambia el profesor) → IMPLEMENTADO (lo cambia el agente) -->

**Paso del plan:** 7 · **Archivos que toca:** `tests/__init__.py` (nuevo), `tests/test_chain.py` (nuevo), `pytest.ini` (nuevo)

## Qué se hace
Creamos la carpeta de tests con un test por cada caso de prueba de la SPEC, con
los nombres exactos de la tabla del plan. Todos usan extractores falsos que le
pasan a `crear_cadena`: cero APIs, cero tokens, cero keys. El código async se
corre con `asyncio.run` dentro de los tests, así no hace falta `pytest-asyncio`.

## Nombres que se usan
- `test_devuelve_un_analisis_valido`: caso 1 — con el modelo falso, devuelve un `AnalisisTecnico` con al menos una tecnología.
- `test_reintenta_si_el_formulario_viene_mal`: caso 2 — si falla la primera vez y sale bien la segunda, reintenta y devuelve el resultado.
- `test_si_siempre_falla_devuelve_none`: caso 3 — si siempre falla, devuelve `None` sin romper el programa.

## Criterios de aceptación
- [x] Existen `tests/__init__.py` (vacío), `tests/test_chain.py` y `pytest.ini` con `pythonpath = .`.
- [x] `tests/test_chain.py` tiene exactamente los 3 tests con los nombres de la tabla del plan (ni más ni menos).
- [x] Ningún test llama a una API real: los extractores falsos se le pasan a `crear_cadena` y no hay keys en el código.
- [x] El test 2 comprueba el reintento: su extractor falso falla la primera vez y responde bien la segunda, y el test igual recibe un `AnalisisTecnico`.
- [x] El test 3 comprueba el fallo total: su extractor falso falla siempre y `process_text` devuelve `None` sin lanzar excepción.
- [x] La verificación del paso: `python -m pytest -v` → `3 passed`.
- [x] Cada bloque del código nuevo tiene su comentario en español simple (`AGENTS.md`).

## Fuera de este paso
- `README.md` con las instrucciones (paso 8).
- Dependencias nuevas: solo lo que ya está en `requirements.txt` (pytest); nada de `pytest-asyncio`.

## Commit sugerido

```bash
git add tests/ pytest.ini specs/spec-07.md PLAN.md
git commit -m "test: 3 tests de la cadena con modelos falsos (spec-07)"
```

Qué cambió: se crearon `tests/test_chain.py` (un test por caso de prueba de la
SPEC, con extractores falsos que le pasan a `crear_cadena`), `tests/__init__.py`
vacío y `pytest.ini` con `pythonpath = .`. `python -m pytest -v` → `3 passed`
(sin APIs reales ni tokens; los reintentos agregan unas esperas de backoff).

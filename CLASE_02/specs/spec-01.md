# spec-01 · Preparar la carpeta (a partir de la pre-entrega 1)

**Estado:** IMPLEMENTADO
<!-- PENDIENTE → APROBADO (lo cambia el profesor) → IMPLEMENTADO (lo cambia el agente) -->

**Paso del plan:** 1 · **Archivos que toca:** `requirements.txt`, `.gitignore` (y se borran archivos viejos)

## Qué se hace
Limpiamos la carpeta que copiamos de la pre-entrega 1: borramos los archivos que
LangChain ya trae resueltos (los clientes escritos a mano, la fábrica y su base).
A `requirements.txt` le sumamos lo que falta (`langchain-openai` y `pytest`) y
instalamos todo. A `.gitignore` le agregamos `.pytest_cache/`. No se escribe código nuevo.

## Nombres que se usan
Ninguno: este paso no crea código, solo prepara la carpeta.
Los nombres nuevos (`AnalisisTecnico`, `prompt`, …) arrancan en el paso 2.

## Criterios de aceptación
- [x] No existen `base.py`, `cliente_openai.py`, `cliente_anthropic.py`, `cliente_mock.py` ni `fabrica.py`.
- [x] `requirements.txt` tiene `langchain-openai` y `pytest`, y `pip install -r requirements.txt` termina sin errores (`python -c "import langchain_openai, pytest"` no da `ModuleNotFoundError`).
- [x] `.gitignore` tiene la línea `.pytest_cache/`.
- [x] El `.venv` funciona en esta carpeta: como ya existe acá, se deja (no se recreó).
- [x] No se tocó `config.py`, `.env` ni `.env.example`: quedan como estaban.
- [x] La verificación del paso: `python -c "from config import settings; print(settings.llm_provider)"` → muestra `mock` (o el proveedor del `.env`).

## Fuera de este paso
- `schemas.py` con `AnalisisTecnico` (paso 2).
- `chain.py` con el prompt, el modelo y la cadena (pasos 3, 4 y 5).
- `main.py`, `tests/`, `pytest.ini` y `README.md` (pasos 6, 7 y 8).

## Commit sugerido

```bash
git add .gitignore requirements.txt specs/spec-01.md PLAN.md
git commit -m "chore: preparar la carpeta para LangChain (spec-01)"
```

Qué cambió: se borraron los archivos que LangChain reemplaza (`base.py`, los 3
`cliente_*.py` y `fabrica.py`), se sumaron `langchain-openai` y `pytest` a
`requirements.txt` y `.pytest_cache/` al `.gitignore`. Prepara el terreno para
construir el extractor con cadenas LCEL.

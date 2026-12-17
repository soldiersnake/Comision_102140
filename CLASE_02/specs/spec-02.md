# spec-02 · El formulario (`schemas.py`)

**Estado:** IMPLEMENTADO
<!-- PENDIENTE → APROBADO (lo cambia el profesor) → IMPLEMENTADO (lo cambia el agente) -->

**Paso del plan:** 2 · **Archivos que toca:** `schemas.py`

## Qué se hace
Reemplazamos todo el contenido de `schemas.py` por una sola clase Pydantic:
`AnalisisTecnico`. Es el "formulario" que el modelo tiene que completar al analizar
un texto: qué tecnologías aparecen, qué tan crítico es el tema y un resumen corto.
Pydantic valida los datos al crearlos (como Zod en JavaScript).

## Nombres que se usan
- `AnalisisTecnico` (en `schemas.py`), con estos campos:
  - `tecnologias`: lista de textos, no puede quedar vacía.
  - `nivel_de_criticidad`: solo acepta `baja`, `media` o `alta`.
  - `resumen_tecnico`: texto de una o dos oraciones.

## Criterios de aceptación
- [x] `schemas.py` define una sola clase `AnalisisTecnico` (BaseModel de Pydantic) con los 3 campos de la SPEC; ya no están `ChatMessage`, `GenerationParams` ni `ModelResponse`.
- [x] `tecnologias` no acepta una lista vacía: `AnalisisTecnico(tecnologias=[], ...)` da `ValidationError`.
- [x] `nivel_de_criticidad` solo acepta `baja`, `media` o `alta`: cualquier otro valor da `ValidationError`.
- [x] Con datos válidos se crea sin error y muestra los 3 campos: `python -c "from schemas import AnalisisTecnico; print(AnalisisTecnico(tecnologias=['Redis'], nivel_de_criticidad='alta', resumen_tecnico='Redis no responde'))"` → imprime el objeto.
- [x] La verificación del paso: `python -c "from schemas import AnalisisTecnico; AnalisisTecnico(tecnologias=['Redis'], nivel_de_criticidad='urgente', resumen_tecnico='prueba')"` → termina con `ValidationError`.
- [x] Cada bloque del código nuevo tiene su comentario en español simple (`AGENTS.md`).

## Fuera de este paso
- `chain.py` con el prompt, el modelo y la cadena (pasos 3, 4 y 5): todavía no se usa
  este formulario con LangChain.
- `main.py`, `tests/` y `README.md` (pasos 6, 7 y 8).

## Commit sugerido

```bash
git add schemas.py specs/spec-02.md PLAN.md
git commit -m "feat: formulario AnalisisTecnico con validación (spec-02)"
```

Qué cambió: se reemplazó `schemas.py` por una sola clase Pydantic `AnalisisTecnico`
(`tecnologias` sin listas vacías, criticidad limitada a `baja`/`media`/`alta`,
`resumen_tecnico`). Es el formulario que el modelo va a completar en los pasos siguientes.

# spec-08 · El README

**Estado:** IMPLEMENTADO
<!-- PENDIENTE → APROBADO (lo cambia el profesor) → IMPLEMENTADO (lo cambia el agente) -->

**Paso del plan:** 8 · **Archivos que toca:** `README.md`

## Qué se hace
Reemplazamos todo el contenido de `README.md` para que cualquiera pueda hacer
andar el proyecto desde cero: cómo crear el entorno, qué poner en el `.env`
(`LLM_PROVIDER=mock` para empezar gratis), cómo correr el ejemplo y los tests,
y un ejemplo de la salida JSON que se ve al correrlo.

## Nombres que se usan
Ninguno de la tabla: este paso no crea código, es documentación.

## Criterios de aceptación
- [x] El README ya no tiene nada de la pre-entrega 1: explica este proyecto (el extractor de información técnica).
- [x] Explica cómo instalarlo: crear el `.venv`, activarlo e instalar `requirements.txt`.
- [x] Explica cómo configurar el `.env` a partir de `.env.example` (con `LLM_PROVIDER=mock` para probar sin key y sin gasto).
- [x] Explica cómo correr el ejemplo (`python main.py`) y los tests (`python -m pytest -v`).
- [x] Tiene un ejemplo de salida JSON con los 3 campos (`tecnologias`, `nivel_de_criticidad`, `resumen_tecnico`).
- [x] La verificación del paso: seguir el README en una carpeta nueva y que funcione (instalar, configurar, correr y ver el JSON).
- [x] Las explicaciones están en español simple (`AGENTS.md`).

## Fuera de este paso
Nada más: es el último paso del plan. No se toca código ni tests.

## Commit sugerido

```bash
git add README.md specs/spec-08.md PLAN.md
git commit -m "docs: README con instalación, uso y ejemplo JSON (spec-08)"
```

Qué cambió: se reemplazó `README.md`. Explica cómo instalar (venv +
requirements.txt), cómo configurar el `.env` desde `.env.example`
(`LLM_PROVIDER=mock` para empezar sin key), cómo correr el ejemplo y los
tests, y muestra un ejemplo de salida JSON con los 3 campos. Verificado
siguiéndolo en una carpeta nueva: instalar, correr y probar funcionó.

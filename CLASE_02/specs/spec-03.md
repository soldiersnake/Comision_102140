# spec-03 · El prompt (`chain.py`, archivo nuevo)

**Estado:** IMPLEMENTADO
<!-- PENDIENTE → APROBADO (lo cambia el profesor) → IMPLEMENTADO (lo cambia el agente) -->

**Paso del plan:** 3 · **Archivos que toca:** `chain.py` (nuevo)

## Qué se hace
Creamos `chain.py` con su primer bloque: la plantilla del mensaje (`prompt`).
Es un `ChatPromptTemplate` con dos mensajes: uno *system* con las instrucciones
(qué tiene que sacar del texto) y uno *human* con el hueco `{texto}`, que se
completa con el texto a analizar (como `${texto}` en JavaScript).

## Nombres que se usan
- `prompt` (en `chain.py`): `{"texto": "..."}` → los 2 mensajes listos para el modelo.

## Criterios de aceptación
- [x] Existe `chain.py` nuevo y, por ahora, solo tiene `prompt` (un `ChatPromptTemplate`): sin modelo, sin cadena ni `process_text`.
- [x] El prompt tiene un mensaje *system* con las instrucciones (extraer tecnologías, criticidad y resumen) y un mensaje *human* con el hueco `{texto}`.
- [x] El hueco se completa al invocar: el texto que se manda en `{"texto": "..."}` queda dentro del mensaje *human*.
- [x] La verificación del paso: `python -c "from chain import prompt; print(prompt.invoke({'texto': 'Redis no responde'}).to_string())"` → muestra los 2 mensajes (el *system* y el *human* con `Redis no responde`).
- [x] Cada bloque del código nuevo tiene su comentario en español simple (`AGENTS.md`).

## Fuera de este paso
- `crear_extractor()`, `extractor_falso()`, `crear_cadena()` y `process_text()` (pasos 4 y 5).
- `main.py`, `tests/` y `README.md` (pasos 6, 7 y 8).

## Commit sugerido

```bash
git add chain.py specs/spec-03.md PLAN.md
git commit -m "feat: prompt del análisis técnico en chain.py (spec-03)"
```

Qué cambió: se creó `chain.py` con el primer bloque de la cadena, un
`ChatPromptTemplate` con mensaje *system* (instrucciones del análisis) y
mensaje *human* con el hueco `{texto}`. Es la base sobre la que se enchufa
el modelo en el paso siguiente.

"""Los tests de la cadena (con modelos falsos: cero APIs, cero tokens, cero keys).

Cada test corresponde a un caso de prueba de SPEC.md. Para no llamar a ninguna
API, le pasamos extractores falsos a `crear_cadena()`.
"""

import asyncio  # corre el código async dentro de los tests

from langchain_core.runnables import RunnableLambda  # envuelve las funciones falsas y las usa como modelos

from chain import crear_cadena, extractor_falso, process_text
from schemas import AnalisisTecnico


# CASO 1: con el modelo falso, el análisis sale bien y trae tecnologías.
def test_devuelve_un_analisis_valido():
    """El modelo falso responde bien: process_text devuelve un AnalisisTecnico con al menos una tecnología."""
    cadena = crear_cadena(RunnableLambda(extractor_falso))
    resultado = asyncio.run(process_text("Redis no responde", cadena))

    assert isinstance(resultado, AnalisisTecnico)  # vino el formulario completo
    assert len(resultado.tecnologias) >= 1  # con al menos una tecnología


# CASO 2: el modelo responde mal la primera vez y bien la segunda: el reintento salva la respuesta.
def test_reintenta_si_el_formulario_viene_mal():
    """Si la primera respuesta falla y la segunda sale bien, el reintento devuelve el resultado."""
    intentos = []  # anota cuántas veces se llamó al extractor falso

    # EXTRACTOR TRAMPOSO: la primera llamada explota; la segunda devuelve un análisis válido.
    def falla_una_vez(mensajes):
        intentos.append(1)
        if len(intentos) == 1:
            raise ValueError("formulario mal")
        return AnalisisTecnico(
            tecnologias=["Redis"],
            nivel_de_criticidad="media",
            resumen_tecnico="Salió en el segundo intento.",
        )

    cadena = crear_cadena(RunnableLambda(falla_una_vez))
    resultado = asyncio.run(process_text("prueba de reintento", cadena))

    assert isinstance(resultado, AnalisisTecnico)  # el reintento trajo el resultado
    assert len(intentos) == 2  # se llamó 2 veces: la primera (mala) y el reintento (bueno)


# CASO 3: el modelo responde siempre mal: process_text devuelve None sin romperse.
def test_si_siempre_falla_devuelve_none():
    """Si el extractor falla todos los intentos, process_text devuelve None y no lanza excepción."""

    # EXTRACTOR ROTO: falla siempre (simula formulario mal, sin red o key inválida).
    def falla_siempre(mensajes):
        raise ValueError("formulario mal")

    cadena = crear_cadena(RunnableLambda(falla_siempre))
    resultado = asyncio.run(process_text("prueba de fallo", cadena))

    assert resultado is None  # no explotó: avisó en el log y devolvió None

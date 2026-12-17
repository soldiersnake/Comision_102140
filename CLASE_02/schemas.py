"""El formulario que completa el modelo (último eslabón del flujo: texto → prompt → modelo → AnalisisTecnico).

Pydantic revisa los datos al crearlos: si algo no cumple, lanza un ValidationError
(es como Zod en JavaScript: el schema valida y corta si viene mal).
"""

from typing import Literal  # Literal: limita el valor a una lista de opciones fijas

from pydantic import BaseModel, Field


# EL FORMULARIO: lo que tiene que devolver el análisis de un texto técnico.
class AnalisisTecnico(BaseModel):
    """El análisis ordenado de un texto: recibe los 3 campos y los valida al crearlos."""

    # La lista no puede quedar vacía: del texto siempre se saca al menos una tecnología.
    tecnologias: list[str] = Field(min_length=1)

    # Solo acepta estos 3 valores (como un select con opciones fijas).
    nivel_de_criticidad: Literal["baja", "media", "alta"]

    # El resumen corto del texto (una o dos oraciones).
    resumen_tecnico: str

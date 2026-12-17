"""La cadena que analiza un texto técnico (flujo: texto → prompt → modelo → AnalisisTecnico).

Este archivo ya está completo: el prompt (paso 3), el modelo (paso 4), la cadena
con reintentos y `process_text()` (paso 5).
"""

import logging  # escribe los logs de éxito y de error en la consola

from langchain_anthropic import ChatAnthropic  # cliente de Anthropic (Claude)
from langchain_core.prompts import ChatPromptTemplate  # arma los mensajes del prompt
from langchain_core.runnables import RunnableLambda  # envuelve una función común y la usa como si fuera un modelo
from langchain_openai import ChatOpenAI  # cliente de OpenAI (GPT)

from config import settings  # lee el .env: proveedor, keys y nombres de modelo
from schemas import AnalisisTecnico  # el formulario que tiene que completar el modelo

# LOGGER: el que escribe los mensajes de éxito y de error.
# basicConfig hace que los mensajes INFO se vean al correr el programa.
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


# 1) PROMPT: la plantilla del mensaje que le mandamos al modelo.
#    El mensaje "system" son las instrucciones fijas; el "human" trae el texto a analizar.
#    {texto} es un hueco que se completa al invocar la plantilla (como ${texto} en JS).
prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "Sos un analista técnico. Leé el texto y devolvé: las tecnologías que "
            "aparecen, el nivel de criticidad del problema (baja, media o alta) y "
            "un resumen técnico de una o dos oraciones.",
        ),
        ("human", "{texto}"),
    ]
)


# 2) MODELO FALSO: no llama a ninguna API (sin key, sin gasto de tokens).
#    Se usa con LLM_PROVIDER=mock y en los tests.
def extractor_falso(mensajes):
    """El modelo falso: recibe lo que le llegue (mensajes) y devuelve siempre el mismo AnalisisTecnico."""
    return AnalisisTecnico(
        tecnologias=["FastAPI", "Redis", "PostgreSQL"],
        nivel_de_criticidad="alta",
        resumen_tecnico="API con caché en Redis y base PostgreSQL; se cae con muchas conexiones.",
    )


# 3) FÁBRICA DEL EXTRACTOR: elige el modelo según LLM_PROVIDER del .env
#    y lo deja para que responda un AnalisisTecnico (el formulario del paso 2).
def crear_extractor():
    """Según el proveedor del .env, devuelve un modelo que responde un AnalisisTecnico."""
    if settings.llm_provider == "openai":
        modelo = ChatOpenAI(model=settings.openai_model, api_key=settings.openai_api_key)
        return modelo.with_structured_output(AnalisisTecnico)

    if settings.llm_provider == "anthropic":
        modelo = ChatAnthropic(model=settings.anthropic_model, api_key=settings.anthropic_api_key)
        return modelo.with_structured_output(AnalisisTecnico)

    # mock (o cualquier otro valor): el modelo falso, gratis.
    return RunnableLambda(extractor_falso)


# 4) CADENA: conecta el prompt con el extractor y le agrega reintentos.
def crear_cadena(extractor=None):
    """Arma la cadena prompt | extractor con reintentos; recibe un extractor opcional y devuelve la cadena."""
    if extractor is None:  # si no me pasan un extractor (los tests pasan uno falso), creo el del .env
        extractor = crear_extractor()

    # with_retry: si el formulario sale mal, se vuelve a intentar hasta 3 veces en total.
    return prompt | extractor.with_retry(stop_after_attempt=3)


# 5) FUNCIÓN PRINCIPAL: corre la cadena completa y nunca rompe el programa.
async def process_text(texto, cadena=None):
    """Analiza un texto: recibe el texto (y una cadena opcional) y devuelve un AnalisisTecnico, o None si todo falla."""
    if cadena is None:  # si no me pasan una cadena (los tests pasan una falsa), armo la de verdad
        cadena = crear_cadena()

    # try/except: cualquier error (formulario mal tras 3 intentos, sin red, key inválida)
    # termina en el log y en un None; el programa sigue vivo.
    try:
        resultado = await cadena.ainvoke({"texto": texto})
        logger.info("Análisis exitoso del texto: %s...", texto[:50])
        return resultado
    except Exception as error:  # si algo falla, no explota: avisa y devuelve None
        logger.error("No se pudo analizar el texto: %s", error)
        return None

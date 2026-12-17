"""El ejemplo que se puede correr (último eslabón del flujo: texto → prompt → modelo → AnalisisTecnico).

Toma un log de error de ejemplo, lo analiza con `process_text()` y muestra el
resultado como JSON en la consola.
"""

import asyncio  # corre funciones async desde un archivo normal

from chain import process_text  # la función principal de la cadena (paso 5)


# EL LOG DE EJEMPLO: el texto técnico que vamos a analizar (el de la SPEC).
LOG_DE_EJEMPLO = (
    "ERROR 503 en /api/pedidos: la API en FastAPI no responde en horario pico. "
    "Redis devuelve timeouts y PostgreSQL llegó al máximo de conexiones."
)


# FUNCIÓN PRINCIPAL DEL EJEMPLO: analiza el log y muestra el JSON.
async def main():
    """Corre el ejemplo: analiza el log de ejemplo y muestra el resultado como JSON."""
    resultado = await process_text(LOG_DE_EJEMPLO)

    if resultado is None:  # si todo falló, avisamos y terminamos sin explotar
        print("No se pudo analizar el texto.")
        return

    # model_dump_json: pasa el objeto Pydantic a texto JSON (como JSON.stringify en JS)
    print(resultado.model_dump_json(indent=2))


# Solo corre si ejecutás el archivo directamente: python main.py
if __name__ == "__main__":
    asyncio.run(main())

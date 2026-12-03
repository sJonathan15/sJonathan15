"""Genera las piezas animadas del perfil (versión clara y `-oscuro`) en la carpeta de salida.

  python3 generador/generar.py [salida]           datos frescos de la API
  python3 generador/generar.py [salida] --cache    reusa generador/.cache.json (pruebas en local)

La Action del repo lo corre cada día y publica la salida en la rama `output` (como la serpiente).
"""
import json
import os
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))

import datos  # noqa: E402
import estilo  # noqa: E402

PIEZAS = ["tarjeta", "radar", "mascota", "ciudad", "acuario"]


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    salida = Path(args[0] if args else "dist")
    cache = AQUI / ".cache.json"
    login = os.environ.get("PERFIL_LOGIN", "sJonathan15")
    if "--cache" in sys.argv and cache.exists():
        d = json.loads(cache.read_text())
    else:
        d = datos.cargar(login)
        if "--cache" in sys.argv:
            cache.write_text(json.dumps(d))
    salida.mkdir(parents=True, exist_ok=True)
    for tema, sufijo in (("claro", ""), ("oscuro", "-oscuro")):
        estilo.usar(tema)
        for nombre in PIEZAS:
            archivo = salida / f"{nombre}{sufijo}.svg"
            archivo.write_text(__import__(nombre).generar(d))
            print("ok", archivo)


if __name__ == "__main__":
    main()

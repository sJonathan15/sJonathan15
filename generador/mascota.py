"""Mascota pixel-art que evoluciona con las contribuciones del año (personaje original de MIRAI)."""
from estilo import AZUL, CIAN, CIELO, TURQUESA, T, abrir, cerrar, encabezado, txt

ANCHO, ALTO = 410, 300
# (contribuciones del año para llegar, nombre, qué gana)
ETAPAS = [(0, "Huevo", "todavía no nace"), (25, "Chispa", "abre los ojos"), (100, "Bit", "ya camina"),
          (300, "Byte", "le salen brazos"), (700, "Mega", "estrena propulsores"), (1500, "Giga", "anillo orbital")]

COLORES = {"o": "#0B2540", "w": "#F8FCFF", "b": CIELO, "B": AZUL, "c": "#0E3A5C", "e": CIAN,
           "a": "#5B7590", "l": TURQUESA, "g": "#E6F3FF", "k": "#9CC9EE"}

ROBOT = [
    "................",
    ".......ll.......",
    ".......aa.......",
    "....oooooooo....",
    "...owwwwwwwwo...",
    "...owccccccwo...",
    "...owceccecwo...",
    "...owccccccwo...",
    "...owwwwwwwwo...",
    "....oooooooo....",
    ".....obBBbo.....",
    ".....obBBbo.....",
    ".....obbbbo.....",
    ".....oo..oo.....",
    "................",
    "................",
]
BRAZOS = {(10, 3): "o", (10, 4): "b", (11, 3): "o", (10, 11): "b", (10, 12): "o", (9, 12): "o"}
HUEVO = [
    "................",
    "................",
    "......oooo......",
    ".....owwwwo.....",
    "....owwgwwwo....",
    "....owwwwgwo....",
    "...owwgwwwwwo...",
    "...owwwwwkwwo...",
    "...owkwwwwwwo...",
    "...owwwwgwwwo...",
    "....owwwwwwo....",
    ".....oooooo.....",
    "................",
    "................",
    "................",
    "................",
]


def _etapa(total):
    i = max(k for k, (desde, _, _) in enumerate(ETAPAS) if total >= desde)
    return i


def _pixeles(mapa, px, x0, y0, clase_ojos=True):
    s = []
    for f, fila in enumerate(mapa):
        for c, ch in enumerate(fila):
            if ch == ".":
                continue
            cls = ' class="ojo"' if (ch == "e" and clase_ojos) else ""
            s.append(f'<rect{cls} x="{x0 + c * px}" y="{y0 + f * px}" width="{px}" height="{px}" fill="{T['contorno'] if ch == 'o' else COLORES[ch]}"/>')
    return "".join(s)


def generar(d):
    total = d["total"]
    i = _etapa(total)
    desde, nombre, gana = ETAPAS[i]
    sig = ETAPAS[i + 1] if i + 1 < len(ETAPAS) else None
    progreso = 1.0 if not sig else (total - desde) / (sig[0] - desde)
    dormido = d["dias_sin_actividad"] > 3
    css = """
  .flota { animation: flotar 3.2s ease-in-out infinite; }
  @keyframes flotar { 0%,100% { transform: translateY(0); } 50% { transform: translateY(-7px); } }
  .ojo { transform-box: fill-box; transform-origin: center; animation: parpadear 4.6s infinite; }
  @keyframes parpadear { 0%,92%,100% { transform: scaleY(1); } 95% { transform: scaleY(.1); } }
  .antena { animation: pulso 1.6s ease-in-out infinite; }
  @keyframes pulso { 0%,100% { opacity: 1; } 50% { opacity: .35; } }
  .sombra { transform-box: fill-box; transform-origin: center; animation: sombra 3.2s ease-in-out infinite; }
  @keyframes sombra { 0%,100% { transform: scaleX(1); opacity: .35; } 50% { transform: scaleX(.82); opacity: .2; } }
  .fuego { transform-box: fill-box; transform-origin: top; animation: fuego .25s steps(2) infinite; }
  @keyframes fuego { 50% { transform: scaleY(.6); } }
  .z { animation: zz 3s ease-in infinite; opacity: 0; }
  @keyframes zz { 0% { opacity: 0; transform: translate(0,0); } 30% { opacity: 1; } 100% { opacity: 0; transform: translate(14px,-26px); } }
  .chispa { animation: chispa 2.4s ease-in-out infinite; opacity: 0; }
  @keyframes chispa { 0%,100% { opacity: 0; } 50% { opacity: 1; } }
  .barra { transform-box: fill-box; transform-origin: left; animation: llenar 1.4s .3s cubic-bezier(.2,.9,.25,1) both; }
  @keyframes llenar { from { transform: scaleX(0); } }
"""
    s = [abrir(ANCHO, ALTO, f"Mascota de {d['login']}: {nombre}", css)]
    s.append(encabezado(24, 34, "MASCOTA · CRECE CON CADA COMMIT", f"{nombre} · etapa {i + 1} de {len(ETAPAS)}"))
    # plataforma holográfica
    cx, cy = 104, 236
    s.append(f'<ellipse cx="{cx}" cy="{cy}" rx="70" ry="14" fill="none" stroke="{CIAN}" stroke-opacity=".5"/>'
             f'<ellipse cx="{cx}" cy="{cy}" rx="48" ry="9" fill="none" stroke="{CIELO}" stroke-opacity=".7"/>'
             f'<ellipse class="sombra" cx="{cx}" cy="{cy}" rx="34" ry="6" fill="{AZUL}"/>')
    px = 9
    x0, y0 = cx - 8 * px, cy - 15 * px
    if i == 0:
        cuerpo = _pixeles(HUEVO, px, x0, y0, False)
    else:
        mapa = [list(f) for f in ROBOT]
        if i == 1:                                  # Chispa: solo la cabeza flotando
            mapa = [list(f) if k <= 9 else list("." * 16) for k, f in enumerate(ROBOT)]
        if i >= 3:
            for (f, c), ch in BRAZOS.items():
                mapa[f][c] = ch
        cuerpo = _pixeles(["".join(f) for f in mapa], px, x0, y0)
        cuerpo = cuerpo.replace(f'fill="{COLORES["l"]}"', f'class="antena" fill="{COLORES["l"]}"')
        if i >= 4:                                  # propulsores
            for c in (5, 9):
                cuerpo += (f'<rect class="fuego" x="{x0 + c * px}" y="{y0 + 14 * px}" width="{2 * px}" height="{2 * px}" '
                           f'fill="#F59E0B"/><rect class="fuego" x="{x0 + c * px + 3}" y="{y0 + 14 * px}" '
                           f'width="{2 * px - 6}" height="{px}" fill="#FDE68A"/>')
        if i >= 5:                                  # anillo orbital
            cuerpo += (f'<ellipse cx="{cx}" cy="{y0 + 6 * px}" rx="92" ry="20" fill="none" stroke="url(#acento)" '
                       f'stroke-width="3" opacity=".8"/>')
    s.append(f'<g class="flota">{cuerpo}</g>')
    if dormido:
        for k, (dx, tam) in enumerate([(0, 14), (12, 11), (22, 9)]):
            s.append(f'<text class="t z" style="animation-delay:{k}s" x="{cx + 52 + dx}" y="{y0 + 30 - k * 8}" '
                     f'font-size="{tam}" font-weight="700" fill="{T['tenue']}">z</text>')
    else:
        for k, (dx, dy) in enumerate([(-70, 40), (66, 22), (58, 110), (-62, 120)]):
            s.append(f'<path class="chispa" style="animation-delay:{k * .6:.1f}s" transform="translate({cx + dx},{y0 + dy})" '
                     f'd="M0-6 L1.5-1.5 6 0 1.5 1.5 0 6-1.5 1.5-6 0-1.5-1.5Z" fill="{CIAN}"/>')
    # panel derecho
    x = 206
    estado = (f"Durmiendo · {d['dias_sin_actividad']} días sin commits" if dormido
              else "Activo · programó hace poco")
    s.append(f'<text class="m" x="{x}" y="86" font-size="10">ESTADO</text>'
             f'<text class="t" x="{x}" y="104" font-size="12.5">{txt(estado)}</text>')
    s.append(f'<text class="m" x="{x}" y="138" font-size="10">'
             f'{"SIGUIENTE: " + sig[1].upper() if sig else "ETAPA MÁXIMA"}</text>')
    s.append(f'<rect x="{x}" y="146" width="178" height="10" rx="5" fill="{T['vacio']}"/>'
             f'<rect class="barra" x="{x}" y="146" width="{max(10, 178 * progreso):.0f}" height="10" rx="5" fill="url(#acento)"/>')
    falta = f"{total} / {sig[0]} · {txt(sig[2])}" if sig else f"{total} contribuciones"
    s.append(f'<text class="m" x="{x}" y="172" font-size="9.5">{falta}</text>')
    stats = [("RACHA", f"{d['racha']} d"), ("MEJOR", f"{d['mejor_racha']} d"), ("30 DÍAS", str(d["ultimos_30"]))]
    for k, (et, val) in enumerate(stats):
        bx = x + k * 62
        s.append(f'<rect x="{bx}" y="196" width="54" height="52" rx="10" fill="{T['superficie']}" stroke="{T['borde']}"/>'
                 f'<text class="t" x="{bx + 27}" y="222" font-size="17" font-weight="700" text-anchor="middle" '
                 f'fill="{T['tinta']}">{txt(val)}</text>'
                 f'<text class="m" x="{bx + 27}" y="239" font-size="8.5" text-anchor="middle">{et}</text>')
    s.append(f'<text class="m" x="{ANCHO - 20}" y="{ALTO - 16}" font-size="9" text-anchor="end">'
             f'{len(ETAPAS) - 1 - i} EVOLUCIONES POR DESCUBRIR</text>')
    s.append(cerrar())
    return "".join(s)

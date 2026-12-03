"""Tarjeta holográfica: tu foto proyectada como holograma + datos del perfil como carta coleccionable."""
import base64
from pathlib import Path

from mascota import ETAPAS, _etapa
from estilo import AZUL, CIAN, CIELO, MONO, TURQUESA, VIOLETA, T, abrir, cerrar, txt

ANCHO, ALTO = 840, 320
FOTO = Path(__file__).resolve().parent / "recursos" / "holograma.webp"
BIO = "Construyo agentes de IA y apps web completas, del modelo a producción."


def _foto():
    return "data:image/webp;base64," + base64.b64encode(FOTO.read_bytes()).decode()


def _holograma(x, y, ancho, alto):
    """Cámara de proyección con la foto en cian, escaneo, interferencia y haz del proyector."""
    img = _foto()
    cx = x + ancho / 2
    fx, fy, fw, fh = x + 18, y + 16, ancho - 36, alto - 64
    base_y = y + alto - 30
    return f"""
<defs>
  <linearGradient id="camara" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#071426"/><stop offset="1" stop-color="#0B2540"/></linearGradient>
  <linearGradient id="haz" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="{CIAN}" stop-opacity=".55"/><stop offset="1" stop-color="{CIAN}" stop-opacity="0"/></linearGradient>
  <linearGradient id="desvanecer" x1="0" y1="0" x2="0" y2="1"><stop offset=".72" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <pattern id="lineas" width="4" height="3" patternUnits="userSpaceOnUse"><rect width="4" height="1.2" fill="#03101F" opacity=".55"/></pattern>
  <linearGradient id="banda" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#E0FFFF" stop-opacity=".9"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <mask id="figura"><image href="{img}" x="{fx}" y="{fy}" width="{fw}" height="{fh}" preserveAspectRatio="xMidYMax meet"/></mask>
  <mask id="caida"><rect x="{x}" y="{y}" width="{ancho}" height="{alto - 30}" fill="url(#desvanecer)"/></mask>
  <filter id="resplandor" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="6"/></filter>
  <clipPath id="recorte"><rect x="{x}" y="{y}" width="{ancho}" height="{alto}" rx="14"/></clipPath>
</defs>
<rect x="{x}" y="{y}" width="{ancho}" height="{alto}" rx="14" fill="url(#camara)" stroke="{CIELO}" stroke-opacity=".35"/>
<g clip-path="url(#recorte)">
  <path d="M{cx - 34},{base_y} L{cx + 34},{base_y} L{cx + 104},{y + 10} L{cx - 104},{y + 10}Z" fill="url(#haz)" opacity=".35" class="haz"/>
  <g class="flota"><g class="glitch" mask="url(#caida)">
    <image href="{img}" x="{fx}" y="{fy}" width="{fw}" height="{fh}" preserveAspectRatio="xMidYMax meet" filter="url(#resplandor)" opacity=".55"/>
    <image class="parpadeo" href="{img}" x="{fx}" y="{fy}" width="{fw}" height="{fh}" preserveAspectRatio="xMidYMax meet"/>
    <rect x="{fx}" y="{fy}" width="{fw}" height="{fh}" fill="url(#lineas)" mask="url(#figura)"/>
    <g mask="url(#figura)"><rect class="escaneo" x="{fx}" y="{fy - 40}" width="{fw}" height="40" fill="url(#banda)"/></g>
  </g></g>
  <ellipse cx="{cx}" cy="{base_y}" rx="62" ry="11" fill="none" stroke="{CIAN}" stroke-opacity=".8" stroke-width="1.5"/>
  <ellipse class="aro" cx="{cx}" cy="{base_y}" rx="44" ry="7" fill="none" stroke="{CIAN}" stroke-width="2" stroke-dasharray="10 6"/>
  <ellipse cx="{cx}" cy="{base_y}" rx="26" ry="4" fill="{CIAN}" opacity=".8" filter="url(#resplandor)"/>
  <text x="{x + 14}" y="{y + 22}" font-family="{MONO}" font-size="8.5" fill="{CIAN}" letter-spacing=".16em" opacity=".85">HOLO · EN VIVO</text>
  <circle class="punto" cx="{x + ancho - 18}" cy="{y + 19}" r="3.5" fill="{CIAN}"/>
</g>"""


def generar(d):
    nivel = _etapa(d["total"])
    css = """
  .brillo { animation: brillo 6s ease-in-out infinite; }
  @keyframes brillo { 0% { transform: translateX(-200px) skewX(-18deg); } 60%,100% { transform: translateX(1000px) skewX(-18deg); } }
  .marco { animation: girar 8s linear infinite; }
  @keyframes girar { to { stroke-dashoffset: -900; } }
  .barra { transform-box: fill-box; transform-origin: left; animation: llenar 1.2s cubic-bezier(.2,.9,.25,1) both; }
  @keyframes llenar { from { transform: scaleX(0); } }
  .flota { animation: flotar 4s ease-in-out infinite; }
  @keyframes flotar { 0%,100% { transform: translateY(0); } 50% { transform: translateY(-4px); } }
  .parpadeo { animation: parpadeo 5s steps(1) infinite; }
  @keyframes parpadeo { 0%,100% { opacity: 1; } 47% { opacity: .65; } 48% { opacity: 1; } 83% { opacity: .8; } 84% { opacity: 1; } }
  .glitch { animation: glitch 7s steps(1) infinite; }
  @keyframes glitch { 0%,100% { transform: translateX(0); } 61% { transform: translateX(4px); } 62% { transform: translateX(-3px); } 63% { transform: translateX(0); } }
  .escaneo { animation: escaneo 3.6s linear infinite; }
  @keyframes escaneo { from { transform: translateY(0); } to { transform: translateY(290px); } }
  .aro { transform-box: fill-box; transform-origin: center; animation: aro 6s linear infinite; }
  @keyframes aro { to { stroke-dashoffset: -96; } }
  .haz { animation: haz 3s ease-in-out infinite; }
  @keyframes haz { 0%,100% { opacity: .3; } 50% { opacity: .45; } }
  .punto { animation: punto 1.6s ease-in-out infinite; }
  @keyframes punto { 0%,100% { opacity: 1; } 50% { opacity: .2; } }
"""
    s = [abrir(ANCHO, ALTO, f"Tarjeta holográfica de {d['nombre']}", css)]
    s.append(f"""<defs>
  <linearGradient id="holo" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{CIAN}" stop-opacity=".16"/><stop offset=".35" stop-color="{VIOLETA}" stop-opacity=".09"/>
    <stop offset=".65" stop-color="#F472B6" stop-opacity=".09"/><stop offset="1" stop-color="{TURQUESA}" stop-opacity=".16"/>
  </linearGradient>
  <linearGradient id="sheen" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/>
    <stop offset=".5" stop-color="#fff" stop-opacity="{T['brillo']}"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <linearGradient id="borde" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="{AZUL}"/><stop offset=".33" stop-color="{CIAN}"/>
    <stop offset=".66" stop-color="{VIOLETA}"/><stop offset="1" stop-color="{TURQUESA}"/></linearGradient>
  <clipPath id="carta"><rect x="12" y="12" width="{ANCHO - 24}" height="{ALTO - 24}" rx="14"/></clipPath>
</defs>""")
    s.append(f'<rect x="12" y="12" width="{ANCHO - 24}" height="{ALTO - 24}" rx="14" fill="{T["superficie"]}"/>'
             f'<rect x="12" y="12" width="{ANCHO - 24}" height="{ALTO - 24}" rx="14" fill="url(#holo)"/>')
    s.append(f'<g clip-path="url(#carta)" opacity="{T["rayas"]}">' + "".join(
        f'<path d="M{-80 + k * 30},{ALTO} L{60 + k * 30},12" stroke="#FFFFFF" stroke-width="8"/>' for k in range(34)) + "</g>")
    s.append(f'<rect class="marco" x="12" y="12" width="{ANCHO - 24}" height="{ALTO - 24}" rx="14" fill="none" '
             f'stroke="url(#borde)" stroke-width="2.2" stroke-dasharray="700 200"/>')
    s.append(_holograma(28, 28, 248, ALTO - 56))
    x = 304
    s.append(f'<text class="m" x="{x}" y="58" font-size="10">DESARROLLADOR · IA &amp; WEB · QUITO, ECUADOR</text>'
             f'<text class="t" x="{x}" y="92" font-size="31" font-weight="700">{txt(d["nombre"])}</text>'
             f'<text class="m" x="{x}" y="114" font-size="11" fill="{CIELO}">@{txt(d["login"])} · en GitHub desde {d["desde"]}</text>')
    etiqueta = f"NIVEL {nivel + 1} · {ETAPAS[nivel][1].upper()}"
    s.append(f'<rect x="{x}" y="126" width="{len(etiqueta) * 6.6 + 22:.0f}" height="22" rx="11" fill="{T["pildora"]}"/>'
             f'<text x="{x + 11}" y="141" font-family="{MONO}" font-size="10.5" fill="{T["pildora_txt"]}" '
             f'letter-spacing=".06em">{etiqueta}</text>')
    s.append(f'<text class="t" x="{x}" y="176" font-size="13" fill="{T["tenue"]}">{txt(BIO)}</text>')
    stats = [("CONTRIBUCIONES", d["total"]), ("REPOS PÚBLICOS", len(d["repos"])), ("ESTRELLAS", d["estrellas"]),
             ("MEJOR RACHA", f'{d["mejor_racha"]} d')]
    for k, (et, val) in enumerate(stats):
        sx = x + k * 126
        s.append(f'<text class="t" x="{sx}" y="214" font-size="24" font-weight="700">{val}</text>'
                 f'<text class="m" x="{sx}" y="230" font-size="8.5">{et}</text>')
    total = sum(l["bytes"] for l in d["lenguajes"]) or 1
    lx, ancho = x, ANCHO - 30 - x
    for k, l in enumerate(d["lenguajes"][:7]):
        w = ancho * l["bytes"] / total
        s.append(f'<rect class="barra" style="animation-delay:{k * .1:.1f}s" x="{lx:.1f}" y="250" width="{max(w - 1.5, 1):.1f}" '
                 f'height="7" rx="2" fill="{l["color"]}"/>')
        lx += w
    for k, l in enumerate(d["lenguajes"][:4]):
        px = x + k * 126
        s.append(f'<circle cx="{px + 4}" cy="273" r="4" fill="{l["color"]}"/>'
                 f'<text class="m" x="{px + 12}" y="276" font-size="9">{txt(l["nombre"][:11])} · {100 * l["bytes"] / total:.0f}%</text>')
    s.append(f'<text x="{ANCHO - 30}" y="58" font-family="{MONO}" font-size="8.5" fill="{T["tenue"]}" text-anchor="end" '
             f'letter-spacing=".18em">MIRAI · Nº {d["login"].upper()}-{d["desde"]}</text>')
    s.append(f'<g clip-path="url(#carta)"><rect class="brillo" x="0" y="0" width="120" height="{ALTO}" fill="url(#sheen)"/></g>')
    s.append(cerrar())
    return "".join(s)

"""Acuario de repositorios: cada repo público es un pez; más estrellas y más código, pez más grande."""
import math

from estilo import CIAN, TURQUESA, T, abrir, cerrar, encabezado, mezclar, oscurecer, txt

ANCHO, ALTO = 840, 280
AGUA_Y = 66          # superficie
FONDO_Y = 238        # arena


def _pez(color, tam):
    """Pez mirando a la derecha, centrado en (0,0)."""
    t = tam
    oscuro = oscurecer(color, .25)
    return (f'<path d="M{-t * .55:.1f},0 L{-t * 1.05:.1f},{-t * .42:.1f} L{-t * .92:.1f},0 L{-t * 1.05:.1f},{t * .42:.1f}Z" fill="{oscuro}"/>'
            f'<ellipse cx="0" cy="0" rx="{t * .7:.1f}" ry="{t * .42:.1f}" fill="{color}"/>'
            f'<path d="M{-t * .1:.1f},{-t * .4:.1f} Q{t * .15:.1f},{-t * .75:.1f} {t * .35:.1f},{-t * .3:.1f}Z" fill="{oscuro}"/>'
            f'<ellipse cx="{t * .05:.1f}" cy="{-t * .12:.1f}" rx="{t * .42:.1f}" ry="{t * .12:.1f}" fill="#FFFFFF" opacity=".35"/>'
            f'<circle cx="{t * .38:.1f}" cy="{-t * .08:.1f}" r="{max(1.8, t * .09):.1f}" fill="#0B2540"/>'
            f'<circle cx="{t * .4:.1f}" cy="{-t * .11:.1f}" r="{max(.7, t * .03):.1f}" fill="#FFFFFF"/>')


def generar(d):
    repos = d["repos"][:8]
    css = """
  .nadar { animation-name: nadar; animation-timing-function: ease-in-out; animation-iteration-count: infinite; }
  @keyframes nadar { 0%,100% { transform: translateX(0); } 50% { transform: translateX(var(--dx)); } }
  .girar { transform-box: fill-box; transform-origin: center; animation-name: girar; animation-iteration-count: infinite; animation-timing-function: steps(1); }
  @keyframes girar { 0% { transform: scaleX(1); } 50% { transform: scaleX(-1); } }
  .ola { animation: ola 3s ease-in-out infinite; }
  @keyframes ola { 0%,100% { transform: translateY(0); } 50% { transform: translateY(-6px); } }
  .burbuja { animation: subir linear infinite; opacity: 0; }
  @keyframes subir { 0% { transform: translateY(0); opacity: 0; } 10% { opacity: .9; } 100% { transform: translateY(-160px); opacity: 0; } }
  .alga { transform-box: fill-box; transform-origin: 50% 100%; animation: alga 4s ease-in-out infinite; }
  @keyframes alga { 0%,100% { transform: rotate(-6deg); } 50% { transform: rotate(6deg); } }
  .rayo { animation: rayo 6s ease-in-out infinite; }
  @keyframes rayo { 0%,100% { opacity: .12; } 50% { opacity: .4; } }
  .plancton { animation: deriva 9s ease-in-out infinite; }
  @keyframes deriva { 0%,100% { transform: translate(0,0); } 50% { transform: translate(10px,-6px); } }
"""
    s = [abrir(ANCHO, ALTO, f"Acuario de repositorios de {d['login']}", css)]
    s.append(f"""<defs>
  <linearGradient id="agua" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{T['agua_a']}"/><stop offset="1" stop-color="{T['agua_b']}"/></linearGradient>
  <linearGradient id="luz" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="{T['brillo'] + .2:.2f}"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <clipPath id="pecera"><rect x="14" y="{AGUA_Y - 8}" width="{ANCHO - 28}" height="{ALTO - AGUA_Y - 6}" rx="12"/></clipPath>
</defs>""")
    s.append(encabezado(24, 34, "ACUARIO DE REPOSITORIOS", f"{len(repos)} repos nadando"))
    s.append(f'<g clip-path="url(#pecera)"><rect x="0" y="{AGUA_Y - 12}" width="{ANCHO}" height="{ALTO}" fill="url(#agua)"/>')
    for k, x in enumerate(range(80, ANCHO, 150)):
        s.append(f'<path class="rayo" style="animation-delay:{k * 1.3:.1f}s" d="M{x},{AGUA_Y} l44,0 l34,180 l-78,0Z" fill="url(#luz)"/>')
    olas = " ".join("t50,0" for _ in range(ANCHO // 50))
    s.append(f'<path class="ola" d="M0,{AGUA_Y} q25,-7 50,0 {olas}" fill="none" stroke="{T["ola"]}" stroke-width="2.5" opacity=".85"/>')
    # plancton: una partícula por contribución de los últimos 30 días (máx. 60)
    for k in range(min(d["ultimos_30"], 60)):
        x = 30 + (k * 137) % (ANCHO - 60)
        y = AGUA_Y + 18 + (k * 41) % 140
        s.append(f'<circle class="plancton" style="animation-delay:{k % 9}s" cx="{x}" cy="{y}" r="1.4" fill="{T["ola"]}" opacity=".8"/>')
    for k, (x, h) in enumerate([(44, 58), (62, 40), (300, 34), (520, 46), (538, 30), (742, 66), (762, 44), (784, 32)]):
        s.append(f'<path class="alga" style="animation-delay:{k * .5:.1f}s" d="M{x},{FONDO_Y + 6} q-10,{-h / 2} 0,{-h} '
                 f'q8,{h / 2} 4,{h}Z" fill="{mezclar(TURQUESA, T["tinte"], .18 * (k % 3))}"/>')
    arena = " ".join("t120,0" for _ in range(ANCHO // 120 + 1))
    s.append(f'<path d="M0,{FONDO_Y} q60,-10 120,0 {arena} V{ALTO} H0Z" fill="{T["arena_a"]}"/>'
             f'<path d="M0,{FONDO_Y + 9} q60,-8 120,0 {arena} V{ALTO} H0Z" fill="{T["arena_b"]}"/>')
    for k, (x, r) in enumerate([(52, 3), (60, 2), (306, 2.5), (526, 3.5), (534, 2), (750, 3), (760, 2)]):
        s.append(f'<circle class="burbuja" style="animation-duration:{4 + k % 3}s;animation-delay:{k * .8:.1f}s" '
                 f'cx="{x}" cy="{FONDO_Y - 4}" r="{r}" fill="none" stroke="{T["ola"]}" stroke-width="1.2"/>')
    carriles = max(len(repos), 1)
    for k, r in enumerate(repos):
        tam = min(16 + 7 * math.log2(1 + r["estrellas"]) + 2.2 * math.log10(1 + r["bytes"]), 46)
        y = AGUA_Y + 36 + k * (FONDO_Y - AGUA_Y - 70) / max(carriles - 1, 1)
        x = 70 + tam + (k * 131) % 200
        dx = ANCHO - 2 * x
        dur = 14 + (k * 3) % 7
        s.append(f'<g class="nadar" style="--dx:{dx:.0f}px;animation-duration:{dur}s;animation-delay:-{k * 3.1:.1f}s">'
                 f'<g class="ola" style="animation-delay:{k * .4:.1f}s">'
                 f'<g class="girar" style="animation-duration:{dur}s;animation-delay:-{k * 3.1 + dur / 4:.1f}s">'
                 f'<g transform="translate({x:.0f},{y:.0f})">{_pez(r["color"], tam)}</g></g>'
                 f'<text class="m" x="{x:.0f}" y="{y + tam * .42 + 13:.0f}" font-size="9.5" text-anchor="middle" '
                 f'fill="{T["texto_pez"]}">{txt(r["nombre"][:26])}{" ★" + str(r["estrellas"]) if r["estrellas"] else ""}</text>'
                 f'</g></g>')
    s.append("</g>")
    s.append(f'<rect x="14" y="{AGUA_Y - 8}" width="{ANCHO - 28}" height="{ALTO - AGUA_Y - 6}" rx="12" fill="none" '
             f'stroke="{T["borde"]}" stroke-width="1.5"/>')
    s.append(f'<text class="m" x="{ANCHO - 24}" y="30" font-size="9.5" text-anchor="end">TAMAÑO = ESTRELLAS + CÓDIGO</text>'
             f'<text class="m" x="{ANCHO - 24}" y="45" font-size="9.5" text-anchor="end" fill="{CIAN}">'
             f'PLANCTON = {d["ultimos_30"]} APORTES EN 30 DÍAS</text>')
    s.append(cerrar())
    return "".join(s)

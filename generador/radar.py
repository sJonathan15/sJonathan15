"""Radar de lenguajes: polígono tipo HUD con barrido giratorio y señales en cada lenguaje."""
import math

from estilo import AZUL, CIAN, CIELO, TURQUESA, T, abrir, cerrar, encabezado, txt

ANCHO, ALTO = 410, 300
CX, CY, R = 116, 186, 72


def _punto(k, n, r):
    ang = -math.pi / 2 + 2 * math.pi * k / n
    return CX + r * math.cos(ang), CY + r * math.sin(ang)


def generar(d):
    langs = d["lenguajes"][:6]
    total = sum(l["bytes"] for l in d["lenguajes"]) or 1
    n = max(len(langs), 3)
    # raíz cuadrada: que un lenguaje enorme (notebooks) no aplaste a los demás
    maxv = math.sqrt(langs[0]["bytes"]) if langs else 1
    css = f"""
  .barrido {{ transform-origin: {CX}px {CY}px; animation: barrer 4s linear infinite; }}
  @keyframes barrer {{ to {{ transform: rotate(360deg); }} }}
  .forma {{ transform-origin: {CX}px {CY}px; animation: abrir 1.3s cubic-bezier(.2,.9,.25,1) both; }}
  @keyframes abrir {{ from {{ transform: scale(0); opacity: 0; }} }}
  .senal {{ transform-box: fill-box; transform-origin: center; animation: senal 2.4s ease-out infinite; }}
  @keyframes senal {{ 0% {{ transform: scale(.6); opacity: .9; }} 100% {{ transform: scale(2.6); opacity: 0; }} }}
"""
    s = [abrir(ANCHO, ALTO, f"Radar de lenguajes de {d['login']}", css)]
    s.append(f"""<defs>
  <radialGradient id="pantalla"><stop offset="0" stop-color="{T['pantalla_a']}"/><stop offset="1" stop-color="{T['pantalla_b']}"/></radialGradient>
  <linearGradient id="cono" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{CIAN}" stop-opacity="0"/>
    <stop offset="1" stop-color="{CIAN}" stop-opacity=".45"/></linearGradient>
  <linearGradient id="relleno" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{CIELO}" stop-opacity=".45"/>
    <stop offset="1" stop-color="{TURQUESA}" stop-opacity=".35"/></linearGradient>
</defs>""")
    s.append(encabezado(24, 34, "RADAR DE LENGUAJES · REPOS PÚBLICOS", f"{len(d['lenguajes'])} lenguajes detectados"))
    s.append(f'<circle cx="{CX}" cy="{CY}" r="{R + 10}" fill="url(#pantalla)" stroke="{T['borde']}"/>')
    for frac in (.25, .5, .75, 1):
        pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in (_punto(k, n, R * frac) for k in range(n)))
        s.append(f'<polygon points="{pts}" fill="none" stroke="{T['red']}" stroke-width="{1.2 if frac == 1 else .7}"/>')
    for k in range(n):
        x, y = _punto(k, n, R)
        s.append(f'<line x1="{CX}" y1="{CY}" x2="{x:.1f}" y2="{y:.1f}" stroke="{T['red']}" stroke-width=".7"/>')
    # barrido
    a = math.radians(38)
    s.append(f'<path class="barrido" d="M{CX},{CY} L{CX + R + 10},{CY} A{R + 10},{R + 10} 0 0 0 '
             f'{CX + (R + 10) * math.cos(a):.1f},{CY - (R + 10) * math.sin(a):.1f}Z" fill="url(#cono)"/>')
    # forma
    vals = [math.sqrt(l["bytes"]) / maxv for l in langs] + [0.08] * (n - len(langs))
    pts = [_punto(k, n, R * max(v, .08)) for k, v in enumerate(vals)]
    s.append(f'<polygon class="forma" points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="url(#relleno)" '
             f'stroke="{AZUL}" stroke-width="1.8" stroke-linejoin="round"/>')
    for k, ((x, y), l) in enumerate(zip(pts, langs)):
        s.append(f'<circle class="senal" style="animation-delay:{k * .4:.1f}s" cx="{x:.1f}" cy="{y:.1f}" r="4" '
                 f'fill="none" stroke="{l["color"]}" stroke-width="1.5"/>'
                 f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.4" fill="{l["color"]}" stroke="{T['superficie']}" stroke-width="1.2"/>')
        lx, ly = _punto(k, n, R + 22)
        anc = "middle" if abs(lx - CX) < 12 else ("start" if lx > CX else "end")
        s.append(f'<text class="m" x="{lx:.1f}" y="{ly + 3:.1f}" font-size="8.5" text-anchor="{anc}">'
                 f'{txt(l["nombre"].upper()[:10])}</text>')
    s.append(f'<circle cx="{CX}" cy="{CY}" r="3" fill="{AZUL}"/>')
    # lista a la derecha
    x0 = 262
    s.append(f'<text class="m" x="{x0}" y="78" font-size="9.5">PARTE DEL CÓDIGO</text>')
    for k, l in enumerate(d["lenguajes"][:7]):
        y = 98 + k * 24
        p = l["bytes"] / total
        s.append(f'<circle cx="{x0 + 4}" cy="{y - 3}" r="4" fill="{l["color"]}"/>'
                 f'<text class="t" x="{x0 + 14}" y="{y}" font-size="11">{txt(l["nombre"][:14])}</text>'
                 f'<text class="m" x="{ANCHO - 24}" y="{y}" font-size="9.5" text-anchor="end">{100 * p:.0f}%</text>'
                 f'<rect x="{x0 + 14}" y="{y + 5}" width="{(ANCHO - 38 - x0) * p:.1f}" height="2.5" rx="1.2" fill="{l["color"]}"/>')
    s.append(cerrar())
    return "".join(s)

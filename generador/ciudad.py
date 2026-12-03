"""Ciudad 3D de contribuciones: cada día es una manzana; los días con más trabajo, torres más altas.

Vista oblicua: las semanas corren a la derecha (eje U, sube un poco) y los días hacia el frente
(eje V, baja a la derecha). Se ven la cara de arriba, la frontal y la izquierda de cada torre.
"""
import math

from estilo import AZUL, CIAN, CIELO, TURQUESA, T, abrir, cerrar, encabezado, mezclar, oscurecer

ANCHO, ALTO = 840, 410
U = (12.4, -2.2)          # una semana
V = (6.0, 6.2)            # un día
ORIGEN = (58, 308)
ALTURA_MAX = 128
NIVELES = [None, "#7DD3FC", CIELO, AZUL, TURQUESA]   # el 0 es el suelo del tema


def _nivel(n, maximo):
    if n == 0:
        return 0
    return 1 + min(3, int(3.999 * math.sqrt(n / maximo)))


def _p(c, f, du=0.0, dv=0.0):
    return (ORIGEN[0] + (c + du) * U[0] + (f + dv) * V[0], ORIGEN[1] + (c + du) * U[1] + (f + dv) * V[1])


def _poli(pts, color, extra=""):
    return f'<path d="M{" L".join(f"{x:.1f},{y:.1f}" for x, y in pts)}Z" fill="{color}"{extra}/>'


def _torre(c, f, alto, color, i, ventanas):
    m = 0.12                                       # margen: calles entre manzanas
    p00, p10 = _p(c, f, m, m), _p(c, f, 1 - m, m)
    p01, p11 = _p(c, f, m, 1 - m), _p(c, f, 1 - m, 1 - m)
    sube = lambda p: (p[0], p[1] - alto)
    frente = _poli([p01, p11, sube(p11), sube(p01)], oscurecer(color, .22))
    izq = _poli([p00, p01, sube(p01), sube(p00)], oscurecer(color, .36))
    arriba = _poli([sube(p00), sube(p10), sube(p11), sube(p01)], mezclar(color, "#FFFFFF", .25),
                   f' stroke="{CIAN}" stroke-width=".8" stroke-opacity=".9"')
    luces = ""
    if ventanas and alto > 24:
        for k, dy in enumerate(range(9, int(alto) - 5, 9)):
            x = p01[0] + (p11[0] - p01[0]) * .55
            y = p01[1] + (p11[1] - p01[1]) * .55 - dy
            luces += (f'<rect class="luz" style="animation-delay:{(i * 7 + k * 3) % 40 / 10:.1f}s" '
                      f'x="{x:.1f}" y="{y:.1f}" width="2.4" height="2.4" fill="#FFFFFF"/>')
    return f'<g class="torre" style="animation-delay:{c * 0.025:.3f}s">{izq}{frente}{arriba}{luces}</g>'


def generar(d):
    semanas = d["semanas"]
    maximo = max(d["record"], 1)
    css = """
  .torre { transform-box: fill-box; transform-origin: 50% 100%; animation: crecer .9s cubic-bezier(.2,.9,.25,1) both; }
  @keyframes crecer { from { transform: scaleY(0); opacity: 0; } to { transform: scaleY(1); opacity: 1; } }
  .luz { animation: parpadeo 4s ease-in-out infinite; opacity: .25; }
  @keyframes parpadeo { 0%,100% { opacity: .25; } 50% { opacity: 1; } }
  .barrido { animation: barrer 8s linear infinite; }
  @keyframes barrer { from { transform: translateX(-180px); } to { transform: translateX(1000px); } }
"""
    s = [abrir(ANCHO, ALTO, f"Ciudad de contribuciones de {d['login']}", css)]
    s.append('<defs><linearGradient id="haz" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
             f'<stop offset=".5" stop-color="#fff" stop-opacity="{T["brillo"]}"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>'
             '</linearGradient></defs>')
    s.append(encabezado(28, 38, "CIUDAD DE CONTRIBUCIONES · ÚLTIMOS 12 MESES",
                        f"{d['total']} contribuciones · {d['dias_activos']} días construyendo"))
    # placa base de la ciudad
    n = len(semanas)
    s.append(_poli([_p(-.4, -.4), _p(n + .4, -.4), _p(n + .4, 7.4), _p(-.4, 7.4)], T["superficie"],
                   f' stroke="{T["borde"]}" stroke-width="1"'))
    suelo, torres = [], []
    # de atrás (f chico) hacia adelante; en cada fila de derecha a izquierda (la cara izquierda queda encima)
    orden = sorted(((c, f) for c in range(n) for f in range(len(semanas[c]))), key=lambda t: (t[1], -t[0]))
    for i, (c, f) in enumerate(orden):
        dia = semanas[c][f]
        nv = _nivel(dia["n"], maximo)
        base = T["suelo"] if nv == 0 else mezclar(NIVELES[nv], T["tinte"], .6)
        suelo.append(_poli([_p(c, f, .06, .06), _p(c, f, .94, .06), _p(c, f, .94, .94), _p(c, f, .06, .94)], base))
        if nv:
            torres.append(_torre(c, f, 10 + math.sqrt(dia["n"] / maximo) * ALTURA_MAX, NIVELES[nv], i, nv >= 2))
    s.append("<g>" + "".join(suelo) + "</g><g>" + "".join(torres) + "</g>")
    s.append(f'<rect class="barrido" x="0" y="64" width="150" height="{ALTO - 110}" fill="url(#haz)"/>')
    lx, ly = 28, ALTO - 26
    s.append(f'<text class="m" x="{lx}" y="{ly + 4}" font-size="10">MENOS</text>')
    for k, col in enumerate(NIVELES):
        s.append(f'<rect x="{lx + 48 + k * 16}" y="{ly - 6}" width="12" height="12" rx="3" fill="{col or T["suelo"]}" '
                 f'stroke="{T["borde"]}"/>')
    s.append(f'<text class="m" x="{lx + 134}" y="{ly + 4}" font-size="10">MÁS</text>')
    s.append(f'<text class="m" x="{ANCHO - 28}" y="{ly + 4}" font-size="10" text-anchor="end">'
             f'DÍA RÉCORD {d["record"]} · MEJOR RACHA {d["mejor_racha"]} DÍAS</text>')
    s.append(f'<circle cx="{ANCHO - 34}" cy="32" r="4" fill="{CIAN}"><animate attributeName="opacity" '
             f'values="1;.2;1" dur="2s" repeatCount="indefinite"/></circle>'
             f'<text class="m" x="{ANCHO - 44}" y="36" font-size="10" text-anchor="end">EN VIVO</text>')
    s.append(cerrar())
    return "".join(s)

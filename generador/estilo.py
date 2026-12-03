"""Sistema visual común de las piezas: tema «holo» de MIRAI (cielo → azul → turquesa), claro y oscuro.

Los acentos son iguales en los dos temas; lo que cambia (fondos, textos, agua, suelo…) está en T,
un diccionario que `usar(tema)` rellena antes de generar. Las piezas leen T al dibujar.
"""
from html import escape

AZUL = "#1D4ED8"
CIELO = "#0EA5E9"
CIAN = "#22D3EE"
TURQUESA = "#14B8A6"
VIOLETA = "#7C3AED"

MONO = "ui-monospace,'JetBrains Mono','SF Mono',Menlo,Consolas,monospace"
SANS = "'Segoe UI',Rubik,'Helvetica Neue',system-ui,sans-serif"

TEMAS = {
    "claro": {
        "tinta": "#0B2540", "tenue": "#5B7590", "borde": "#CFE3F7", "fondo_a": "#F7FBFF", "fondo_b": "#EAF4FE",
        "rejilla": "#DCEBFA", "superficie": "#FFFFFF", "suelo": "#DCEBFA", "tinte": "#FFFFFF",
        "agua_a": "#E0F7FF", "agua_b": "#9EDCF5", "arena_a": "#F5E9CF", "arena_b": "#EBDDBB", "ola": "#FFFFFF",
        "texto_pez": "#0B3B5C", "pantalla_a": "#FFFFFF", "pantalla_b": "#E3F2FD", "red": "#BBD7F2",
        "pildora": "#0B2540", "pildora_txt": "#FFFFFF", "vacio": "#DCEBFA", "rayas": .5, "brillo": .75,
        "contorno": "#0B2540",
    },
    "oscuro": {
        "tinta": "#E6F1FF", "tenue": "#8EA6C2", "borde": "#1E3350", "fondo_a": "#0B1322", "fondo_b": "#0E1A2E",
        "rejilla": "#13233A", "superficie": "#101C30", "suelo": "#15263C", "tinte": "#0B1322",
        "agua_a": "#0B2E4A", "agua_b": "#06162A", "arena_a": "#1C2840", "arena_b": "#152036", "ola": "#7DD3FC",
        "texto_pez": "#BFE6FA", "pantalla_a": "#132640", "pantalla_b": "#0A1628", "red": "#21405F",
        "pildora": "#22D3EE", "pildora_txt": "#04131F", "vacio": "#1A2C44", "rayas": .06, "brillo": .22,
        "contorno": "#4A6C90",
    },
}
T = dict(TEMAS["claro"])


def usar(tema):
    T.clear()
    T.update(TEMAS[tema])


def txt(s):
    return escape(str(s), quote=True)


def mezclar(a, b, t):
    """Color entre a y b (t = 0..1)."""
    a, b = a.lstrip("#"), b.lstrip("#")
    ca = [int(a[i:i + 2], 16) for i in (0, 2, 4)]
    cb = [int(b[i:i + 2], 16) for i in (0, 2, 4)]
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(ca, cb))


def oscurecer(c, t):
    return mezclar(c, "#0B1B33", t)


def abrir(ancho, alto, titulo, extra_css=""):
    """Cabecera SVG con tarjeta de fondo, rejilla tenue y CSS (respeta prefers-reduced-motion)."""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{ancho}" height="{alto}" viewBox="0 0 {ancho} {alto}" role="img" aria-label="{txt(titulo)}">
<title>{txt(titulo)}</title>
<defs>
  <linearGradient id="fondo" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{T['fondo_a']}"/><stop offset="1" stop-color="{T['fondo_b']}"/></linearGradient>
  <pattern id="rejilla" width="22" height="22" patternUnits="userSpaceOnUse"><path d="M22 0H0V22" fill="none" stroke="{T['rejilla']}" stroke-width="0.6"/></pattern>
  <linearGradient id="acento" x1="0" x2="1"><stop offset="0" stop-color="{AZUL}"/><stop offset=".5" stop-color="{CIELO}"/><stop offset="1" stop-color="{TURQUESA}"/></linearGradient>
</defs>
<style>
  .t {{ font-family: {SANS}; fill: {T['tinta']}; }}
  .m {{ font-family: {MONO}; fill: {T['tenue']}; letter-spacing: .08em; }}
  {extra_css}
  @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} .barrido, .brillo {{ display: none; }} }}
</style>
<rect x=".5" y=".5" width="{ancho - 1}" height="{alto - 1}" rx="16" fill="url(#fondo)" stroke="{T['borde']}"/>
<rect x=".5" y=".5" width="{ancho - 1}" height="{alto - 1}" rx="16" fill="url(#rejilla)" opacity=".7"/>
"""


def encabezado(x, y, etiqueta, titulo):
    """Etiqueta mono pequeña + título; marca de acento a la izquierda."""
    return (f'<rect x="{x}" y="{y - 10}" width="3" height="30" rx="1.5" fill="url(#acento)"/>'
            f'<text class="m" x="{x + 12}" y="{y}" font-size="10">{txt(etiqueta)}</text>'
            f'<text class="t" x="{x + 12}" y="{y + 19}" font-size="16" font-weight="600">{txt(titulo)}</text>')


def cerrar():
    return "</svg>\n"

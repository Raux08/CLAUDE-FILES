# -*- coding: utf-8 -*-
"""Genera los gradientes noise del hero de Celebra Star5.

Tecnica: glows radiales sobre una base, no promedio ponderado. En las
variantes oscuras los glows son ADITIVOS (como las referencias de fondo
negro); en las claras son SUSTRACTIVOS sobre blanco, que es el equivalente
para que el color tinte sin apagarse.

Cada variante se construye del lado correcto del umbral de contraste segun
el texto que le toca, y al final se mide la luminancia real en la franja
donde cae el texto.
"""
import numpy as np
from PIL import Image
import os

OUT = "/tmp/claude-0/-home-user-CLAUDE-FILES/df6799fe-6ca6-5d7f-afb0-28c271460329/scratchpad/gradientes"
os.makedirs(OUT, exist_ok=True)

W, H = 1120, 720
BLANCO = (255, 255, 255)
NEGRO = (4, 0, 0)

MORADO   = (0x7C, 0x10, 0x9A)
ROSA     = (0xF0, 0x4D, 0x98)
ROJO     = (0xE0, 0x00, 0x34)
NARANJA  = (0xE9, 0x83, 0x00)
AMARILLO = (0xFC, 0xD9, 0x00)

# Semilla de deformacion por variante: sin esto las seis comparten silueta,
# y ademas una semilla concreta puede formar una figura reconocible sin
# querer (la rosa daba algo parecido a un corazon).
SEMILLAS = {"morado": 3, "rojo": 21, "negro": 47, "rosa": 64, "naranja": 88, "amarillo": 105}

# --- Ajustes del set ---------------------------------------------------
# SATURACION 1.0 = color pleno. Bajarlo apaga los gradientes: se probo a
# 0.66 y quedaron opacos.
# WARP en (0,0) desactiva la deformacion y deja los blooms radiales limpios.
SATURACION = 1.0
WARP = (0.0, 0.0)
SUFIJO = ""
import sys
if "--warp" in sys.argv:
    WARP = (0.105, 0.016)
    SUFIJO = "-warp"

# nombre -> (modo, base, [(color, cx, cy, radio, fuerza)], texto)
VARIANTES = {
    "morado": ("oscuro", (0x0B, 0x01, 0x12), [
        (MORADO,               0.20, 0.68, 0.34, 1.00),
        ((0xB0, 0x1E, 0xD8),   0.46, 0.24, 0.26, 0.72),
        (ROSA,                 0.86, 0.78, 0.30, 0.52),
        ((0x3A, 0x00, 0x7A),   0.72, 0.40, 0.34, 0.66),
    ], BLANCO),

    "rojo": ("oscuro", (0x0E, 0x00, 0x04), [
        (ROJO,                 0.24, 0.66, 0.34, 1.00),
        ((0xFF, 0x2E, 0x5E),   0.52, 0.26, 0.24, 0.62),
        ((0x9A, 0x00, 0x64),   0.84, 0.74, 0.30, 0.66),
        ((0xE9, 0x40, 0x00),   0.70, 0.46, 0.26, 0.44),
    ], BLANCO),

    # Quinquenios: negro y grises, sin color de marca. El hito es
    # institucional y no debe leerse festivo. El techo de luminancia deja
    # subir los grises hasta ~#6F6F6F antes de comprometer el texto blanco,
    # que es rango suficiente para que se lea como gradiente y no como plano.
    "negro": ("oscuro", (0x04, 0x04, 0x05), [
        ((0x82, 0x82, 0x88),   0.17, 0.74, 0.25, 0.74),
        ((0x3A, 0x3A, 0x40),   0.82, 0.68, 0.27, 0.44),
        ((0x50, 0x50, 0x56),   0.52, 0.16, 0.21, 0.34),
        ((0x10, 0x10, 0x14),   0.94, 0.20, 0.22, 0.24),
    ], BLANCO),

    "rosa": ("claro", (0xFF, 0xFF, 0xFF), [
        (ROSA,                 0.22, 0.66, 0.34, 1.00),
        ((0xFF, 0x8F, 0xC4),   0.54, 0.24, 0.28, 0.80),
        ((0xFF, 0xB0, 0x7A),   0.88, 0.76, 0.30, 0.62),
        ((0xC8, 0x5A, 0xD8),   0.74, 0.42, 0.24, 0.42),
    ], NEGRO),

    "naranja": ("claro", (0xFF, 0xFF, 0xFF), [
        (NARANJA,              0.24, 0.68, 0.34, 1.00),
        (AMARILLO,             0.58, 0.24, 0.30, 0.86),
        ((0xFF, 0x9A, 0x62),   0.88, 0.74, 0.28, 0.70),
        ((0xF0, 0x6D, 0x98),   0.78, 0.46, 0.22, 0.34),
    ], NEGRO),

    "amarillo": ("claro", (0xFF, 0xFF, 0xFF), [
        (AMARILLO,             0.24, 0.66, 0.36, 1.00),
        ((0xFF, 0xE7, 0x3A),   0.56, 0.24, 0.30, 0.88),
        (NARANJA,              0.88, 0.76, 0.26, 0.56),
        ((0xFF, 0xF0, 0x9A),   0.70, 0.44, 0.26, 0.60),
    ], NEGRO),
}


def campo(celdas, semilla, amp):
    """Ruido suave de baja frecuencia: rejilla chica interpolada a bicubico.
    Sirve para deformar el campo de coordenadas."""
    rng = np.random.default_rng(semilla)
    alto = celdas
    ancho = max(2, int(round(celdas * W / H)))
    chico = rng.normal(0.0, 1.0, (alto, ancho)).astype(np.float32)
    grande = np.array(
        Image.fromarray(chico, mode="F").resize((W, H), Image.BICUBIC), np.float32)
    grande -= grande.mean()
    grande /= (grande.std() + 1e-6)
    return grande * amp


def glows(modo, base, blobs, warp=None, semilla=3):
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    xs /= W
    ys /= H
    ar = H / W

    # Domain warping: se deforma el campo de coordenadas antes de medir la
    # distancia a cada blob. Es lo que rompe la forma circular y da el
    # aspecto organico de las referencias.
    # La frecuencia tiene que ser BAJA: las referencias tienen formas grandes
    # apenas dobladas. Con celdas altas el resultado se vuelve nublado y
    # moteado, que es otra cosa.
    a1, a2 = WARP if warp is None else warp
    if a1 or a2:
        xs = xs + campo(2, semilla, a1) + campo(4, semilla + 100, a2)
        ys = ys + campo(2, semilla + 200, a1) + campo(4, semilla + 300, a2)

    out = np.tile(np.array(base, np.float32), (H, W, 1))

    for color, cx, cy, r, fuerza in blobs:
        d2 = (xs - cx) ** 2 + ((ys - cy) * ar) ** 2
        w = (np.exp(-d2 / (2 * r * r)) * fuerza).astype(np.float32)[:, :, None]
        c = np.array(color, np.float32)
        if modo == "oscuro":
            out = out + w * c                       # glow aditivo
        else:
            out = out - w * (255.0 - c)             # tinte sustractivo
    return np.clip(out, 0, 255)


def desaturar(img, s):
    """Acerca cada pixel a su propio gris. Conserva la luminancia."""
    g = (img * np.array([0.2126, 0.7152, 0.0722], np.float32)).sum(axis=2, keepdims=True)
    return np.clip(g + (img - g) * s, 0, 255)


def grano(img, sigma=7.5, semilla=11):
    """Grano fino: luma + una pizca de croma, que es lo que da el 'noise'."""
    rng = np.random.default_rng(semilla)
    luma = rng.normal(0.0, sigma, (H, W, 1)).astype(np.float32)
    croma = rng.normal(0.0, sigma * 0.35, (H, W, 3)).astype(np.float32)
    return np.clip(img + luma + croma, 0, 255)


def techo(img, Lmax):
    """Comprime la luminancia hacia un techo, sin recortarla de golpe.
    Escala el RGB proporcionalmente: conserva tono y saturacion, solo baja
    el brillo. Un velo negro encima apagaria el color; esto no."""
    L = lum(img)
    Lp = Lmax * (1.0 - np.exp(-L / Lmax))
    f = np.power(np.maximum(Lp, 1e-6) / np.maximum(L, 1e-6), 1.0 / 2.4)
    return np.clip(img * f[:, :, None], 0, 255)


def piso(img, Lmin):
    """Espejo de techo() para las variantes claras: comprime la oscuridad
    hacia un piso, escalando el RGB hacia blanco."""
    L = lum(img)
    D = 1.0 - L
    Dmax = 1.0 - Lmin
    Dp = Dmax * (1.0 - np.exp(-D / Dmax))
    g = np.power(np.maximum(Dp, 1e-6) / np.maximum(D, 1e-6), 1.0 / 2.4)
    return np.clip(255.0 - (255.0 - img) * g[:, :, None], 0, 255)


def garantizar(img, hacia, Lobjetivo, modo):
    """Pasada exacta. La compresion de techo()/piso() usa una aproximacion
    del exponente sRGB que se queda corta en colores muy saturados, asi que
    aca se resuelve por biseccion el punto exacto de mezcla hacia blanco o
    negro que pone cada pixel del lado correcto del umbral. Solo toca los
    pixeles que lo necesitan; el resto queda intacto."""
    L = lum(img)
    falta = (L > Lobjetivo) if modo == "oscuro" else (L < Lobjetivo)
    if not falta.any():
        return img

    dest = np.array(hacia, np.float32)
    lo = np.zeros_like(L)
    hi = np.ones_like(L)
    for _ in range(16):
        mid = (lo + hi) / 2.0
        Lm = lum(img + (dest - img) * mid[:, :, None])
        # mas mezcla = mas cerca de 'hacia'; ajusta segun de que lado falte
        mueve = (Lm > Lobjetivo) if modo == "oscuro" else (Lm < Lobjetivo)
        lo = np.where(mueve, mid, lo)
        hi = np.where(mueve, hi, mid)

    t_mix = np.where(falta, hi, 0.0)[:, :, None]
    return np.clip(img + (dest - img) * t_mix, 0, 255)


def lum(rgb):
    c = rgb / 255.0
    c = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * c[..., 0] + 0.7152 * c[..., 1] + 0.0722 * c[..., 2]


def contraste(a, b):
    hi, lo = np.maximum(a, b), np.minimum(a, b)
    return (hi + 0.05) / (lo + 0.05)


print("%-9s %-7s %-10s %-10s %-8s %s" % ("COLOR", "TEXTO", "PEOR", "MEJOR", "SATUR.", "AA"))
print("-" * 60)

for nombre, (modo, base, blobs, texto) in VARIANTES.items():
    # Menos saturacion: los blooms a plena pureza salian electricos.
    img = desaturar(glows(modo, base, blobs, semilla=SEMILLAS[nombre]), SATURACION)
    img = grano(img)
    # Techo / piso de luminancia: garantiza AA en todo el lienzo, no solo
    # en el promedio. Se aplica despues del grano para que ningun pico de
    # grano se escape por encima del umbral.
    if modo == "oscuro":
        img = techo(img, 0.16)
        img = garantizar(img, (0, 0, 0), 0.175, "oscuro")      # blanco >= 4.66:1
    else:
        img = piso(img, 0.20)
        img = garantizar(img, (255, 255, 255), 0.205, "claro")  # negro >= 5.06:1
    Image.fromarray(img.astype(np.uint8)).save(
        os.path.join(OUT, "hero-gradient-%s%s.jpg" % (nombre, SUFIJO)), quality=90, optimize=True)

    zona = img[int(H * 0.16):int(H * 0.90), int(W * 0.06):int(W * 0.94)]
    ratios = contraste(lum(zona), lum(np.array(texto, np.float32)))
    peor, mejor = ratios.min(), ratios.max()

    # saturacion media, para confirmar que el color realmente se lee
    mx, mn = zona.max(axis=2), zona.min(axis=2)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0).mean()

    print("%-9s %-7s %-10s %-10s %-8s %s" % (
        nombre, "blanco" if texto == BLANCO else "negro",
        "%.2f:1" % peor, "%.2f:1" % mejor, "%.0f%%" % (sat * 100),
        "OK" if peor >= 4.5 else "REPRUEBA (%.2f)" % peor))

print()
for f in sorted(os.listdir(OUT)):
    print("  %-32s %6.0f KB" % (f, os.path.getsize(os.path.join(OUT, f)) / 1024))

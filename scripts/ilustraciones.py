#!/usr/bin/env python3
"""Dibuja las ilustraciones propias del informe (sin fotos de terceros).

Salida:
  docs/portada.png              portada del README y del PDF
  docs/mitos-vs-evidencia.png   tarjeta con tres mitos y lo que muestra la evidencia

Requisitos: Pillow (pip install pillow) y la fuente Inter
(en Debian/Ubuntu: apt install fonts-inter).

Uso: python3 scripts/ilustraciones.py
"""
from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parent.parent
FONDO = (20, 20, 20)
TINTA = (245, 242, 236)
GRIS = (150, 150, 150)
TENUE = (52, 52, 52)
NARANJA = (244, 114, 48)
AZUL = (37, 125, 224)
CARPETAS_FUENTE = [
    Path("/usr/share/fonts/opentype/inter"),
    Path("/usr/share/fonts/truetype/inter"),
    Path.home() / ".local/share/fonts",
    Path("/Library/Fonts"),
]


def fuente(peso: str, tamano: int) -> ImageFont.FreeTypeFont:
    for carpeta in CARPETAS_FUENTE:
        for extension in ("otf", "ttf"):
            ruta = carpeta / f"Inter-{peso}.{extension}"
            if ruta.exists():
                return ImageFont.truetype(str(ruta), tamano)
    sys.exit("No encontré la fuente Inter. Instálala (fonts-inter) y vuelve a intentar.")


def telefono(d: ImageDraw.ImageDraw, x: int, y: int, ancho: int, alto: int,
             corte: float = 0.62) -> None:
    """Un teléfono con un feed infinito que se corta: el 'desenganche'."""
    d.rounded_rectangle((x, y, x + ancho, y + alto), radius=36, outline=TINTA, width=5)
    d.rounded_rectangle((x + ancho // 2 - 40, y + 16, x + ancho // 2 + 40, y + 26),
                        radius=5, fill=TENUE)
    margen, tarjeta, separacion = 26, 74, 18
    limite = y + 50 + int((alto - 80) * corte)
    yy = y + 50
    i = 0
    while yy + tarjeta < y + alto - 30:
        color = TENUE if yy > limite else (60, 60, 60)
        d.rounded_rectangle((x + margen, yy, x + ancho - margen, yy + tarjeta),
                            radius=14, fill=color)
        if yy <= limite:
            d.rounded_rectangle((x + margen + 14, yy + 14, x + margen + 60, yy + 60),
                                radius=10, fill=NARANJA if i % 3 == 0 else AZUL)
            d.rounded_rectangle((x + margen + 76, yy + 20, x + ancho - margen - 20, yy + 30),
                                radius=5, fill=(110, 110, 110))
            d.rounded_rectangle((x + margen + 76, yy + 42, x + ancho - margen - 70, yy + 52),
                                radius=5, fill=(85, 85, 85))
        yy += tarjeta + separacion
        i += 1
    # La línea de corte: el momento en que dejas de scrollear.
    d.line((x - 40, limite + 40, x + ancho + 40, limite + 40), fill=NARANJA, width=6)


def portada() -> None:
    ancho, alto = 1600, 800
    imagen = Image.new("RGB", (ancho, alto), FONDO)
    d = ImageDraw.Draw(imagen)
    telefono(d, 1110, 90, 330, 640)
    d.text((110, 150), "Desenganche", font=fuente("Black", 118), fill=TINTA)
    d.rectangle((116, 300, 380, 310), fill=NARANJA)
    d.text((116, 350), "Doomscrolling, dopamina y procrastinación", font=fuente("SemiBold", 40),
           fill=TINTA)
    d.text((116, 404), "en estudiantes: lo que dice la evidencia", font=fuente("SemiBold", 40),
           fill=GRIS)
    puntos = ["Cada cifra con su fuente", "Mitos marcados", "Datos de Chile",
              "Dónde pedir ayuda"]
    for i, punto in enumerate(puntos):
        yy = 520 + i * 48
        d.ellipse((118, yy + 10, 134, yy + 26), fill=NARANJA if i == 1 else AZUL)
        d.text((152, yy), punto, font=fuente("Medium", 30), fill=TINTA)
    d.text((116, 740), "Víctor Barrera · CC BY 4.0", font=fuente("Medium", 22), fill=GRIS)
    imagen.save(RAIZ / "docs" / "portada.png", optimize=True)
    print("  portada.png")


def mitos_vs_evidencia() -> None:
    ancho, alto = 1600, 900
    imagen = Image.new("RGB", (ancho, alto), FONDO)
    d = ImageDraw.Draw(imagen)
    d.text((90, 70), "Mito vs. evidencia", font=fuente("Black", 72), fill=TINTA)
    d.rectangle((94, 170, 300, 178), fill=NARANJA)
    pares = [
        ("\"Tienes la dopamina quemada.\"",
         "No se vacía ni se recarga: cambia el hábito."),
        ("\"Tenemos 8 segundos de atención.\"",
         "Sale de un informe de marketing sin fuente."),
        ("\"El modo nocturno arregla el sueño.\"",
         "No mejoró el sueño. Pesa más acostarse tarde."),
    ]
    for i, (mito, evidencia) in enumerate(pares):
        y = 240 + i * 205
        d.rounded_rectangle((90, y, 760, y + 165), radius=22, fill=(40, 40, 40))
        d.rounded_rectangle((120, y + 26, 232, y + 64), radius=10, fill=NARANJA)
        d.text((134, y + 30), "MITO", font=fuente("Bold", 26), fill=FONDO)
        d.text((120, y + 88), mito, font=fuente("SemiBold", 32), fill=TINTA)
        d.text((790, y + 62), "→", font=fuente("Bold", 48), fill=GRIS)
        d.rounded_rectangle((860, y, 1510, y + 165), radius=22, fill=(30, 44, 62))
        d.rounded_rectangle((890, y + 26, 1072, y + 64), radius=10, fill=AZUL)
        d.text((904, y + 30), "EVIDENCIA", font=fuente("Bold", 26), fill=TINTA)
        d.text((890, y + 88), evidencia, font=fuente("Regular", 27), fill=TINTA)
    imagen.save(RAIZ / "docs" / "mitos-vs-evidencia.png", optimize=True)
    print("  mitos-vs-evidencia.png")


def main() -> None:
    (RAIZ / "docs").mkdir(exist_ok=True)
    print("Ilustraciones:")
    portada()
    mitos_vs_evidencia()


if __name__ == "__main__":
    main()

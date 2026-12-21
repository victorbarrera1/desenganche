#!/usr/bin/env python3
"""Genera la vista previa animada del README: docs/vista-previa.gif.

Requisitos: Pillow (pip install pillow) y la fuente Inter instalada
(en Debian/Ubuntu: apt install fonts-inter).

Uso: python3 scripts/vista_previa.py
"""
from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parent.parent
ANCHO, ALTO = 960, 480
FONDO = (20, 20, 20)
TINTA = (245, 242, 236)
GRIS = (150, 150, 150)
TENUE = (60, 60, 60)
NARANJA = (244, 114, 48)
AZUL = (37, 125, 224)
CARPETAS_FUENTE = [
    Path("/usr/share/fonts/opentype/inter"),
    Path("/usr/share/fonts/truetype/inter"),
    Path.home() / ".local/share/fonts",
    Path("/Library/Fonts"),
]
SECCIONES = ["portada", "datos de Chile", "mitos", "qué funciona", "ayuda"]


def fuente(peso: str, tamano: int) -> ImageFont.FreeTypeFont:
    for carpeta in CARPETAS_FUENTE:
        for extension in ("otf", "ttf"):
            ruta = carpeta / f"Inter-{peso}.{extension}"
            if ruta.exists():
                return ImageFont.truetype(str(ruta), tamano)
    sys.exit("No encontré la fuente Inter. Instálala (fonts-inter) y vuelve a intentar.")


F = {
    "titulo": fuente("Black", 84),
    "h1": fuente("Bold", 38),
    "h2": fuente("SemiBold", 24),
    "texto": fuente("Regular", 21),
    "texto_chico": fuente("Regular", 19),
    "chico": fuente("Medium", 16),
    "cifra": fuente("Black", 64),
    "etiqueta": fuente("Bold", 16),
}


def lienzo(numero: int) -> tuple[Image.Image, ImageDraw.ImageDraw]:
    imagen = Image.new("RGB", (ANCHO, ALTO), FONDO)
    d = ImageDraw.Draw(imagen)
    d.text((48, 32), "DESENGANCHE", font=F["chico"], fill=NARANJA)
    d.text((182, 32), SECCIONES[numero].upper(), font=F["chico"], fill=GRIS)
    for i in range(len(SECCIONES)):
        x = ANCHO - 48 - (len(SECCIONES) - i) * 18
        d.ellipse((x, 38, x + 8, 46), fill=NARANJA if i == numero else TENUE)
    return imagen, d


def portada() -> list[tuple[Image.Image, int]]:
    cuadros = []
    for paso in range(8):
        imagen, d = lienzo(0)
        d.text((60, 110), "Desenganche", font=F["titulo"], fill=TINTA)
        largo = int(240 * min(1, (paso + 1) / 5))
        d.rectangle((66, 220, 66 + largo, 228), fill=NARANJA)
        if paso >= 4:
            d.text((66, 262), "Doomscrolling, dopamina y procrastinación", font=F["h2"], fill=TINTA)
            d.text((66, 298), "en estudiantes: lo que dice la evidencia", font=F["h2"], fill=GRIS)
        if paso >= 6:
            d.text((66, 400), "Cada cifra con su fuente · mitos marcados · datos de Chile",
                   font=F["chico"], fill=GRIS)
        cuadros.append((imagen, 140 if paso < 7 else 1800))
    return cuadros


def datos_chile() -> list[tuple[Image.Image, int]]:
    cifras = [
        (51, "%", "se distrae con dispositivos\nen clases de matemáticas", "OCDE: 30%", "PISA 2022"),
        (45, "+ h", "a la semana en redes\na los 15 años", "OCDE: 35 h", "OCDE vía prensa"),
        (23, "%", "de los menores de 30 con\nsíntomas de depresión\nmoderados o severos",
         "Total: 16,2%", "ACHS-UC, oct. 2026"),
    ]
    cuadros = []
    pasos = 7
    for paso in range(pasos + 1):
        imagen, d = lienzo(1)
        d.text((60, 86), "Chile está en la parte alta", font=F["h1"], fill=TINTA)
        for i, (valor, unidad, texto, comparacion, fuente_) in enumerate(cifras):
            x = 60 + i * 300
            actual = round(valor * paso / pasos)
            d.text((x, 170), f"{actual}{unidad}", font=F["cifra"], fill=NARANJA)
            d.multiline_text((x, 256), texto, font=F["texto_chico"], fill=TINTA, spacing=6)
            if paso == pasos:
                d.text((x, 350), comparacion, font=F["h2"], fill=AZUL)
                d.text((x, 410), fuente_, font=F["chico"], fill=GRIS)
        cuadros.append((imagen, 90 if paso < pasos else 2600))
    return cuadros


def mitos() -> list[tuple[Image.Image, int]]:
    pares = [
        ("\"Tienes la dopamina quemada.\"", "No se vacía ni se recarga: cambia el hábito."),
        ("\"Tenemos 8 segundos de atención.\"", "Sale de un informe de marketing sin fuente."),
        ("\"Un hábito se forma en 21 días.\"", "La mediana fue 66 días (rango de 18 a 254)."),
    ]
    cuadros = []
    for visibles in range(1, len(pares) + 1):
        imagen, d = lienzo(2)
        d.text((60, 86), "Mito vs. evidencia", font=F["h1"], fill=TINTA)
        for i, (mito, evidencia) in enumerate(pares[:visibles]):
            y = 164 + i * 96
            d.rounded_rectangle((60, y, 126, y + 26), radius=6, fill=NARANJA)
            d.text((70, y + 4), "MITO", font=F["etiqueta"], fill=FONDO)
            d.text((142, y), mito, font=F["h2"], fill=TINTA)
            d.text((142, y + 38), "→ " + evidencia, font=F["texto"], fill=GRIS)
        cuadros.append((imagen, 1500 if visibles < len(pares) else 2600))
    return cuadros


def que_funciona() -> list[tuple[Image.Image, int]]:
    filas = [
        ("Planes si-entonces", 0.65, "d"),
        ("Terapia cognitivo-conductual", 0.55, "g"),
        ("Ponerse a prueba", 0.50, "g"),
        ("Mezclar ejercicios", 0.34, "g"),
        ("Limitar redes", 0.28, "g"),
    ]
    cuadros = []
    pasos = 7
    escala = 520 / 0.8
    for paso in range(pasos + 1):
        imagen, d = lienzo(3)
        d.text((60, 86), "Qué funciona, y cuánto", font=F["h1"], fill=TINTA)
        for i, (nombre, valor, medida) in enumerate(filas):
            y = 160 + i * 52
            d.text((60, y + 4), nombre, font=F["texto"], fill=TINTA)
            largo = int(valor * escala * paso / pasos)
            d.rounded_rectangle((380, y + 4, 380 + max(largo, 6), y + 30), radius=4, fill=AZUL)
            if paso == pasos:
                d.text((390 + largo, y + 6), f"{medida} = {valor:.2f}".replace(".", ","),
                       font=F["chico"], fill=TINTA)
        d.text((60, 432), "Tamaño de efecto estandarizado. 0,2 pequeño · 0,5 mediano · 0,8 grande",
               font=F["chico"], fill=GRIS)
        cuadros.append((imagen, 90 if paso < pasos else 2600))
    return cuadros


def ayuda() -> list[tuple[Image.Image, int]]:
    imagen, d = lienzo(4)
    d.text((60, 86), "Si te pasa a ti", font=F["h1"], fill=TINTA)
    d.text((60, 150), "Dos semanas o más con el ánimo bajo no es solo procrastinación.",
           font=F["h2"], fill=TINTA)
    d.text((60, 224), "*4141", font=F["cifra"], fill=NARANJA)
    d.text((300, 236), "Gratis, las 24 horas, desde cualquier celular", font=F["texto"], fill=TINTA)
    d.text((300, 268), "Ministerio de Salud de Chile", font=F["chico"], fill=GRIS)
    d.text((60, 330), "Salud Responde: 600 360 7777 · SAMU: 131", font=F["h2"], fill=GRIS)
    d.text((60, 410), "Lee el informe completo en el repositorio", font=F["chico"], fill=GRIS)
    return [(imagen, 3200)]


def main() -> None:
    cuadros = portada() + datos_chile() + mitos() + que_funciona() + ayuda()
    imagenes = [c[0] for c in cuadros]
    duraciones = [c[1] for c in cuadros]
    destino = RAIZ / "docs" / "vista-previa.gif"
    destino.parent.mkdir(exist_ok=True)
    imagenes[0].save(destino, save_all=True, append_images=imagenes[1:], duration=duraciones,
                     loop=0, optimize=True)
    print(f"GIF listo: {destino.relative_to(RAIZ)} ({len(imagenes)} cuadros)")


if __name__ == "__main__":
    main()

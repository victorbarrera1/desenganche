#!/usr/bin/env python3
"""Genera los gráficos del informe a partir de los CSV de datos/.

Cada gráfico lee su CSV, dibuja solo esos valores y escribe la fuente al pie.
Salida: docs/graficos/*.png

Requisitos: matplotlib (pip install matplotlib). Usa la fuente Inter si está
instalada (en Debian/Ubuntu: apt install fonts-inter).

Uso: python3 scripts/graficos.py
"""
from __future__ import annotations

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

RAIZ = Path(__file__).resolve().parent.parent
DATOS = RAIZ / "datos"
SALIDA = RAIZ / "docs" / "graficos"

SUPERFICIE = "#ffffff"
TINTA = "#191919"
TINTA_2 = "#666666"
GRILLA = "#e6e6e6"
SERIE_1 = "#257de0"  # azul: comparación, promedio OCDE, "antes"
SERIE_2 = "#f47230"  # naranja: Chile, "después", lo que se destaca

if any("Inter" in f.name for f in font_manager.fontManager.ttflist):
    plt.rcParams["font.family"] = "Inter"
plt.rcParams.update({
    "figure.facecolor": SUPERFICIE,
    "axes.facecolor": SUPERFICIE,
    "axes.edgecolor": GRILLA,
    "axes.labelcolor": TINTA_2,
    "xtick.color": TINTA_2,
    "ytick.color": TINTA,
    "text.color": TINTA,
    "font.size": 11,
})


def leer(nombre: str) -> list[dict[str, str]]:
    with open(DATOS / nombre, encoding="utf-8") as archivo:
        return list(csv.DictReader(archivo))


def numero(valor: float, decimales: int = 0) -> str:
    """Formato chileno: coma decimal."""
    texto = f"{valor:.{decimales}f}"
    return texto.replace(".", ",").replace("-", "−")


def figura(titulo: str, subtitulo: str, alto: float = 4.6):
    fig, ax = plt.subplots(figsize=(9, alto), dpi=200)
    fig.subplots_adjust(left=0.36, right=0.93, top=0.78, bottom=0.2)
    fig.text(0.04, 0.93, titulo, fontsize=16, fontweight="bold", color=TINTA)
    fig.text(0.04, 0.865, subtitulo, fontsize=11, color=TINTA_2)
    for lado in ("top", "right", "left"):
        ax.spines[lado].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.grid(axis="x", color=GRILLA, linewidth=0.8)
    ax.set_axisbelow(True)
    return fig, ax


def pie(fig, texto: str) -> None:
    fig.text(0.04, 0.04, texto, fontsize=8.5, color=TINTA_2)


def guardar(fig, nombre: str) -> None:
    SALIDA.mkdir(parents=True, exist_ok=True)
    fig.savefig(SALIDA / nombre, facecolor=SUPERFICIE)
    plt.close(fig)
    print(f"  {nombre}")


def leyenda(ax, etiquetas_colores, donde: str = "lower right") -> None:
    from matplotlib.patches import Patch
    ax.legend(
        handles=[Patch(color=c, label=e) for e, c in etiquetas_colores],
        loc=donde, frameon=False, fontsize=10,
    )


def barras_agrupadas(filas, clave_grupo, orden_grupos, colores, titulo, subtitulo,
                     fuente, archivo, unidad="%", tope=None):
    indicadores = list(dict.fromkeys(f[clave_grupo[0]] for f in filas))
    fig, ax = figura(titulo, subtitulo)
    alto = 0.34
    for i, grupo in enumerate(orden_grupos):
        valores = []
        for indicador in indicadores:
            fila = next(f for f in filas
                        if f[clave_grupo[0]] == indicador and f[clave_grupo[1]] == grupo)
            valores.append(float(fila["valor"]))
        posiciones = [j + (i - 0.5) * (alto + 0.04) for j in range(len(indicadores))]
        ax.barh(posiciones, valores, height=alto, color=colores[i], label=grupo)
        for p, v in zip(posiciones, valores):
            ax.text(v + 1, p, f"{numero(v)}{unidad}", va="center", fontsize=10.5, color=TINTA)
    ax.set_yticks(range(len(indicadores)))
    ax.set_yticklabels([partir(t, 34) for t in indicadores])
    ax.invert_yaxis()
    ax.set_xlim(0, tope or max(float(f["valor"]) for f in filas) * 1.25)
    leyenda(ax, list(zip(orden_grupos, colores)))
    pie(fig, fuente)
    guardar(fig, archivo)


def partir(texto: str, ancho: int) -> str:
    palabras, lineas, actual = texto.split(), [], ""
    for palabra in palabras:
        if len(actual) + len(palabra) + 1 > ancho and actual:
            lineas.append(actual)
            actual = palabra
        else:
            actual = f"{actual} {palabra}".strip()
    lineas.append(actual)
    return "\n".join(lineas)


def distraccion_en_clases() -> None:
    barras_agrupadas(
        leer("distraccion-en-clases.csv"), ("indicador", "grupo"),
        ["Chile", "Promedio OCDE"], [SERIE_2, SERIE_1],
        "En Chile, la mitad se distrae con el celular en clases",
        "Estudiantes de 15 años, clases de matemáticas, % que lo reporta",
        "Fuente: OCDE, PISA 2022, nota de país de Chile.",
        "distraccion-en-clases.png", tope=65,
    )


def horas_en_redes() -> None:
    filas = leer("horas-en-redes.csv")
    fig, ax = figura("Más de 45 horas a la semana en redes a los 15 años",
                     "Horas semanales declaradas en redes sociales", alto=3.6)
    nombres = [f["grupo"] for f in filas]
    valores = [float(f["valor"]) for f in filas]
    ax.barh(nombres, valores, height=0.5, color=[SERIE_2, SERIE_1])
    for n, v, f in zip(nombres, valores, filas):
        prefijo = "más de " if f["grupo"] == "Chile" else ""
        ax.text(v + 0.8, n, f"{prefijo}{numero(v)} h", va="center", fontsize=10.5)
    ax.invert_yaxis()
    ax.set_xlim(0, 60)
    pie(fig, "Fuente: 24horas, sobre el informe OCDE «Growing up in the social media age» (2026). "
             "Cifra de prensa; las actividades pueden traslaparse.")
    guardar(fig, "horas-en-redes.png")


def video_corto() -> None:
    filas = leer("video-corto-correlaciones.csv")
    fig, ax = figura("Más video corto, peor atención y autocontrol",
                     "Correlación (r) entre uso de video corto y cada resultado. "
                     "Asociación, no causa", alto=3.9)
    nombres = [f["resultado"] for f in filas]
    valores = [float(f["r"]) for f in filas]
    ax.barh(nombres, valores, height=0.5, color=SERIE_1)
    for n, v in zip(nombres, valores):
        ax.text(v - 0.012, n, f"r = {numero(v, 2)}", va="center", ha="right", fontsize=10.5)
    ax.axvline(0, color=TINTA_2, linewidth=1)
    ax.set_xlim(-0.55, 0.02)
    ax.invert_yaxis()
    ax.set_xticks([-0.5, -0.4, -0.3, -0.2, -0.1, 0])
    ax.set_xticklabels([numero(t, 1) for t in [-0.5, -0.4, -0.3, -0.2, -0.1, 0]])
    pie(fig, "Fuente: meta-análisis de 71 estudios y 98.299 personas, Psychological Bulletin 2025. "
             "Casi todos los estudios son transversales.")
    guardar(fig, "video-corto-correlaciones.png")


def trampa_colectiva() -> None:
    filas = leer("trampa-colectiva.csv")
    fig, ax = figura("La trampa colectiva de TikTok",
                     "Dólares, usuarios universitarios de EE. UU. (n = 371)", alto=3.6)
    nombres = [partir(f["escenario"], 34) for f in filas]
    valores = [float(f["dolares"]) for f in filas]
    ax.barh(nombres, valores, height=0.5, color=[SERIE_1, SERIE_2])
    for n, v in zip(nombres, valores):
        ax.text(v + 0.8, n, f"US$ {numero(v)}", va="center", fontsize=10.5)
    ax.invert_yaxis()
    ax.set_xlim(0, 68)
    pie(fig, "Fuente: Bursztyn y otros, «When Product Markets Become Collective Traps», "
             "versión de noviembre de 2024; American Economic Review 2025.")
    guardar(fig, "trampa-colectiva.png")


def sueno() -> None:
    filas = {f["medida"]: float(f["horas"]) for f in leer("sueno-universitarios.csv")}
    minimo = filas["Recomendado mínimo (18 a 25 años)"]
    maximo = filas["Recomendado máximo (18 a 25 años)"]
    medido = filas["Promedio medido en universitarios de primer año"]
    fig, ax = figura("Los universitarios duermen menos de lo recomendado",
                     "Horas de sueño por noche", alto=3.4)
    ax.barh(["Recomendado\n(18 a 25 años)"], [maximo - minimo], left=[minimo],
            height=0.45, color=SERIE_1)
    ax.text(maximo + 0.08, 0, "7 a 9 h", va="center", fontsize=10.5)
    ax.barh(["Promedio medido\n(primer año)"], [medido], height=0.45, color=SERIE_2)
    ax.text(medido + 0.08, 1, "6 h 37 min", va="center", fontsize=10.5)
    ax.invert_yaxis()
    ax.set_xlim(0, 10.5)
    pie(fig, "Fuentes: National Sleep Foundation (recomendación); Creswell y otros, PNAS 2023 "
             "(más de 600 estudiantes con pulsera; 21% dormía menos de 6 h).")
    guardar(fig, "sueno-universitarios.png")


def uso_problematico() -> None:
    filas = leer("uso-problematico-europa.csv")
    fig, ax = figura("El uso problemático de redes sube en Europa",
                     "Adolescentes de 11, 13 y 15 años, % con uso problemático", alto=4.0)
    nombres = [f"{f['grupo']} {f['anio']}" for f in filas]
    valores = [float(f["valor"]) for f in filas]
    colores = [SERIE_1, SERIE_2, SERIE_2, SERIE_2]
    ax.barh(nombres, valores, height=0.55, color=colores)
    for n, v in zip(nombres, valores):
        ax.text(v + 0.2, n, f"{numero(v)}%", va="center", fontsize=10.5)
    ax.invert_yaxis()
    ax.set_xlim(0, 16)
    leyenda(ax, [("2018", SERIE_1), ("2022", SERIE_2)])
    pie(fig, "Fuente: OMS Europa, estudio HBSC (25 de septiembre de 2024).")
    guardar(fig, "uso-problematico-europa.png")


def politicas() -> None:
    filas = leer("politicas-resultados.csv")
    fig, ax = figura("Sacar el celular de la sala funciona; sacar las redes, poco",
                     "EE. UU.: % que usa el celular en clases (bolsas con candado). "
                     "Australia: % de menores de 16 en redes restringidas", alto=4.0)
    etiquetas = [f["etiqueta"] for f in filas]
    valores = [float(f["valor"]) for f in filas]
    colores = [SERIE_1 if f["momento"].startswith("Antes") else SERIE_2 for f in filas]
    ax.barh(range(len(valores)), valores, height=0.6, color=colores)
    for p, v in enumerate(valores):
        ax.text(v + 1, p, f"{numero(v)}%", va="center", fontsize=10.5)
    ax.set_yticks(range(len(valores)))
    ax.set_yticklabels(etiquetas)
    ax.invert_yaxis()
    ax.set_xlim(0, 100)
    leyenda(ax, [("Antes", SERIE_1), ("Después", SERIE_2)], donde="upper right")
    pie(fig, "Fuentes: Allcott y otros, agosto de 2026 (efecto en notas cercano a cero); "
             "eSafety vía ABC, 6 de diciembre de 2026.")
    guardar(fig, "politicas-resultados.png")


def tamanos_de_efecto() -> None:
    filas = leer("tamanos-de-efecto.csv")
    fig, ax = figura("Qué funciona, y cuánto",
                     "Tamaño de efecto estandarizado (d o g). 0,2 pequeño · 0,5 mediano · 0,8 grande",
                     alto=4.6)
    nombres = [partir(f["intervencion"], 36) for f in filas]
    valores = [float(f["efecto"]) for f in filas]
    ax.barh(nombres, valores, height=0.55, color=SERIE_1)
    for n, v, f in zip(nombres, valores, filas):
        ax.text(v + 0.012, n, f"{f['medida']} = {numero(v, 2)}", va="center", fontsize=10.5)
    for referencia in (0.2, 0.5, 0.8):
        ax.axvline(referencia, color=TINTA_2, linewidth=0.8, linestyle=(0, (3, 3)))
    ax.invert_yaxis()
    ax.set_xlim(0, 0.9)
    ax.set_xticks([0, 0.2, 0.4, 0.6, 0.8])
    ax.set_xticklabels([numero(t, 1) for t in [0, 0.2, 0.4, 0.6, 0.8]])
    pie(fig, "Fuentes: Gollwitzer y Sheeran 2006; Rozental y otros 2018; Adesope y otros 2017; "
             "Brunmair y Richter 2019; May, Malouff y Meynadier 2025.\n"
             "Los estudios miden resultados distintos: sirve para ver el orden de magnitud, no para un ranking exacto.")
    guardar(fig, "tamanos-de-efecto.png")


def main() -> None:
    print("Gráficos:")
    distraccion_en_clases()
    horas_en_redes()
    video_corto()
    trampa_colectiva()
    sueno()
    uso_problematico()
    politicas()
    tamanos_de_efecto()


if __name__ == "__main__":
    main()

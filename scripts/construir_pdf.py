#!/usr/bin/env python3
"""Construye el PDF imprimible del informe: dist/desenganche.pdf.

Requisitos: pandoc 3.1 o superior y el paquete de Python `typst`
(pip install typst). Las fuentes Inter se usan si están instaladas;
si no, typst usa sus fuentes incluidas. Los gráficos se toman de
docs/graficos (genéralos antes con scripts/graficos.py si cambiaste datos).

Uso: python3 scripts/construir_pdf.py
"""
from __future__ import annotations

import re
import shutil
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SECCIONES = sorted((RAIZ / "informe").glob("[0-9][0-9]-*.md"))
FINALES = ["mitos.md", "metodo.md", "fuentes.md"]


def version() -> str:
    """Lee la versión más reciente del CHANGELOG."""
    changelog = RAIZ / "CHANGELOG.md"
    if changelog.exists():
        hallado = re.search(r"^## \[(\d+\.\d+\.\d+)\]", changelog.read_text("utf-8"), re.M)
        if hallado:
            return hallado.group(1)
    return "sin publicar"


def a_typst(archivos: list[Path]) -> str:
    partes = []
    for archivo in archivos:
        resultado = subprocess.run(
            [
                "pandoc", str(archivo),
                "-f", "gfm", "-t", "typst",
                "--lua-filter", str(RAIZ / "pdf" / "enlaces.lua"),
            ],
            check=True, capture_output=True, text=True,
        )
        # Quita las líneas "→ Sigue con ..." que solo sirven en GitHub.
        cuerpo = "\n".join(
            linea for linea in resultado.stdout.splitlines()
            if not linea.startswith("→ Sigue con")
        )
        # Las imágenes se enlazan como ../docs/...; en el PDF la raíz es el repositorio.
        cuerpo = cuerpo.replace('image("../docs/', 'image("/docs/')
        # Tablas a todo el ancho.
        cuerpo = re.sub(r"columns: (\d+),", r"columns: (1fr,) * \1,", cuerpo)
        partes.append(cuerpo)
    return "\n\n".join(partes)


def main() -> int:
    if shutil.which("pandoc") is None:
        print("Falta pandoc: https://pandoc.org/installing.html", file=sys.stderr)
        return 1
    try:
        import typst
    except ImportError:
        print("Falta el paquete typst: pip install typst", file=sys.stderr)
        return 1

    archivos = SECCIONES + [RAIZ / "informe" / nombre for nombre in FINALES]
    cuerpo = a_typst(archivos)
    plantilla = (RAIZ / "pdf" / "desenganche.typ").read_text("utf-8")
    # El cuerpo se pega en la plantilla (no con #include) para que vea
    # las funciones blockquote y horizontalrule definidas ahí.
    documento = plantilla.replace("VERSION", version())
    documento = documento.replace('#include "cuerpo.typ"', cuerpo)
    salida = RAIZ / "dist" / "desenganche.pdf"
    salida.parent.mkdir(exist_ok=True)
    temporal = RAIZ / "dist" / "desenganche.typ"
    temporal.write_text(documento, "utf-8")
    try:
        typst.compile(str(temporal), output=str(salida), root=str(RAIZ))
    finally:
        temporal.unlink(missing_ok=True)
    print(f"PDF listo: {salida.relative_to(RAIZ)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

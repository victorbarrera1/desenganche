// Plantilla del PDF imprimible de Desenganche.
// scripts/construir_pdf.py genera el cuerpo con pandoc y lo pega en la última línea.

#let tinta = rgb("#141414")
#let acento = rgb("#f47230")
#let azul = rgb("#257de0")
#let gris = rgb("#6b6b6b")
#let fondo-cita = rgb("#f4f1ec")

#set document(title: "Desenganche", author: "Víctor Barrera")
#set text(lang: "es", font: ("Libertinus Serif", "New Computer Modern"), size: 10.5pt, fill: tinta)
#set par(justify: true, leading: 0.68em)
#set page(
  paper: "a4",
  margin: (x: 2.2cm, top: 2.2cm, bottom: 2.4cm),
  footer: context {
    let n = counter(page).get().first()
    if n > 1 [
      #set text(font: ("Inter", "New Computer Modern"), size: 8pt, fill: gris)
      Desenganche #h(1fr) #n
    ]
  },
)

#show heading: set text(font: ("Inter", "New Computer Modern"), weight: "bold")
#show heading.where(level: 1): it => {
  pagebreak(weak: true)
  v(1.2cm)
  block(text(size: 20pt, it.body))
  v(-0.3cm)
  line(length: 2.5cm, stroke: 2.5pt + acento)
  v(0.4cm)
}
#show heading.where(level: 2): set text(size: 13.5pt)
#show heading.where(level: 3): set text(size: 11.5pt)
#show link: it => text(fill: azul, it)
// Las etiquetas `MITO`, `MATIZ`, etc. se ven como píldoras.
#show raw.where(block: false): it => box(
  fill: acento, inset: (x: 4pt, y: 2pt), outset: (y: 1pt), radius: 3pt,
  text(font: ("Inter", "New Computer Modern"), size: 7.5pt, weight: "bold", fill: white, it.text),
)
#set table(stroke: 0.5pt + rgb("#cfcfcf"))
#show table: set text(size: 8.5pt)
#show table: set par(justify: false)
#show image: it => align(center, block(width: 100%, it))

// Funciones que usa la salida typst de pandoc.
#let blockquote(body) = block(
  width: 100%, inset: (left: 12pt, y: 6pt), stroke: (left: 3pt + acento),
  text(style: "italic", size: 11pt, body),
)
#let horizontalrule = v(0.2cm)

// Portada
#page(margin: 2.5cm, footer: none)[
  #v(4.5cm)
  #text(font: ("Inter", "New Computer Modern"), size: 46pt, weight: "black")[Desenganche]
  #v(-0.6cm)
  #line(length: 4cm, stroke: 4pt + acento)
  #v(0.6cm)
  #text(font: ("Inter", "New Computer Modern"), size: 16pt)[
    Doomscrolling, dopamina y procrastinación\
    en estudiantes: lo que dice la evidencia
  ]
  #v(1fr)
  #text(size: 10pt, fill: gris)[
    Un informe con cada cifra enlazada a su fuente, los mitos marcados,\
    datos de Chile y dónde pedir ayuda.
  ]
  #v(0.6cm)
  #text(font: ("Inter", "New Computer Modern"), size: 9pt, fill: gris)[
    Víctor Barrera · versión VERSION · CC BY 4.0
  ]
]

#outline(title: [Contenido], depth: 1, indent: auto)

#include "cuerpo.typ"

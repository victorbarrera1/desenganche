# Datos de los gráficos

Cada gráfico del informe sale de uno de estos archivos CSV. Cada fila trae su fuente y el enlace donde se puede revisar la cifra. Los gráficos se regeneran con `python3 scripts/graficos.py`.

| Archivo | Gráfico | Qué contiene |
|---|---|---|
| `distraccion-en-clases.csv` | `docs/graficos/distraccion-en-clases.png` | % de estudiantes de 15 años que se distrae con dispositivos en clases de matemáticas, Chile y OCDE (PISA 2022) |
| `horas-en-redes.csv` | `docs/graficos/horas-en-redes.png` | Horas semanales en redes a los 15 años, Chile y OCDE. Cifra de prensa que cita a la OCDE |
| `video-corto-correlaciones.csv` | `docs/graficos/video-corto-correlaciones.png` | Correlaciones del meta-análisis de video corto (Psychological Bulletin 2025) |
| `trampa-colectiva.csv` | `docs/graficos/trampa-colectiva.png` | Disposición a aceptar y a pagar por dejar TikTok (Bursztyn y otros) |
| `sueno-universitarios.csv` | `docs/graficos/sueno-universitarios.png` | Sueño recomendado y sueño medido en universitarios de primer año |
| `uso-problematico-europa.csv` | `docs/graficos/uso-problematico-europa.png` | Uso problemático de redes en adolescentes europeos, 2018 y 2022 (OMS Europa) |
| `politicas-resultados.csv` | `docs/graficos/politicas-resultados.png` | Uso antes y después de prohibiciones en EE. UU. y Australia |
| `tamanos-de-efecto.csv` | `docs/graficos/tamanos-de-efecto.png` | Tamaños de efecto de intervenciones para estudiar y procrastinar menos |

Los valores son los que publica cada fuente, sin recalcular. Si una fuente corrige una cifra, cambia el CSV, vuelve a correr el script y anota el cambio en el `CHANGELOG.md`.

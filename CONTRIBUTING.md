# Cómo contribuir

Gracias por querer mejorar Desenganche. Este informe vive de que sea **correcto y fácil de leer**, así que toda contribución pasa por esos dos filtros.

## Qué tipo de aportes buscamos

- **Correcciones de evidencia:** una cifra mal citada, un estudio que no dice lo que el informe dice, o uno más nuevo que cambia la conclusión.
- **Datos de Chile:** estudios representativos sobre uso de redes, sueño o rendimiento en estudiantes chilenos. Hoy casi no hay.
- **Claridad:** frases confusas, tablas difíciles de leer, gráficos que se pueden mejorar.
- **Traducciones**, empezando por inglés.

Lo que no entra: contenido promocional, enlaces de afiliados, consejos médicos personalizados o afirmaciones sin fuente.

## Estándar de evidencia

1. Toda cifra va con su fuente enlazada al lado, en la misma frase o tabla.
2. Prioridad: revisiones sistemáticas y meta-análisis, luego ensayos aleatorizados, luego estudios observacionales, y al final encuestas, informes y prensa.
3. Enlaza al DOI, a la revista o al organismo. Si solo pudiste leer un resumen o una nota de prensa, dilo ("vía", "según").
4. Di cuánto pesa el estudio: muestra, si tiene grupo control, si es transversal, de qué país viene.
5. Asociación no es causa. Si el estudio es correlacional, el texto tiene que decirlo.
6. Si algo es un mito, márcalo con la etiqueta que corresponde y súmalo a [informe/mitos.md](informe/mitos.md).

## Gráficos

Los gráficos salen de `datos/*.csv` y se generan con `python3 scripts/graficos.py`. Para cambiar una cifra, cambia el CSV (con su fuente y enlace), no la imagen. No agregues imágenes con derechos de autor: todo lo visual del repositorio está hecho por los scripts.

## Estilo de escritura

- Español neutro, tuteo.
- Frases cortas. Un párrafo, una idea.
- Primero la conclusión, después el detalle.
- Cifras con coma decimal (0,28) y punto de miles (1.491).

## Flujo de ramas

Usamos git flow:

- `main`: versiones publicadas. Cada versión tiene su tag (`v0.1.0`).
- `develop`: la próxima versión.
- `feature/<tema>`: una rama por cambio, creada desde `develop` y unida con `git merge --no-ff`.
- `release/<versión>`: preparación de una versión (CHANGELOG), unida a `main` y a `develop`.

Si contribuyes con un fork, abre tu pull request contra `develop`.

## Mensajes de commit

Formato `tipo(ámbito): descripción`, en español y en presente:

```
fix(sueno): corrige el tamaño de la muestra de Creswell
docs(paises): agrega la evaluación de la ley chilena
feat(graficos): agrega gráfico de sueño por país
ci(enlaces): ignora enlaces que bloquean bots
```

Tipos: `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `ci`, `chore`. Un commit, un tema.

## Antes de abrir el pull request

- [ ] Cada cifra nueva tiene su fuente enlazada.
- [ ] Si cambiaste datos, regeneraste los gráficos: `python3 scripts/graficos.py`.
- [ ] El PDF se construye sin errores: `python3 scripts/construir_pdf.py`.
- [ ] Agregaste una línea en la sección "Sin publicar" del `CHANGELOG.md`.

## Licencia de los aportes

Al contribuir aceptas que tu aporte se publique bajo las mismas licencias del proyecto: [CC BY 4.0](LICENSE) para texto, datos y gráficos, y [MIT](LICENSE-CODIGO) para los scripts.

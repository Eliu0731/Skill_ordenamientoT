# Fuentes de República Dominicana: índice y manejo

Esta carpeta contiene el **texto completo extraído de los 8 PDF** de `E:\Plan de Ordenamiento Territorial` (agosto y septiembre de 2025, con un PDF de febrero de 2026 según fechas de archivo). Sirve para consultar el detalle, las cifras y la redacción original. Los resúmenes interpretativos están en `10-rd-marco-legal-institucional.md` a `14-rd-usos-suelo-agropecuario.md`.

## Tabla de fuentes

| Archivo de texto | PDF original | Páginas | Contenido | Uso principal |
|---|---|---:|---|---|
| `pnot-2024-2054-estructura-consultas.txt` | `2025.02.15 Estructura PNOT - Consultas.pdf` | 167 | PNOT 2024-2054, propuesta inicial para consulta (estructura, diagnóstico, escenarios, zonificación, políticas). | Diagnóstico nacional, políticas y lineamientos; citar estado de consulta. |
| `pnot-indice-comentado-2024-2054.txt` | `PNOT_Indice Comentado (1).pdf` | 7 | Índice comentado y estructura recomendada de 10 partes del PNOT. | Diseño de contenido del PNOT; no es el plan aprobado. |
| `pnot-nota-conceptual-2023.txt` | `NC_PNOT - 2do Borrador 07072023.pdf` | 6 | Nota conceptual del PNOT: contexto, problemas, alcance, ruta. | Antecedentes y justificación; propuestas de estructura. |
| `pnot-toc-consultas.txt` | marcadores del PNOT | — | Índice de 388 marcadores del PDF, con nivel, título y página. | Navegación rápida al texto. |
| `guia-pmot-2023.txt` | `Guia-Metodologica-para-la-Formulacion-del-PMOT (1).pdf` | 64 | Guía didáctica para instrumentos de ordenamiento territorial municipal, tercera versión (MEPyD/VIOTDR, posterior a Ley 368-22). | Metodología vigente, niveles, instrumentos, ordenanza, implementación. |
| `guia-pmot-2016.txt` | `Guia Final.pdf` | 104 | Guía metodológica para el PMOT (PNUD/DGODT, enero 2016). | Herramientas 1-15, 7 etapas, variables y formatos de taller. |
| `ley-368-22.txt` | `Ley.pdf` | 45 | Ley núm. 368-22 de Ordenamiento Territorial, Uso de Suelo y Asentamientos Humanos (G.O. 11092, 22/12/2022). | Marco legal, artículos, competencias, plazos, régimen de uso. |
| `ley-368-22-indice-articulos.txt` | — | — | Lista de artículos/capítulos con página del texto extraído. | Localizar artículos. |
| `codigos-mapas-herramienta5.txt` | `Codigos Mapas.pdf` | 3 | Herramienta 5: 21 códigos de información; Herramienta 6: mapas base. | Catálogo de información y mapas base del PMOT. |
| `usos-suelo-agropecuario-rd.txt` | `Usos de suelo agropecuario.pdf` | 2 | Clasificación de cultivos dominicanos en las 6 categorías del art. 49 de la Ley 368-22. | Apoyo para mapas y categorías agropecuarias; verificar con Agricultura/MMARN. |

## Cómo leer los extractos

- Cada archivo comienza con `FUENTE: ...`, `PAGINAS: ...` y luego tiene marcadores `===== PAGINA N =====`. **N = página del PDF**, no necesariamente la página impresa.
- En la **Ley 368-22**, la página impresa es aproximadamente **PDF + 2** (el PDF empieza en la página impresa 3). En la **guía 2016**, la impresa y la del PDF coinciden desde la portada. En el **PNOT**, la paginación impresa y la del PDF coinciden (portada incluida). Si citas, usa el artículo o la sección y, si ayuda, el número de página del PDF.
- Los textos se extrajeron con PyMuPDF (`get_text(sort=True)`). Son legibles en general, pero **las tablas complejas, figuras y ecuaciones pueden aparecer desordenadas o garbled** (p. ej. la tabla de niveles PMOT en las pp. 28-29 de la guía 2023). Para esas tablas se incluyeron imágenes legibles en `../assets/` y transcripciones en las referencias.
- No se incluyó el PDF original; sí el texto completo. El original está en `E:\Plan de Ordenamiento Territorial` (si la unidad está disponible) y se puede volver a renderizar.

## Búsqueda

Desde la raíz de la skill:

```bash
python scripts/buscar_rd.py "palabra o frase"
python scripts/buscar_rd.py "artículo 21" --doc ley
python scripts/buscar_rd.py "Mapa 2" --doc pnot --max 10
python scripts/buscar_rd.py "nivel básico" --doc guia2023
```

El script imprime documento, página y un fragmento de contexto. Es una ayuda; para lectura completa usa `read` o `grep` sobre los archivos.

## Advertencias de vigencia

1. **Ley 368-22**: vigente desde 2022. Su reglamento, normas subsidiarias y reglamentos sectoriales pueden haber cambiado; verifica las versiones publicadas.
2. **PNOT 2024-2054**: propuesta inicial para consulta (documento de 2025 y nota conceptual de 2023). **No es todavía un plan aprobado por ley**. La versión final puede cambiar.
3. **Guía PMOT 2023**: tercera versión, posterior a la Ley 368-22; la guía 2016 es anterior. Si difieren, prevalece la ley. La tabla de niveles de la guía 2023 es orientativa.
4. **Cifras**: el PNOT contiene proyecciones y escenarios. No las presentes como datos observados; cita la fuente, el año y distingue escenario tendencial de escenario a concertar.
5. **Fuentes institucionales**: los nombres de instituciones en la guía 2016 (MARENA, DIARENA, INDHRI, ONAMET, CNCC, CODOPESCA, etc.) pueden estar desactualizados. Verifica el organismo actual (MMARN, INDRHI, IGN, ONE, etc.).

## Otros recursos

- `../assets/pnot-mapa1-bienestar.png`, `pnot-mapa2-conservacion.png`, `pnot-mapa3-competitividad.png`: imágenes de los mapas 1-3 del PNOT.
- `../assets/pmot-niveles-p28.png`, `pmot-niveles-p29.png`: tabla de niveles del PMOT de la guía 2023 (páginas 28-29, rotadas para lectura).
- `../10-rd-marco-legal-institucional.md`: síntesis legal.
- `../11-rd-guia-pmot.md`: síntesis de las guías y del PMOT.
- `../12-rd-pnot-2024-2054.md`: síntesis del PNOT.
- `../13-rd-codigos-mapas.md`: códigos y mapas base.
- `../14-rd-usos-suelo-agropecuario.md`: uso agropecuario.

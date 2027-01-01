# Fuente, alcance y uso de esta skill

## Obra base

**Gómez Orea, Domingo; Gómez Villarino, Alejandro (2013).** *Ordenación Territorial*. 3.ª edición. Madrid: Ediciones Mundi-Prensa. (La serie de la que forma parte comenzó en 1975 con *El Medio Físico y la Planificación*; con el título actual se publicó por primera vez en 2002, con ediciones en 2002, 2008 y 2013. Los autores se refieren a esta edición de 2013 como "en rigor la novena del libro".)

El archivo aportado por el usuario es un PDF escaneado con capa de texto (452 páginas). Se extrajo su texto para esta skill, pero no se incrusta el libro completo ni reproducciones extensas. Las referencias a figuras y epígrafes son citas de la obra.

### Cobertura real del PDF aportado

El PDF contiene los capítulos I a VI hasta el epígrafe **6.2.3 (Intervenciones típicas sobre el medio físico)** y finaliza en la página impresa **463**. El índice anuncia además:

- 7. Gestión territorial (pp. 463-478);
- 8. Evaluación Ambiental Estratégica (pp. 478-504);
- Apéndice: PDOT del cantón Cuenca, Ecuador (pp. 505-534);
- Bibliografía (p. 535 y siguientes).

Esas partes **no están en el archivo**. En esta skill:

- Los capítulos I-V y VI (hasta la regulación y el programa) se apoyan directamente en el texto disponible.
- Las secciones de **gestión, EAE y seguimiento** se completan con práctica estándar de planificación y evaluación ambiental estratégica, y se señala que son una ampliación, no una transcripción del libro.
- El **apéndice de Cuenca** no se usa; se menciona solo como caso anunciado.

Si el usuario necesita rigor filológico o jurídico sobre el libro completo, hay que conseguir las páginas faltantes de una edición completa.

## Documentación dominicana incorporada (2026)

Por encargo del usuario se añadió la documentación de `E:\Plan de Ordenamiento Territorial` (8 PDF; ~42,6 MB). El texto completo extraído está en `references/fuentes-rd/` y los resúmenes en las referencias `10` a `14`:

| Documento | Estado / uso | Referencia |
|---|---|---|
| **Ley núm. 368-22** de OT, Uso de Suelo y Asentamientos Humanos (45 pp.) | Vigente; G.O. 11092 del 22/12/2022 | `10-rd-marco-legal-institucional.md` |
| **Guía didáctica para la formulación de instrumentos de OT municipal** (MEPyD/VIOTDR, tercera versión, 64 pp.) | Posterior a la Ley 368-22; guía principal | `11-rd-guia-pmot.md` |
| **Guía metodológica para el PMOT** (PNUD/DGODT, enero 2016, 104 pp.) | Versión anterior; conserva la caja de herramientas 1-15 | `11-rd-guia-pmot.md` |
| **PNOT 2024-2054 — Estructura PNOT - Consultas** (167 pp.) | **Propuesta inicial para consulta** (2025-02-15); no aprobada | `12-rd-pnot-2024-2054.md` |
| **PNOT — Índice comentado** (7 pp.) | Estructura recomendada de 10 partes | `12-rd-pnot-2024-2054.md` |
| **Nota conceptual del PNOT** (2.º borrador, 07/07/2023, 6 pp.) | Antecedentes y justificación | `12-rd-pnot-2024-2054.md` |
| **Códigos Mapas** (3 pp.) | Herramientas 5 y 6 de la guía 2016: 21 códigos y mapas base | `13-rd-codigos-mapas.md` |
| **Usos del suelo agropecuario** (2 pp.) | Clasificación de cultivos dominicanos; documento de apoyo | `14-rd-usos-suelo-agropecuario.md` |

Además se incluyen `references/fuentes-rd/INDICE-FUENTES.md`, `references/fuentes-rd/manifest.json`, los índices de la Ley y del PNOT, y las imágenes de los mapas 1-3 del PNOT y de la tabla de niveles del PMOT.

**No confundas estados**: la Ley 368-22 es la norma vigente; el PNOT 2024-2054 es un documento de consulta; la guía 2023 es la versión metodológica actualizada; la guía 2016 y las herramientas asociadas son apoyo histórico. Verifica reglamento, versiones y publicación oficial antes de citar como definitivo.

## Fuentes de datos públicos (2027)

En la versión 1.1.0 se incorporó la subskill `fuentes-datos-publicos`, procedente de
<https://github.com/Eliu0731/Skill_datosgeo_rd>, como catálogo de direcciones y reglas para
localizar datos geoespaciales y estadísticos de República Dominicana y del mundo. Vive en
`references/fuentes-datos-publicos/` y se presenta en la referencia
`15-fuentes-datos-publicos.md`.

No contiene los datos ni sustituye a los servicios originales: las direcciones se
comprobaron el 1/1/2027 y pueden cambiar. No confundas `references/fuentes-rd/` (corpus de
textos legales y de planificación) con `references/fuentes-datos-publicos/` (dónde
encontrar capas, cifras y servicios). Para un producto cartográfico, registra siempre
institución, producto, fecha de consulta, licencia, CRS y escala de la fuente.

## Arbolado urbano y zonas urbanas (2027)

En la versión 1.2.0 se incorporó el papel técnico de Martínez Gaitán, Óscar (2027).
*¿Dónde plantar el próximo árbol? Modelos multicriterio de decisión urbana*. LAM OS®
Technical Papers 005, v1.0, enero de 2027, LAMOSTP-005-2027. El PDF y el texto extraído se
guardan en `references/fuentes-urbanas/`; la síntesis está en
`references/16-arbolado-urbano-y-zonas-urbanas.md`.

Es una **propuesta metodológica**, no un estándar oficial ni una norma municipal. Separa
necesidad, factibilidad y presupuesto; usa restricciones no compensables antes del índice
multicriterio D/E/V/F. Sus pesos, umbrales, costes y puntuaciones son **ilustrativos**; no
reporta una campaña experimental ni validaciones de VISAR®/LAM OS®. La Orden TMA/851/2021
y el Reglamento (UE) 2024/1991, art. 8, son normativa española/europea: adáptalos a la
jurisdicción. Los derechos del documento pertenecen a su autor; ver
`references/fuentes-urbanas/ORIGEN.md`.

## Qué aporta el libro (y qué no)

**Sí aporta:**

- Una teoría del sistema territorial y del modelo territorial (cap. I).
- Una metodología genérica de formulación de planes, con fases, equipo, participación y contenidos (cap. III).
- Un método detallado de diagnóstico del medio físico: unidades de integración, valoración, fragilidad, riesgos, paisaje y **capacidad de acogida** (cap. IV, §3).
- Modelos para determinar la capacidad de acogida (empírico, impacto/aptitud al inicio, superposición, GIS y MAUSAR) y detección de conflictos (cap. IV, §3.10-3.15).
- Diagnóstico de población y actividades, asentamientos, canales de relación, marco legal e institucional, y diagnóstico integrado (cap. IV, §4-7).
- Indicadores PER/APEIR, DAFO, prospectiva y escenarios (cap. V).
- Planificación: imagen objetivo, categorías de ordenación, asentamientos, canales, evaluación multicriterio, normativa, programa (cap. VI).
- Riqueza de criterios y ejemplos para cartografía temática y de planificación.

**No es:**

- Un manual de software SIG ni de sintaxis de QGIS/ArcGIS.
- Un recetario legal aplicable fuera de España; la legislación citada es española y de su momento (2013).
- Un estándar de simbología, metadatos o diseño editorial; para eso esta skill se apoya en práctica cartográfica estándar y en las skills de cartografía disponibles.

## Niveles y escalas (según el libro)

El libro propone los siguientes niveles típicos de trabajo (cap. III, §2.4, al tratar la escala de trabajo):

| Nivel | Escala característica |
|---|---|
| Estatal | 1:1.000.000 a 1:100.000 |
| Regional / autonómico | 1:100.000 a 1:50.000 |
| Subregional / comarcal / supramunicipal | 1:50.000 a 1:10.000; la más característica, 1:25.000 |
| Local | 1:25.000 a 1:5.000; la más característica, 1:10.000 |
| Particular | 1:5.000 a 1:1.000 |
| Por debajo | Se entra en el nivel de proyecto |

En el cap. I, §1.4 el libro también usa una tabla más simple: supranacional (1:1.000.000 o superior), nacional (1:500.000-1:1.000.000), regional (1:50.000-1:100.000), subregional/comarcal (1:25.000), local/municipal (1:25.000-1:10.000 o mayor) y particular (1:5.000 o mayor). Ambas son coherentes si se interpreta "superior" como escala más pequeña; cuando la entidad exija una escala, manda la norma o el pliego.

## Cómo citar en los productos

- Libro: (Gómez Orea y Gómez Villarino, 2013, cap. IV, §3.13, fig. IV.34).
- Norma: país, norma, artículo, fecha de consulta.
- Datos: fuente, fecha, escala y CRS.
- Distingue en la memoria entre "método del libro" y "criterio operativo añadido". Esta skill marca las ampliaciones con notas como **[ampliación]**.

## Advertencia sobre datos y OCR

El texto extraído del PDF sirvió para localizar conceptos y figuras, pero puede contener errores de OCR en signos, tildes, números, tablas y unidades. **No cites cifras concretas del libro sin verificarlas contra la página escaneada o la edición impresa.** Las figuras y tablas del libro no se reproducen; se describen conceptualmente.

Para la documentación dominicana se usó **PyMuPDF** (`get_text(sort=True)`) sobre los PDF originales; los archivos de `references/fuentes-rd/` conservan los marcadores `===== PAGINA N =====` (página del PDF). La extracción es legible en general, pero **tablas complejas, figuras y ecuaciones pueden estar desordenadas**; cuando es así, se incluyen transcripciones o imágenes legibles en `references/assets/`. Las cifras del PNOT son en gran parte proyecciones y escenarios: cítalas con su condición y página; no las presentes como observaciones ni como plan aprobado.

## Principio rector de uso

1. Primero se entiende el sistema territorial y el encargo.
2. Después se construye el diagnóstico con evidencia.
3. Después se decide y se propone.
4. Solo entonces se cartografía la propuesta con códigos y leyendas estables.
5. La cartografía no sustituye el análisis ni la concertación; los hace operativos.

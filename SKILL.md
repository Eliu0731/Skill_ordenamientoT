---
name: ordenamiento-territorial
description: "Guía integral de ordenamiento territorial basada en Gómez Orea y Gómez Villarino (2013), ampliada con República Dominicana (Ley 368-22, PNOT 2024-2054 y guía PMOT): diagnóstico, unidades de integración, capacidad de acogida, conflictos, escenarios, modelo territorial, zonificación, normativa, EAE y gestión. Con énfasis en cartografía especializada: catálogo de mapas, escalas, CRS, simbología, matrices, layout, QA y trazabilidad. Incluye fuentes de datos públicos y arbolado urbano."
keywords: ordenamiento territorial, planificación territorial, POT, PDOT, POU, ordenación del territorio, cartografía temática, SIG, capacidad de acogida, unidades de integración, zonificación, uso del suelo, conflictos territoriales, escenarios, EAE, normativa, atlas de mapas, República Dominicana, Ley 368-22, PNOT, PMOT, IDSU, PMOT General, PMOT Básico, PMOT Mínimo, códigos AMB SE ESP, uso agropecuario, fuentes de datos, datos abiertos, IDERD, ONE, SIGEO RD, DATAGUA, OpenStreetMap, geoBoundaries, Copernicus, arbolado urbano, arboricultura urbana, infraestructura verde, sombra urbana, priorización multicriterio, LAM OS, VISAR
license: MIT
---

# Ordenamiento territorial y cartografía especializada

Esta skill operacionaliza el método de **Domingo Gómez Orea y Alejandro Gómez Villarino**, *Ordenación Territorial* (3.ª ed., 2013), para diagnosticar, planificar, cartografiar y gestionar un territorio. Está pensada para planes de distinto nivel (nacional, regional, subregional/comarcal, municipal o local) y para productos cartográficos de diagnóstico, propuesta, normativa y seguimiento.

> El libro base es de 2013 y su marco legal es español (UE, Estado, comunidades autónomas) con ejemplos latinoamericanos. **No importes sus categorías jurídicas ni sus recetas legales**: identifica primero el país, la norma aplicable y el instrumento de plan vigente. El método sí es transferible; el derecho, no.

## Cuándo activarla

- Plan de ordenamiento territorial (POT), plan de desarrollo y ordenamiento territorial (PDOT), plan de ordenación urbana/rural (POU), directrices, plan subregional/comarcal, plan de cuenca, plan sectorial con incidencia territorial.
- Diagnóstico territorial, modelo territorial actual, sistema de asentamientos, canales de relación, conflictos, riesgos, paisaje o diagnóstico integrado.
- **Cartografía especializada**: catálogo y serie de mapas, mapa de unidades de integración, capacidad de acogida, conflictos, escenarios, modelo objetivo, categorías de ordenación, mapas normativos, atlas, mapas para EAE o para participación.
- **Búsqueda de datos**: localizar límites, censo, suelos, agua, riesgo, imágenes, infraestructura y estadísticas para un diagnóstico o un mapa; ver `references/15-fuentes-datos-publicos.md`.
- **Zonas urbanas y arbolado**: sombra, infraestructura verde, priorización de plantaciones y evaluación multicriterio de emplazamientos; ver `references/16-arbolado-urbano-y-zonas-urbanas.md`.
- Evaluación de alternativas, escenarios, indicadores, DAFO, AHP/ELECTRE, programa de intervención, seguimiento.
- Revisión, auditoría o corrección de un plan o de una serie cartográfica existente.
- **República Dominicana**: Ley 368-22, PNOT/PRODT/PMOT, IDSU, planes especiales, zonificación de usos preferentes, códigos AMB/SE/ESP, mapas base, uso agropecuario; ver la sección siguiente.

## Si el encargo es en República Dominicana

Lee primero las referencias `10` a `14` y, para detalles, consulta el corpus en `references/fuentes-rd/` (textos completos de la Ley 368-22, guía PMOT 2023, guía 2016, PNOT 2024-2054, códigos de mapas y usos agropecuarios). Puntos que no debes pasar por alto:

- **Marco legal**: Ley 368-22 (G.O. 11092 del 22/12/2022), Constitución, Ley 1-12, Ley 345-22, Ley 64-00, Ley 147-02 y legislación municipal/sectorial. Instrumentos: **PNOT** (nacional, 30 años, revisión cada 10), **PRODT** (regional, 20 años), **PMOT** (municipal, 10 años, revisión cada 6), **Planes Especiales de Impacto Supramunicipal** e **IDSU** transitorio. Sigue `10-rd-marco-legal-institucional.md`.
- **PNOT 2024-2054**: el documento aportado es una **propuesta inicial para consulta**; no es ley aprobada. No lo presentes como norma vigente. Sus mapas 1-3 son **zonificación de políticas nacionales**, no zonificación municipal. Ver `12-rd-pnot-2024-2054.md`.
- **PMOT/IDSU**: la guía vigente es la **2023 (tercera versión)**; la de 2016 aporta herramientas. El nivel (General, Básico, Mínimo) y el tipo de IDSU (Vinculado, Simple) condicionan los ítems de análisis (General 19+8; Básico 11+7; Mínimo 11+5) y el contenido. Ver `11-rd-guia-pmot.md`.
- **Cartografía**: usa los códigos **AMB-01…08, SE-01…05, ESP-01…08** y el listado de mapas base de la Herramienta 6, actualizando fuentes e instituciones. La clasificación legal es **urbano, urbanizable, no urbanizable** y la calificación **urbanizado, agropecuario, forestal, minero, costero-marino, servicios especiales, áreas protegidas**; "industrial" es un **tipo de uso urbanizado**, no una calificación separada. Ver `13-rd-codigos-mapas.md` y `14-rd-usos-suelo-agropecuario.md`.
- **EAE obligatoria** para los planes (Ley 368-22, art. 20.5); participación ciudadana en todas las etapas; validación técnica del MEPyD en PMOT e IDSU; registro en el SNIT.
- **Estructura de datos**: el SNIT/IGN/ONE/MEPyD son referencias institucionales; verifica límites oficiales y CRS. El PNOT usa WGS84/UTM 19N, pero no asumas que todas las fuentes están en el mismo datum/CRS.
- **Fuentes geoespaciales**: para límites oficiales (IDERD/ONE), censo, SIGEO RD, minería, parcelas, agua, riesgo, topografía, geología e imágenes, usa la subskill `references/fuentes-datos-publicos/SKILL.md` y el índice `references/15-fuentes-datos-publicos.md`. No confundas estas fuentes de datos con el corpus legal en `references/fuentes-rd/`.

## Fuentes de datos públicos

Antes de construir un diagnóstico o un mapa, localiza la fuente en
`references/15-fuentes-datos-publicos.md`. Esa referencia integra la subskill
`fuentes-datos-publicos` y enlaza sus cuatro archivos de detalle: República Dominicana,
mapa base y población, relieve/suelos/clima y satélite/naturaleza.

La subskill **no contiene los datos**: consulta el servicio en vivo, cita institución,
producto, licencia y fecha, y respeta captchas, controles de acceso y límites de uso. Un
servicio que responde no equivale a un dato descargado y validado. El estado de las
direcciones se comprobó el 1/1/2027 y puede cambiar; si una falla, usa la alternativa
documentada. Para datos oficiales de República Dominicana, IDERD u ONE tienen prioridad
sobre los límites globales.

## Zonas urbanas y arbolado urbano

Para decisiones de arbolado urbano —dónde plantar, cómo priorizar sombra y cómo evaluar
emplazamientos— usa `references/16-arbolado-urbano-y-zonas-urbanas.md`. La regla es
distinguir **necesidad** (dónde hacen falta beneficios), **factibilidad** (dónde puede
vivir un árbol) y **presupuesto** (qué cartera ejecutar). El mapa de necesidad no concede
permiso de plantación: primero se aplican restricciones no compensables y solo después se
calcula un índice multicriterio (D/E/V/F) con pesos explícitos y sensibilidad.

El documento base es una **propuesta metodológica** de Martínez Gaitán (2027): sus
pesos, umbrales y costes son ilustrativos, no una calibración universal, y la conexión con
VISAR®/LAM OS® no está presentada como resultados empíricos. La Orden TMA/851/2021 y el
Reglamento (UE) 2024/1991 art. 8 son normativa española/europea; en República Dominicana u
otro país se adaptan a la normativa local. La sombra se mide sobre el uso real, no por
número de árboles plantados.

## La distinción que gobierna todo

| Producto | Qué es | Qué NO es | Dónde se construye |
|---|---|---|---|
| **Diagnóstico del medio físico** | "Lectura" del territorio: unidades de integración, valor, riesgos, **capacidad de acogida** | La propuesta final de uso del suelo | `references/03-diagnostico-territorial.md`, `references/05-capacidad-acogida-y-conflictos.md` |
| **Modelo territorial objetivo** | Imagen simplificada del sistema territorial futuro: medio físico, asentamientos, canales y otros elementos | Un mosaico de categorías sin justificación | `references/06-modelo-territorial-zonificacion-normativa.md` |
| **Categorías de ordenación y zonificación** | Propuesta política/técnica que asigna usos primarios y niveles de uso a unidades territoriales | Una transcripción automática de la capacidad de acogida | `references/06-modelo-territorial-zonificacion-normativa.md` |
| **Normativa reguladora** | Texto y matriz de usos propiciados, autorizables, condicionados y prohibidos | El mapa de categorías por sí solo | `references/06-modelo-territorial-zonificacion-normativa.md` |
| **Gestión y seguimiento** | Ente, sistema, indicadores, presupuesto, evaluación ex post | Un anexo administrativo sin geografía | `references/07-prospectiva-evaluacion-gestion.md` |

**Regla de oro:** la capacidad de acogida es un **diagnóstico**, no una propuesta. Si el plan se aparta de ella por oportunidad, coste, política, derechos adquiridos o estrategia, debe decirlo y justificarlo; el conflicto se documenta y se cartografía, no se oculta.

## Flujo maestro

1. **Encuadre** — país y jurisdicción; tipo de plan y norma aplicable; ámbito; horizonte temporal; escala de trabajo; equipo; producto esperado; datos disponibles; formato de salida (memoria, GeoPackage, QGIS, ArcGIS, PDF, web). Lee `references/02-proceso-y-metodologia.md`.
2. **Prediagnóstico y diagnóstico sectorial** — medio físico, población y actividades, asentamientos, canales de relación, marco legal e institucional. Filtra validez, homogeneiza escalas y traduce a indicadores. Lee `references/03-diagnostico-territorial.md`.
3. **Diagnóstico integrado** — modelo territorial actual, problemas, riesgos, potencialidades, instrumentos disponibles, capacidad de intervención; árbol de problemas; DAFO. Añade indicadores PER/APEIR y genera la síntesis cartográfica. Lee `references/07-prospectiva-evaluacion-gestion.md` y `references/04-cartografia-territorial.md`.
4. **Capacidad de acogida y conflictos** — elige el modelo (empírico, impacto/aptitud, superposición, GIS, MAUSAR); construye las matrices; cartografía por actividad, síntesis y matriz-leyenda; detecta conflictos con el uso actual, la clasificación urbanística, las previsiones sectoriales y las tendencias. Lee `references/05-capacidad-acogida-y-conflictos.md`.
5. **Prospectiva y objetivos** — PER/APEIR, DAFO, escenarios tendencial / óptimo / concertación, árbol de objetivos. Lee `references/07-prospectiva-evaluacion-gestion.md`.
6. **Planificación** — imagen objetivo; categorías de ordenación; asentamientos; canales; medidas de regulación, intervención y gestión; normativa general y particular; programa; evaluación multicriterio; EAE. Lee `references/06-modelo-territorial-zonificacion-normativa.md`.
7. **Serie cartográfica** — diseña el catálogo, asegura coherencia de escalas, CRS, paleta, leyendas y plantillas; produce y revisa. Lee `references/04-cartografia-territorial.md` y usa `templates/`.
8. **Gestión** — ente gestor, sistema de gestión, indicadores, seguimiento, evaluación ex post, presupuesto. Lee `references/07-prospectiva-evaluacion-gestion.md`.
9. **QA y entrega** — aplica `templates/checklist-qa-cartografia.md`, verifica topología, áreas, códigos, leyendas, trazabilidad y archivos. Si el resultado se va a presentar, guarda versiones y un informe de control.

## Ruta rápida según la petición

| Petición del usuario | Empieza por | Apóyate en |
|---|---|---|
| "Diagnóstico territorial de X" | `references/03-diagnostico-territorial.md` | `04-cartografia-territorial.md`, `05-capacidad-acogida-y-conflictos.md` |
| "Mapa de unidades de integración" | `03-diagnostico-territorial.md` → `04-cartografia-territorial.md` | `05-capacidad-acogida-y-conflictos.md` |
| "Capacidad de acogida / aptitud / impacto" | `references/05-capacidad-acogida-y-conflictos.md` | `04-cartografia-territorial.md` |
| "Conflictos territoriales" | `05-capacidad-acogida-y-conflictos.md` | `03-diagnostico-territorial.md`, `04-cartografia-territorial.md` |
| "Zonificación / categorías de ordenación" | `06-modelo-territorial-zonificacion-normativa.md` | `05-capacidad-acogida-y-conflictos.md`, `04-cartografia-territorial.md` |
| "Mapa normativo / matriz de usos" | `06-modelo-territorial-zonificacion-normativa.md` | `04-cartografia-territorial.md`, `templates/matriz-normativa.csv` |
| "Escenarios / imagen objetivo" | `07-prospectiva-evaluacion-gestion.md` | `06-modelo-territorial-zonificacion-normativa.md`, `04-cartografia-territorial.md` |
| "Plan completo" | `02-proceso-y-metodologia.md` | todas las referencias; usa los playbooks de `08-playbooks.md` |
| "Serie de mapas / atlas / layout" | `04-cartografia-territorial.md` | `templates/ficha-mapa.md`, `templates/catalogo-mapas.csv`, `templates/checklist-qa-cartografia.md` |
| "Revisar mi plano o mi plan" | `08-playbooks.md` (playbook de revisión) | `templates/checklist-qa-cartografia.md`, `04-cartografia-territorial.md` |
| "Informe / memoria / indicadores / EAE" | `07-prospectiva-evaluacion-gestion.md` | `03-diagnostico-territorial.md`, `06-modelo-territorial-zonificacion-normativa.md` |
| **RD: PMOT, IDSU o plan municipal** | `11-rd-guia-pmot.md` | `10-rd-marco-legal-institucional.md`, `13-rd-codigos-mapas.md`, `14-rd-usos-suelo-agropecuario.md` |
| **RD: Ley 368-22 / marco institucional** | `10-rd-marco-legal-institucional.md` | `11-rd-guia-pmot.md`, `12-rd-pnot-2024-2054.md` |
| **RD: PNOT 2024-2054 / diagnóstico nacional** | `12-rd-pnot-2024-2054.md` | `10-rd-marco-legal-institucional.md`, `13-rd-codigos-mapas.md` |
| **RD: códigos de mapas / mapas base** | `13-rd-codigos-mapas.md` | `templates/codigos-informacion-rd.csv`, `templates/catalogo-mapas-base-rd.csv` |
| **RD: uso agropecuario / cultivos** | `14-rd-usos-suelo-agropecuario.md` | `10-rd-marco-legal-institucional.md` |
| **RD: buscar detalle en las fuentes** | `references/fuentes-rd/INDICE-FUENTES.md` | `scripts/buscar_rd.py` |
| **Datos: ¿dónde consigo una capa, cifra o servicio?** | `references/15-fuentes-datos-publicos.md` | `references/fuentes-datos-publicos/SKILL.md` |
| **RD: límites, censo, SIGEO RD, minería, parcelas** | `references/fuentes-datos-publicos/references/rd.md` | `references/15-fuentes-datos-publicos.md` |
| **Zonas urbanas: arbolado, sombra o plantación** | `references/16-arbolado-urbano-y-zonas-urbanas.md` | `references/08-playbooks.md` (Playbook 13), `templates/arbolado-urbano-*` |

## Ejemplo trabajado

Para ver una aplicación completa —encuadre de nivel Básico, 7 sistemas, FODA, capacidad, zonificación, matriz normativa, catálogo de mapas, ficha, proyectos, indicadores y mapa— consulta `examples/pmot-nivel-basico/README.md`. El caso es ficticio y sirve de plantilla de salida, no de dato oficial.

## Reglas no negociables de cartografía

1. **Un mapa = una pregunta de decisión.** Si no sabes para qué decide el lector, no dibujes. Define fase, pregunta, escala, unidad de análisis y entregable antes de abrir el SIG.
2. **Sistema de referencia único y explícito.** Trabaja en un CRS métrico para áreas, distancias, buffers y superficies; declara el EPSG/datum en el mapa y en los metadatos. No mezcles CRS ni infieras el datum por el nombre de la capa.
3. **No sobre-escalar.** La escala de salida no puede ser mayor (más detallada) que la de las fuentes. Ajusta la unidad mínima de mapeo y generaliza para escalas pequeñas.
4. **La leyenda manda.** Cada clase, color, trama y símbolo del mapa debe existir en la leyenda y en los atributos; cada código de la leyenda debe existir en los datos. Las etiquetas se leen al tamaño final de impresión.
5. **Diagnóstico y propuesta no se mezclan.** La capacidad de acogida y las categorías de ordenación son capas distintas. Los condicionantes (riesgos, afecciones legales) se superponen como capas/tramas y no se confunden con las categorías.
6. **La zonificación no tiene huecos, solapes ni códigos huérfanos.** Verifica topología, suma de áreas contra el ámbito y matriz categoría-actividad. Si el plan aprueba una categoría en conflicto con la capacidad, es una decisión explícita y documentada.
7. **Nada se inventa.** Si falta un dato, se marca "sin información"/"no evaluado", se explica y no se rellena con supuestos silenciosos. Si hay que asumir, se registra la hipótesis y su fuente.
8. **Trazabilidad.** Guarda fuente, fecha, escala, proceso, software, versión, parámetros y responsable de cada capa. Cita la fuente en el mapa y en la memoria.
9. **Accesibilidad.** No uses solo color; combina color + trama + etiqueta; evita rojo/verde como único contraste; verifica daltonismo. La leyenda debe ser legible por alguien que no hizo el mapa.
10. **Plan y derecho se separan.** El mapa de una propuesta no la convierte en norma aprobada. Indica si el producto es diagnóstico, avance técnico, propuesta sobre la que se decide o norma vigente, y la autoridad competente.

## Entregables mínimos

- **Si el usuario pide análisis**: pregunta, métodos, hallazgos, limitaciones, datos y próximo paso. No inventes mapas si no hay datos.
- **Si pide un mapa**: ficha de mapa (código, pregunta, escala, CRS, capas, simbología, leyenda, fuentes), archivo editable, exportación (PDF/PNG) y una frase de advertencia sobre su valor (diagnóstico, propuesta o norma).
- **Si pide una serie**: catálogo, plantilla común, paleta consistente, numeración, índice de mapas, control de calidad y carpeta con editable + exportados.
- **Si pide un plan**: memoria con diagnóstico, prospectiva, modelo, categorías, normativa, programa, gestión y EAE (según el instrumento); anexos cartográficos y base de datos georreferenciada.

## Herramientas y orquestación

- Si hay **QGIS/SIG** conectado, construye capas y layouts con herramientas reales; si no, entrega una especificación reproducible (capas, campos, simbología, algoritmo, layout) y la lista de insumos. No simules una salida como si hubieras ejecutado el SIG.
- Para ArcMap/ArcGIS Pro, RustGIS, QGIS, GDAL, Python, GeoPandas, PostGIS o web maps, consulta `references/09-ecosistema-herramientas-glosario.md`.
- Carga las skills de cartografía y GIS apropiadas antes de producir el mapa: patrones como `cartography-geoviz`, `thematic-mapping-methods`, `cartographic-symbology-and-styling`, `cartographic-typography-and-labeling`, `map-qa-and-export`, `qgis-map-workflow`, `multiscale-map-design`, `coordinate-systems-and-crs` o `arcgis-pro-automation`, según disponibilidad.
- **Para República Dominicana**, usa `scripts/buscar_rd.py` para localizar un término en los textos completos (p. ej. `python scripts/buscar_rd.py "nivel básico" --doc guia2023`). El índice del corpus está en `references/fuentes-rd/INDICE-FUENTES.md`. La búsqueda cita documento y página del PDF; no sustituye la lectura del artículo o de la tabla original.
- Para **datos geoespaciales y estadísticos**, consulta primero `references/15-fuentes-datos-publicos.md` y la subskill `references/fuentes-datos-publicos/SKILL.md`. Esa subskill es un catálogo de fuentes y reglas de consulta; no contiene datos ni tarifas de descarga.
- **El libro base no está completo en el archivo aportado**: el PDF llega hasta la página impresa 463; la gestión, la EAE, el apéndice Cuenca y la bibliografía que anuncia el índice no vienen en el archivo. Las secciones correspondientes de esta skill se completan con práctica estándar y se identifican como tales en `references/00-fuente-y-alcance.md`.
- La **documentación dominicana** está resumida en `10`-`14` y completa (texto extraído de los PDF) en `references/fuentes-rd/`. El PNOT es propuesta inicial para consulta; la Ley 368-22 es la norma vigente. Verifica reglamento, versiones y estado oficial.

## Tono y preservación

- Responde en el idioma del usuario y usa la terminología local (POT, PDOT, POU, PMOT, PNOT, PRODT, IDSU, usos del suelo, zonificación, etc.) con la del libro cuando ayude a entenderse.
- Distingue siempre **hecho**, **diagnóstico**, **interpretación** y **decisión**. Cita al libro con capítulo/figura (p. ej. —Gómez Orea y Gómez Villarino, 2013, cap. IV, §3.10—) y cita las normas y datos con su fuente.
- Cuando el usuario solo pide una parte, no le entregues un plan entero: entrega la parte pedida y ofrece la siguiente pieza lógica.

# Ecosistema de herramientas, skills y glosario

## 1. Entornos GIS disponibles

Trabaja con el entorno que el usuario tenga conectado. No simules una ejecución de SIG si no ocurrió.

| Entorno | Cuándo usarlo | Notas |
|---|---|---|
| **QGIS** (MCP si está disponible) | Flujo general, cartografía temática, layouts, atlas, reproyección, geoprocesos; gratis y editable. | La skill `qgis-map-workflow` documenta el MCP. Verifica si el servidor está conectado antes de asumirlo. |
| **ArcMap / ArcGIS Pro** (MCP o ArcPy) | Organizaciones que ya usan Esri; simbología, layouts, edición, exportación; ArcMap MCP dispone de herramientas para capas, simbología, etiquetas, leyendas, layout, exportación y lotes. | Las herramientas exactas dependen del puente; lee sus parámetros. Para ArcGIS Pro usa `arcgis-pro-automation` si está disponible. |
| **RustGIS** (MCP) | Proyectos abiertos en RustGIS; capas, comandos, geoprocesos, simbolización, layout y captura. | Usa `search_commands`/`run_command`/`run_tool`/`view_map`/`snapshot` según el servidor. |
| **GDAL/OGR** | Conversión, reproyección, recorte, raster, mosaicos, COG. | Preferible línea de comandos o Python; documenta el comando. |
| **Python (GeoPandas, Shapely, PyQGIS, ArcPy)** | Automatización repetible, análisis, validación, scripts. | Registra versiones y parámetros; no dependas de una instalación local sin documentarla. |
| **PostGIS / DuckDB Spatial / SpatiaLite** | Datos grandes, consultas espaciales, varias personas, vistas. | Útil para QA topológico y cruces masivos. |
| **Web maps** (Leaflet, OpenLayers, MapLibre, Cesium, WMS/WMTS, tiles) | Participación, difusión, visores, atlas en línea. | No sustituye el PDF normativo; cuida rendimiento, accesibilidad y privacidad. |

Convenciones de datos:

- Prefiere **GeoPackage (.gpkg)** para vectores y **GeoTIFF/COG** para ráster; usa Shapefile solo si el cliente lo exige (limitaciones de nombres/campos).
- Declara CRS y unidades; evita mezclar CRS en un proyecto.
- Para entregas interoperables, incluye un **CSV de atributos** o una tabla en GPKG y un README.
- Para formatos temporales, versiona y no sobrescribas fuentes.

## 2. Skills de cartografía y GIS (cargar según necesidad)

Disponibilidad variable según la sesión. Si una skill no está instalada, usa el conocimiento equivalente de esta skill y las herramientas generales.

### Diseño, simbología y comunicación

- `cartography-geoviz` — consulta obligada antes de diseñar, comparar o revisar un mapa dirigido a usuarios.
- `thematic-mapping-methods` — elección de métodos cuantitativos (coropletas, símbolos proporcionales, flujos, cartogramas, dot density, bivariate).
- `cartographic-symbology-and-styling` — variables visuales, jerarquía, simbolización.
- `cartographic-typography-and-labeling` — tipografía, etiquetado, colocación.
- `color-theory-and-palettes` — paletas, daltonismo, color en impresión.
- `advanced-map-layouting` — composiciones complejas, recuadros, leyendas.
- `multiscale-map-design` — generalización y LOD.
- `layout-data-preparation` — preparación de datos para maquetas.
- `map-qa-and-export` — QA y exportación.

### Sistemas de coordenadas y QGIS

- `coordinate-systems-and-crs`
- `qgis-core-coordinate-systems`
- `qgis-map-workflow`
- `qgis-core-data-providers`
- `qgis-impl-vector-analysis`
- `qgis-impl-raster-analysis`
- `qgis-impl-georeferencing`
- `qgis-impl-print-layouts`
- `qgis-processing-toolbox`
- `qgis-syntax-pyqgis-api`
- `qgis-syntax-expressions`
- `qgis-errors-data-loading`
- `qgis-errors-projections`

### ArcGIS / datos / análisis

- `arcgis-pro-automation`
- `gdal`
- `geopandas`
- `postgis-spatial-sql`
- `duckdb-spatial`
- `spatial-sql`
- `spatial-statistics`
- `terrain-hydrology`
- `flood-susceptibility-map`
- `network-accessibility-analysis`
- `mcda-suitability-analysis`
- `remote-sensing-analysis`
- `point-cloud-lidar`
- `geostatistics-interpolation`
- `existing-project-audit`
- `reproducible-gis-project`
- `geo-data-engineering`
- `open-map-stack`

### Otros

- `office` / `office-docx` / `office-xlsx` / `office-pptx` para memorias y anexos (si están disponibles).
- Herramientas de navegador si hay que verificar un visor web (según sesión).

> Cargar una skill no autoriza a cambiar la configuración ni a instalar software. Sigue las reglas de permisos de la sesión.

## 3. Patrón de trabajo con herramientas

1. **Comprueba conexión** de la herramienta (ping/estado) antes de usarla.
2. **Lee los parámetros** de los comandos antes de usarlos.
3. **Inspecciona** el proyecto/capas: nombres, CRS, campos, extensión, simbología.
4. **Trabaja en copia** o rama si es un proyecto del usuario; no rompas lo existente.
5. **Aplica cambios** en pasos verificables; usa deshacer/undo si el entorno lo soporta.
6. **Captura/exporta** y revisa visualmente (QA).
7. **Guarda** y documenta; entrega editable + exportado.

Con ArcMap/ArcGIS, presta atención a las advertencias de capas rotas, rutas relativas, marcos OLE y edición de simbología/etiquetado. Con RustGIS, revisa las notificaciones de pérdida de datos; con QGIS, verifica que las capas no estén rotas y que el layout tenga extensión correcta.

## 4. Glosario

- **Actividad**: uso o función humana que ocupa y transforma territorio; puede ser existente, expectante o propuesta.
- **Afección legal**: condición impuesta por norma, dominio público, servidumbre, protección, etc.
- **Ámbito**: territorio objeto del plan.
- **Aptitud**: grado en que una unidad satisface los requisitos de una actividad.
- **Atlas**: colección ordenada de mapas con plantilla común.
- **Capacidad de acogida**: síntesis de aptitud e impacto que expresa la vocación de una unidad para una actividad.
- **Categoría de ordenación**: ámbito espacial propuesto con un nivel de uso y un régimen normativo.
- **Conflicto**: discordancia entre capacidad, uso actual, previsión legal/sectorial o tendencia.
- **Condicionante superpuesto**: limitación adicional (riesgo, afección) que se superpone a la categoría.
- **DAFO**: debilidades, fortalezas, amenazas, oportunidades.
- **EAE**: Evaluación Ambiental Estratégica.
- **EIA**: Evaluación de Impacto Ambiental (proyecto).
- **Escenario**: descripción coherente de un futuro posible y del camino hacia él.
- **ESRI/ArcGIS**, **QGIS**, **RustGIS**: entornos SIG.
- **Geopackage (GPKG)**: formato vectorial abierto basado en SQLite.
- **Imagen objetivo**: modelo territorial deseado a largo plazo.
- **Impacto**: efecto de una actividad sobre el medio o la sociedad.
- **MMU**: unidad mínima de mapeo.
- **Modelo territorial**: representación simplificada del sistema territorial.
- **Normativa general/particular**: normas aplicables a todo el ámbito / a cada categoría.
- **POT/PDOT/POU**: denominaciones locales de planes de ordenamiento/ordenación; su contenido y jerarquía dependen de la ley.
- **PNOT (República Dominicana)**: Plan Nacional de Ordenamiento Territorial; instrumento de políticas y directrices nacionales, con horizonte de 30 años y revisión cada 10 (Ley 368-22, art. 21). El documento 2024-2054 aportado es propuesta inicial para consulta.
- **PRODT**: Plan Regional de Ordenamiento y Desarrollo Territorial; instrumento regional de 20 años, revisión cada 10; se alinea con el PNOT.
- **PMOT**: Plan Municipal de Ordenamiento Territorial; instrumento local de 10 años, revisión cada 6; define clasificación y calificación del suelo y ocupación; niveles orientativos General, Básico y Mínimo.
- **IDSU**: Instrumento de Delimitación del Suelo Urbano; transitorio para municipios sin PMOT; niveles operativos Vinculado (con PMD) y Simple (sin PMD).
- **PNOT/PRODT/PMOT/Planes Especiales**: instrumentos de planificación de la Ley 368-22 (arts. 19-28); los planes especiales son de impacto supramunicipal y los aprueba el Consejo de Ministros.
- **SNOT / SNIT**: Sistema Nacional de Ordenamiento Territorial / Sistema Nacional de Información Territorial; coordinados por el MEPyD.
- **MEPyD / VIOTDR**: Ministerio de Economía, Planificación y Desarrollo / Viceministerio de Ordenamiento Territorial y Desarrollo Regional.
- **MMARN**: Ministerio de Medio Ambiente y Recursos Naturales; cogestor ambiental del PNOT y de la EAE.
- **OPU**: Oficina de Planeamiento Urbano del gobierno local; responsable de la formulación, gestión y evaluación del PMOT y de los permisos de uso de suelo.
- **CDM**: Consejo de Desarrollo Municipal; espacio de deliberación y participación.
- **Clasificación del suelo (RD)**: urbano, urbanizable y no urbanizable (art. 33); sin PMOT solo urbano y no urbanizable, salvo plan supramunicipal.
- **Calificación del suelo (RD)**: urbanizado, agropecuario, forestal, minero, costero-marino, servicios especiales y áreas protegidas (art. 40).
- **Zonificación de usos preferentes**: expresión cartográfica de la propuesta de usos del PMOT, a partir de la clasificación y calificación; no es la capacidad de acogida del diagnóstico.
- **Peligrosidad**: probabilidad y severidad de un fenómeno dañino.
- **Prospectiva**: exploración estructurada de futuros.
- **Riesgo**: pérdida esperada; normalmente interacción de peligrosidad, exposición y vulnerabilidad.
- **Sistema territorial**: conjunto de componentes y relaciones que expresan el estilo de desarrollo en el espacio.
- **Unidad de integración/ambiental**: recinto que expresa el ecosistema subyacente o un aspecto estructurante; unidad operativa del diagnóstico.
- **Vocacional**: actividad para la que una unidad tiene la máxima capacidad o aptitud.
- **Zonificación**: división del ámbito en categorías con códigos y normas.

## 4.1. Instrumentos y fuentes específicas de República Dominicana

- **Ley 368-22** y su reglamento; **Guía PMOT 2023**; **Guía PMOT 2016**; **PNOT 2024-2054** (propuesta para consulta); **Índice comentado** y **Nota conceptual**; **Códigos de mapas**; **Usos del suelo agropecuario**. Todo en `references/fuentes-rd/`.
- `scripts/buscar_rd.py`: búsqueda por término en el corpus, con documento y página.
- `references/assets/`: mapas PNOT 1-3 y tablas de niveles del PMOT.
- `templates/codigos-informacion-rd.csv` y `templates/catalogo-mapas-base-rd.csv`.
- Las instituciones y fuentes históricas de la guía 2016 deben verificarse y actualizarse a las actuales (MMARN, INDRHI, INAP, IGN, ONE, MEPyD, etc.).
- El catálogo actualizado de servicios y fuentes de datos geoespaciales y estadísticas está en `references/15-fuentes-datos-publicos.md` y en la subskill `references/fuentes-datos-publicos/` (comprobado el 1/1/2027).

## 5. Errores de herramientas que conviene anticipar

- Asumir que una capa está en el CRS que se "ve" en pantalla.
- Confiar en que "el proyecto ya tiene CRS" sin verificarlo.
- Convertir unidades sin documentar (m², ha, km², acres).
- Cambiar de escala sin generalizar (slivers, etiquetas amontonadas).
- Exportar con la extensión del layout equivocada o sin capas visible/ocultas.
- Olvidar que un símbolo depende del orden del renderer o del campo; verificar leyenda.
- No distinguir "valor nulo", "cero", "no aplica" y "sin dato".
- Dejar capas duplicadas o con nombres ambiguos en la TOC.
- Exportar un PDF rasterizado sin necesidad (pierde calidad y texto seleccionable).
- Usar una imagen de fondo sin licencia/atribución.

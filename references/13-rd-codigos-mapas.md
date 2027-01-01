# República Dominicana: códigos de información, mapas base y cartografía del PMOT/PNOT

Fuente: **"Codigos Mapas.pdf"**, que reproduce la **Herramienta 5: Listado de información sugerida para el análisis territorial** y la **Herramienta 6: Listado de mapas base** de la guía PNUD/DGODT de 2016 (pp. 66-70 de esa guía). Se complementa con la guía 2023, el PNOT 2024-2054 y la Ley 368-22.

> **Naturaleza de los códigos.** AMB, SE y ESP son códigos de **información sugerida** para organizar el diagnóstico municipal en la caja de herramientas de 2016. No son una norma nacional de nombres de capas ni sustituyen los estándares del SNIT/IGN/MEPyD. Úsalos como **catálogo de temas y nomenclatura de trabajo**; adapta nombres y códigos a los requerimientos del municipio y del SNIT, y documenta la equivalencia. Verifica fuentes actuales: la guía cita instituciones con nombres históricos (MARENA, DIARENA, ONAMET, CNCC, INDHRI, CODOPESCA, etc.) que hoy pueden corresponder a MMARN u otras entidades.

## 1. Códigos de información sugerida (21 temas)

| Código | Componente | Aspecto | Descripción / variables (según la Herramienta 5) |
|---|---|---|---|
| **AMB-01** | Ambiental | Relieve y suelo | Geomorfología: topografía, altitud, pendientes, variaciones del relieve, orientación, llanuras de inundación. Geología: formaciones, procesos, zonas de peligro geológico (fracturas, fallas, erosión), sismología. Suelo (agrícola, forestal, infraestructura): tipos, características, calidad, distribución, vocación, capacidad productiva, uso, cobertura, erosión e impermeabilidad. |
| **AMB-02** | Ambiental | Recursos hídricos | Aguas superficiales: cuencas y subcuencas (ríos, arroyos, lagos, lagunas, cañadas), ubicación, nacimiento y curso, régimen hídrico, fuentes contaminantes, calidad (química, física, bacteriológica) y caudal ecológico. Aguas subterráneas: acuíferos, áreas de recarga, demanda y usos, fuentes contaminantes, calidad. |
| **AMB-03** | Ambiental | Recursos mineros | Minería metálica y no metálica (agregados de construcción), actual y potencial. |
| **AMB-04** | Ambiental | Biodiversidad | Ecosistemas terrestres y de agua dulce: ambientes, flora y fauna, impacto antrópico, áreas frágiles, especies clave, raras, endémicas o amenazadas. Ecosistema costero y marino: arrecifes, playas, manglares, pesca, fuentes contaminantes. |
| **AMB-05** | Ambiental | Recursos costeros y marinos | Ecosistemas costeros como recurso, capacidad de carga y productiva; oleaje, batimetría, corrientes, mareas, transporte de sedimentos, erosión-acumulación. |
| **AMB-06** | Ambiental | Clima | Información meteorológica (precipitación, temperatura, viento, otras), variaciones estacionales e interanuales, gradientes altitudinales. Cambio climático: escenarios de temperatura y precipitación, islas de calor, ascenso del nivel del mar, frecuencia e intensidad de eventos extremos. |
| **AMB-07** | Ambiental | Amenazas naturales | Eventos meteorológicos extremos, inundaciones, sequías, incendios forestales, deslizamientos. |
| **AMB-08** | Ambiental | Áreas protegidas | Porciones dedicadas a protección y mantenimiento de biodiversidad y recursos naturales/culturales asociados, con objetivos y manejo especializado por mandato legal. |
| **SE-01** | Socioeconómico | Población | Composición, distribución, dimensión y estructura; sexo, edades, escolaridad, natalidad, mortalidad, migraciones. |
| **SE-02** | Socioeconómico | Condiciones de vida | Pobreza, salud, educación, empleo, mano de obra, programas de asistencia social. |
| **SE-03** | Socioeconómico | Actividades económicas y comerciales | Actividades por sector: primario (pesca, minería, agricultura, ganadería), secundario (industrias), servicios (turismo, comercio). |
| **SE-04** | Socioeconómico | Patrimonio cultural tangible e intangible | Centros históricos y arqueológicos, tradiciones y costumbres, arte. |
| **SE-05** | Socioeconómico | Organización social y comunitaria | Número y tipo de organizaciones, capacidades, participación, liderazgo, influencia. |
| **ESP-01** | Espacial | División político-administrativa | Municipios, distritos municipales, secciones, parajes, barrios y sub-barrios. |
| **ESP-02** | Espacial | Asentamientos humanos | Localización, superficie, límites. |
| **ESP-03** | Espacial | Polos dominantes de desarrollo | Enclaves turísticos y otros polos. |
| **ESP-04** | Espacial | Infraestructura | Educación, salud, agua, movilidad, energía, telecomunicaciones, alcantarillado pluvial y sanitario, aguas residuales. |
| **ESP-05** | Espacial | Servicios municipales y equipamiento | Mataderos, cementerios, vertederos, mercados, bibliotecas, equipamientos recreativos, religiosos, de seguridad ciudadana, comunicacionales, municipales y culturales, actividades comunitarias, refugios ante desastres. |
| **ESP-06** | Espacial | Espacio público | Plazas, parques, áreas verdes, calles y aceras. |
| **ESP-07** | Espacial | Patrimonio natural y monumental | Monumentos y sitios. |
| **ESP-08** | Espacial | Vivienda | Número y tipo de viviendas, localización urbana/rural, estado, materiales, particularidades locales, disponibilidad de agua, riesgos asociados. |

Los 21 códigos están en `templates/codigos-informacion-rd.csv`.

### Correspondencia con los sistemas de la guía 2023

| Código(s) | Sistema/uso en el diagnóstico 2023 |
|---|---|
| AMB-01 a AMB-08 | Condicionantes biofísicas; parte de riesgo y cambio climático |
| SE-01, SE-02 | Sistema sociocultural; análisis de población y condiciones de vida |
| SE-03 | Productividad territorial |
| SE-04, SE-05 | Sistema sociocultural |
| ESP-01, ESP-02 | Sistemas funcionales; asentamientos; uso y ocupación del suelo |
| ESP-03 | Sistemas funcionales / competitividad |
| ESP-04, ESP-05, ESP-06 | Sistemas funcionales, movilidad, equipamientos |
| ESP-07 | Patrimonio natural/cultural; sociocultural |
| ESP-08 | Uso y ocupación del suelo; sistema sociocultural |

No es una correspondencia única: cada sistema se nutre de varios códigos. Úsala para construir la matriz de información.

## 2. Listado de mapas base (Herramienta 6)

La guía 2016 indica que el punto de partida para la realización/actualización de la cartografía municipal es poseer una **foto aérea actualizada**. El listado se organiza por categorías y fuentes:

- **Generales**: hojas topográficas (U-Texas / cartográfico); imágenes aéreas (varias).
- **Clima [línea base]**: distribución promedio de temperatura y precipitaciones (ONAMET).
- **Clima [proyectado]**: escenarios de precipitaciones (isoyetas) y de temperaturas (isotermas) (CNCC).
- **Física**:
  - Geología (SGN);
  - geomorfología terrestre y submarina (modelos topográficos/batimétricos planos y 3D); intervalos de pendientes (MARENA); curvas de nivel; regiones geomórficas (MARENA);
  - hidrología: cuencas y subcuencas (MARENA); fuentes de agua superficiales/subterráneas, demanda/recarga (INDHRI);
  - hidrogeología: distribución, tipo, vulnerabilidad y calidad de acuíferos (INDHRI);
  - suelos: asociaciones (MARENA);
  - oceanografía: patrones de corrientes y oleajes.
- **Natural**:
  - ecosistemas: cobertura vegetal / uso y cobertura de la tierra (MARENA); ecosistemas costeros y marinos (MARENA); ecosistemas terrestres (sistema de Hager y Zanoni, 1993; JBN); cobertura boscosa/forestal (MARENA); distribución de bosques por tipos: seco, conífero, latifoliado, matorrales, etc. (DIARENA);
  - clima-flora: zonas de vida (Holdridge, 1967; MARENA);
  - flora y fauna: zonas de alto endemismo (MARENA);
  - conservación: Sistema Nacional de Áreas Protegidas y zonas de amortiguamiento (MARENA).
- **Socioeconómico**: político-administrativo (ONE); pobreza (MEPyD).
- **Espacial**: límite urbano (ONE); infraestructura vial (MOPC); localización de servicios de educación (MINERD); salud pública (MISPAS); infraestructura turística (MITUR); proyectos aprobados o en ejecución (MARENA); crecimiento urbano (ONE).
- **Oferta del territorio**: capacidad productiva de los suelos (MARENA); recursos geológico-mineros (SGN/DGM); potencial eólico (MARENA).
- **Uso de recursos**: uso y cobertura de la tierra (MARENA); zonas agrícolas por tipos de cultivo (DIARENA); uso agropecuario por tipos de ganado (DIARENA); asentamientos humanos (capa de uso y cobertura de la tierra) (DIARENA); obras hidráulicas: presas y canalizaciones (INDHRI); áreas de pesca y acuicultura (CODOPESCA); extracción y procesamiento de agregados (Energía y Minas); desarrollo de industrias y zonas francas industriales; servicios municipales: vertederos, mataderos, mercados y acueductos.
- **Impactos ambientales**: zonas deforestadas o degradadas (MARENA); fuentes contaminantes acuáticas, terrestres, costeras y marinas (MARENA); incendios forestales (MARENA); poder radiativo del fuego / fuegos activos (PRF, NASA); zonas de erosión en el borde costero (MARENA).
- **Riesgo climático**: sequía (CAZALAC); sumersión costera bajo escenarios de nivel medio del mar (modelaje); alcance del oleaje de tormenta (modelaje); áreas inundables (pluvial, fluvial y costera); nivel de riesgo de inundaciones; cronología de eventos extremos (NOAA).
- **Riesgo sísmico**: comportamiento sismotectónico; nivel de riesgo sísmico (BID); fallas sísmicas; historial de eventos (profundidad y duración) (RSPR).
- **Riesgo sísmico/climático**: riesgo de deslizamientos (BID).

Esta lista está en `templates/catalogo-mapas-base-rd.csv`, con columnas de categoría, mapa y fuente. Las fuentes deben actualizarse al **MMARN**, **INDRHI**, **INAPA**, **IGN**, **ONE**, **MOPC**, **MEPyD**, **MITUR**, **MISPAS**, **MINERD**, **CODOPESCA**, **Energía y Minas**, etc., y a los geoportales actuales. No copies nombres de instituciones históricas sin verificar.

**Regla de oro**: no todos los mapas base son necesarios para todos los niveles de PMOT. Selecciona los que respondan a los ítems del nivel (General 19+8; Básico 11+7; Mínimo 11+5) y a las preguntas del diagnóstico. La guía 2023 pide "disponer de cartografía con el nivel de amplitud suficiente para el instrumento".

## 3. Prioridad cartográfica para un PMOT

### Nivel mínimo operativo

1. Límites municipales oficiales validados (IGN) y división político-administrativa (ESP-01).
2. Ortofoto/imagen actualizada y mapa base topográfico.
3. Asentamientos humanos, red vial, servicios básicos y equipamientos (ESP-02, ESP-04, ESP-05).
4. Riesgo y amenazas relevantes; áreas protegidas y recursos hídricos.
5. Uso y ocupación del suelo actual.
6. Mapa de problemas y FODA.
7. Clasificación y calificación del suelo; zonificación de usos preferentes; alineaciones y rasantes; normativa de edificación.
8. Mapa de proyectos y POA.

### Nivel General (más completo)

- Todos los temas AMB/SE/ESP, con análisis interno y externo.
- Mapas de los 7 sistemas y mapas de integración (diagnóstico).
- Escenarios y modelo territorial objetivo.
- Zonificación, condicionantes, riesgo, patrimonio, infraestructura, equipamientos, densidades, alturas y parámetros; planes especiales/parciales.
- Cartografía de seguimiento e indicadores.

### Serie recomendada (códigos de trabajo)

Usa la nomenclatura general de `04-cartografia-territorial.md` adaptada a RD:

| Código de trabajo | Mapa | Base/código RD |
|---|---|---|
| C00 | Contexto y límites | ESP-01, límites IGN |
| C01 | Base topográfica/ortofoto | Herramienta 6 |
| D10 | Unidades de integración/ambientales | AMB-01 a AMB-06, SE-01..05, ESP-02 |
| D11 | Valoración | AMB + criterios |
| D12 | Amenazas y riesgo | AMB-07 + Herramienta 7 |
| D13 | Paisaje | AMB-04/05, ESP-07 |
| D14 | Capacidad de acogida | AMB + usos |
| D15 | Conflictos | D14 + usos/planes |
| S20 | Población | SE-01, SE-02 |
| S21 | Actividades | SE-03 |
| S22 | Asentamientos | ESP-02, ESP-03, ESP-05 |
| S23 | Infraestructura y movilidad | ESP-04 |
| S24 | Afecciones legales | normativa, AMB-08 |
| I30 | Modelo territorial actual | integración |
| F40 | Escenarios | F40/PNOT |
| P50-P54 | Modelo objetivo, categorías, asentamientos, canales | ESP + decisiones |
| N60-N61 | Normativa y condicionantes | Ley 368-22 |
| G80 | Seguimiento | indicadores |

## 4. Mapas PNOT como referencia de estilo

Los mapas 1-3 del PNOT (pp. 102, 108 y 115; imágenes en `references/assets/`) son un ejemplo de **cartografía de política nacional**:

- Título, subtítulo, código de leyenda, escala numérica y gráfica, norte, grilla de coordenadas, recuadro de localización y cajetín.
- **CRS**: WGS 1984, UTM 19N; **edición**: 12/12/2024; fuentes: IGN, MOPC, ONE, MEPyD; cartografía acreditada.
- **Mapa 1**: categorías de prioridad (alta, media, baja) para políticas de bienestar.
- **Mapa 2**: categorías de conservación, restauración y resiliencia.
- **Mapa 3**: jerarquía urbana, red vial, huella construida 2020, corredores y regiones únicas de planificación.
- **Lección**: los mapas de política nacional son **sintéticos y por regiones/provincias**; no se usan como planos parcelarios. Usa la misma disciplina de leyenda, fuentes, CRS y fecha en los mapas locales.

## 5. Cuidados específicos para la cartografía dominicana

- **Límites**: usa los límites oficiales del IGN y resuelve conflictos con su validación (Ley 208-14; guía 2016). No dibujes límites "aproximados" en un mapa normativo.
- **CRS**: el PNOT usa WGS84/UTM 19N (EPSG:32619). Verifica el CRS oficial que exija la entidad y el datum de cada fuente; no asumas que un shapefile "en WGS84" tiene el mismo datum/CRS.
- **Escala**: el PMOT General/Básico/Mínimo usa escalas locales; 1:10.000-1:25.000 son típicas para el nivel local; verifica el pliego. No presentes mapas con falsa precisión.
- **Clasificación/calificación**: los nombres de las categorías deben ser los legales (urbano, urbanizable, no urbanizable; urbanizado, agropecuario, forestal, minero, costero-marino, servicios especiales, áreas protegidas). No sustituyas "no urbanizable" por "rural" sin aclararlo (la ley indica que rural se interpreta como no urbanizable).
- **Industrial**: en la Ley 368-22 es un **tipo de uso urbanizado** (art. 41.6), no una calificación separada; la guía 2016 lo listaba aparte. Usa la nomenclatura legal actual.
- **Zonificación de usos preferentes**: el PMOT debe mostrar la zonificación de usos preferentes, no solo el uso actual. No confundas mapa de diagnóstico con mapa normativo.
- **Ordenanza**: el mapa normativo debe ir acompañado de la ordenanza y de la matriz de usos; no es suficiente un mapa de colores.
- **Riesgo**: incorpora las capas de amenaza, exposición y vulnerabilidad; no uses un mapa de amenaza como si fuera riesgo.
- **Datos**: documenta fuente, fecha, escala, licencia; algunos datos son de 2010 o 2022 y deben actualizarse. El SNIT/MEPyD y el IGN son fuentes de coordinación.
- **Nombre de archivo**: `RD_<municipio>_<codigo>_<tema>_vNN_AAAAMMDD` (propuesta de trabajo, no norma). Incluye el código AMB/SE/ESP en la tabla de capas.

## 6. Checklist de cartografía RD

- [ ] Nivel de instrumento y ítems exigidos identificados (11/12/13).
- [ ] Límites oficiales y validados; CRS y datum declarados.
- [ ] Base actualizada (ortofoto) y mapas base pertinentes.
- [ ] Códigos AMB/SE/ESP mapeados a las capas.
- [ ] 7 sistemas (o los del nivel) cubiertos; análisis interno/externo.
- [ ] FODA y matriz de problemas con evidencia cartográfica.
- [ ] Riesgo/clima y áreas protegidas incorporados.
- [ ] Clasificación y calificación legales correctas.
- [ ] Zonificación de usos preferentes y norma; ordenanza y matriz.
- [ ] POA, presupuesto y seguimiento con indicadores.
- [ ] Fuentes, fecha, escala, leyenda, norte, CRS y nota de estado.
- [ ] Cartografía revisada por el equipo y por la OPU; versionada.

## 7. Fuentes

- `references/fuentes-rd/codigos-mapas-herramienta5.txt` — Herramienta 5 (21 códigos) y Herramienta 6 (mapas base), pp. 66-70 de la guía 2016.
- `references/fuentes-rd/guia-pmot-2016.txt` — guía completa; Herramientas 1-15.
- `references/fuentes-rd/guia-pmot-2023.txt` — guía vigente; niveles y contenido.
- `references/assets/` — mapas 1-3 del PNOT y tablas de niveles del PMOT.
- `scripts/buscar_rd.py` — búsqueda por término en el corpus.

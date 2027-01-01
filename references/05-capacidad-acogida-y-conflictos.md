# Capacidad de acogida y conflictos territoriales

Basado en Gómez Orea y Gómez Villarino (2013), cap. IV, §3.1-3.16 (especialmente §3.10-3.15). Es el corazón analítico del diagnóstico del medio físico y la base de la cartografía de aptitud/capacidad.

## 1. Conceptos que no se deben confundir

- **Impacto**: efecto (benéfico o perjudicial) que una actividad produce sobre una unidad territorial o sobre un factor del medio.
- **Aptitud**: medida en que una unidad satisface los requisitos de localización y funcionamiento de una actividad.
- **Capacidad de acogida**: síntesis de aptitud e impacto, con umbrales y criterios; expresa la "lectura" o vocación del territorio para una actividad.
- **Capacidad de acogida del medio físico/ecosistemas**: síntesis de impacto y aptitud.
- **Capacidad de acogida del territorio**: añade amenazas naturales, riesgos, afecciones legales y otros condicionantes.
- **Fragilidad/vulnerabilidad**: predisposición a sufrir daño.
- **Potencialidad**: conjunto de recursos y capacidad de acogida que permiten aprovechamientos.

La capacidad es un **concepto diagnóstico**: no es la propuesta final ni la norma. El plan puede apartarse de ella por razones de oportunidad, coste, estrategia, derechos adquiridos o política; si lo hace, debe justificarlo y cartografiar el conflicto.

## 2. Secuencia común

1. **Prospección** del medio físico (integrada o por factores).
2. **Definir y cartografiar unidades de integración** (cuadrícula, ambientales, síntesis, funcionales); describir en fichas.
3. **Valorar** las unidades (ecológica, científico-cultural, paisajística, funcional, productiva).
4. **Identificar actividades** para las que se quiere leer el territorio: existentes, expectantes, exógenas, demandadas por la población, derivadas de directrices superiores, etc.
5. **Elegir el modelo** (empírico, impacto/aptitud, superposición, GIS, MAUSAR).
6. Construir **matrices** de impacto/aptitud/capacidad.
7. **Cartografiar**: capas por actividad, capa sintética, matriz-leyenda.
8. **Superponer riesgos/condicionantes**.
9. **Detectar conflictos** y alimentar el diagnóstico integrado.
10. **Auditar** y documentar.

Las actividades a considerar se deducen del diagnóstico y de las demandas/expectativas. La lista del libro es orientativa: conservación, agrarias, recreo al aire libre, urbanización, extractivas, industria, vertederos, otras. Añade las específicas del ámbito (turismo, energías renovables, infraestructura, minería, acuicultura, etc.) y las que la política o la ley quieran ordenar. No excluyas las indeseables: también hay que decir dónde no se deben localizar.

## 3. Modelo empírico

El más directo, basado en experiencia y conocimiento del medio. Procedimiento (cap. IV, §3.10, fig. IV.23):

1. Prospección integrada (o aproximación coordinada por factores).
2. Fijar criterios de definición de unidades de integración.
3. Identificar y cartografiar las unidades.
4. Describirlas en fichas.
5. Valorarlas.
6. Representar cartográficamente la valoración.
7. Identificar las actividades.
8. Formar la **Matriz de Capacidad de Acogida**: filas = unidades; columnas = actividades; celdas = códigos.

Códigos de la matriz (tabla de capacidad):

| Código | Significado | Observación |
|---|---|---|
| **V** | Vocacional | Uso/actividad propiciado; coincidente o no con el actual. |
| **Cs** | Compatible sin limitaciones | No vocacional, pero aceptable. |
| **Cl** | Compatible con limitaciones | Requiere condiciones/informe/licencia. |
| **EIA** | Sometido a EIA | Aceptable solo en las condiciones de un Estudio de Impacto Ambiental. |
| **I** | Incompatible | Grave quebranto de valores ecológicos, productivos o paisajísticos. |
| **NA** | No aplica | La actividad no tiene sentido en la unidad. |

Salidas cartográficas (cualquiera de las tres, o combinadas):

1. **Capas de capacidad para cada actividad**.
2. **Capa sintética** que resume "niveles de uso" que caben en el medio.
3. **Matriz como leyenda** del mapa de unidades de integración/ambientales: es la representación más completa del modelo global; muestra usos vocacionales, compatibles e incompatibles por unidad.

Ejemplo de matriz (formato):

| Unidad | Conservación | Agrícola | Ganadería | Recreo | Urbanización | Extractiva | Industria | Vertederos |
|---|---|---|---|---|---|---|---|---|
| U01 | V | Cs | Cl | Cl | I | I | I | I |
| U02 | Cs | V | Cs | Cs | I | Cl | Cl | I |
| U03 | I | Cl | Cs | Cs | Cl | I | I | Cl |

No rellenes con códigos sin justificación: la matriz es un producto experto y debe poder auditarse. Documenta las reglas y, cuando sea posible, las evidencias (valores, fragilidad, normativa).

## 4. Modelo impacto/aptitud con integración al principio

Se trabaja con unidades de integración ya definidas, cartografiadas, descritas y valoradas. Luego (fig. IV.26):

1. Identificar actividades.
2. Formar una **matriz de impacto/aptitud** por unidad y actividad (fig. IV.27).
   - Impacto `I`: efecto de la actividad sobre la unidad. Escala tipo `+2` muy positivo, `+1` positivo, `0` indiferente, `-1` negativo, `-2` muy negativo, `-∞` excluyente.
   - Aptitud `A`: medida en que la unidad cubre requisitos de la actividad; escala similar.
3. Fijar la **regla de cruce** impacto × aptitud para obtener capacidad (fig. IV.28). Debe ser explícita y reproducible.
4. Aplicar la regla y obtener la capacidad por unidad y actividad.
5. Llevar la capacidad al mapa de unidades y superponer riesgos/amenazas.
6. Salidas: capas por actividad, capa sintética y matriz-leyenda.

Reglas de cruce típicas (ejemplo; no son la única opción):

- Alta aptitud + impacto positivo/indiferente → V o capacidad alta.
- Alta aptitud + impacto negativo moderado → Cl/Cs.
- Aptitud baja o impacto muy negativo → I.
- Cualquier `-∞` en impacto o aptitud → I/excluyente.
- Umbrales de exclusión: define de antemano qué valores son `-∞`/excluyentes.

La regla de cruce puede variar según la orientación (conservacionista/desarrollista). El libro lo ilustra (fig. IV.29): distintas perspectivas producen distintas alternativas de capacidad. Si generas varias alternativas, nómbralas y documéntalas; no mezcles.

## 5. Modelo impacto/aptitud con integración al final (superposición de capas)

Procedimiento (cap. IV, §3.12, fig. IV.30):

1. Información y cartografía de cada factor del medio físico en clases/unidades homogéneas, **a la misma escala**.
2. Valoración de las clases de cada factor valorable (susceptible de recibir impacto) y atribución de un rango de valor en una escala común; representar mapas de valor (fig. IV.31).
3. Superponer para obtener el valor del medio físico.
4. Identificar las actividades a ordenar.
5. Para cada actividad, identificar los factores que pueden recibir impacto (positivo o negativo). Ej.: carreteras → suelos, vegetación, fauna, paisaje.
6. Formar una **matriz de impacto por factor** (filas: clases del factor; columnas: actividades; fig. IV.32). El impacto se expresa como cambio de rango de valor si la actividad se sitúa en esa clase.
7. Traducir cada matriz de impacto a una capa cartográfica (color/trama; impactos negativos más oscuros, positivos más claros).
8. Superponer los mapas de impacto para obtener el impacto agregado (4-5 tonalidades).
9. Identificar factores que determinan la aptitud de cada actividad (p. ej., geotecnia, pendientes, propiedad).
10. Formar una **matriz de aptitud por factor** (fig. IV.33) con escala `+2` a `-2`, `-∞`.
11. Traducir a capas de aptitud (colores claros para aptitud positiva alta, oscuros al disminuir; excluyente negro).
12. Superponer para obtener la aptitud agregada o total.
13. Superponer impacto agregado y aptitud total para obtener la capacidad para la actividad.
14. Integrar las capas para obtener el mapa/modelo de capacidad global (niveles de uso).

Recomendaciones:

- Usa **matrices por factor** solo para factores relevantes; no dupliques efectos.
- Define la escala de valor (p. ej. 1-5) y la dirección (mayor = mejor conservación); documenta.
- Documenta la regla de superposición (suma, máximo, mínimo, media ponderada, umbral); no uses "superposición" como caja negra.
- Si quieres un resultado prudente, el mínimo/peor caso puede ser más protector que la media; declara la regla y su justificación.
- Para efectos positivos, no asumas que compensan automáticamente los negativos; la compensación es una decisión, no una suma aritmética.

## 6. Modelo impacto/aptitud informatizado con GIS

Procedimiento (cap. IV, §3.13, fig. IV.34):

1. Repetir los pasos 1-7 del modelo anterior (factores, valores, matrices de impacto/aptitud, capas).
2. Elegir la **unidad operacional**: cuadrícula o unidad irregular; el tamaño de celda debe ser coherente con la escala y la heterogeneidad.
3. Asignar **pesos** a los factores de impacto y aptitud (comparación por pares,Delphi, panel de expertos, escalas). Documenta quién, cómo y con qué justificación.
4. Obtener el valor agregado por **suma ponderada**:
   \[
   V_{\text{agregado}} = \frac{\sum_i w_i \, v_i}{\sum_i w_i}
   \]
   (normaliza los pesos o divide por la suma; documenta la fórmula y los valores).
5. Reducir a no más de **5 rangos** (el libro recomienda no más de cinco) o la escala que uses.
6. Fijar la regla de cruce impacto/aptitud (como arriba) y obtener capacidad.
7. Cartografiar: capacidad por actividad, síntesis, matriz-leyenda.
8. Documentar pesos, umbrales, resolución y software.

Buenas prácticas:

- Prueba **sensibilidad**: cambia pesos razonablemente y observa si cambian las zonas críticas. Si sí, dilo.
- No asignes pesos a factores irrelevantes o correlacionados.
- Normaliza escalas antes de ponderar; no mezcles unidades.
- Conserva la tabla de pesos y el panel de expertos como anexo.

## 7. Modelo de capacidad de acogida por factores (MAUSAR)

Procedimiento (cap. IV, §3.14, figs. IV.36-38):

1. Información y cartografía de cada factor (clases homogéneas: clases agrológicas, pendientes, vegetación, paisaje, geotecnia, litología, etc.).
2. Valoración y superposición para obtener el valor del medio.
3. Formar una **matriz de capacidad de acogida por factor** (clases del factor × actividades), directamente desde cada especialista.
4. Códigos (ejemplo del libro): 4 = vocacional; 3 = aceptable sin limitaciones; 2 = aceptable con limitaciones; 1 = incompatible; 0 = no aplicable.
5. Definir la unidad operacional (cuadrícula o recintos por superposición).
6. Establecer reglas de agregación de las capacidades por factor a la unidad (fig. IV.38): por ejemplo, una clase es aceptable si todos los factores críticos lo son; o se aplica el mínimo; o reglas expertas.
7. Aplicar y cartografiar.

Ventaja: incorpora el conocimiento de cada especialista en su campo. Riesgo: reglas de agregación complejas y posible subjetividad; documenta y prueba sensibilidad.

## 8. Cómo elegir el modelo

| Situación | Modelo recomendado |
|---|---|
| Equipo con buen conocimiento territorial, escala local, unidades ambientales claras | Empírico, con matriz-leyenda |
| Se dispone de unidades y se quiere sistematizar impacto/aptitud | Impacto/aptitud al principio |
| Se tienen muchos mapas de factores a la misma escala y se quiere transparencia | Superposición de capas |
| Se requiere replicabilidad, ponderación y análisis de sensibilidad | GIS informatizado |
| Se busca integrar el juicio de varios especialistas por factor | MAUSAR / por factores |
| Datos escasos o heterogéneos | Empírico con juicio experto, explicitando incertidumbre; no fingir precisión |

No hay un modelo "correcto" universal. El libro presenta opciones. La elección depende de datos, escala, tiempo, equipo y transparencia. **Nunca uses un SIG para dar apariencia de objetividad a una decisión arbitraria**: documenta criterios y pesos.

## 9. Implementación SIG: checklist técnico

- [ ] CRS métrico común; todas las capas a la misma escala y extensión.
- [ ] Unidades de integración con ID único; sin huecos/solapes; área en ha.
- [ ] Capas de factores en clases homogéneas; documentar la clasificación.
- [ ] Tablas de valoración y matrices en formato tabular (CSV/GPKG) con diccionario de códigos.
- [ ] Reclasificación a la escala común; valores excluyentes codificados.
- [ ] Unión espacial o zonal statistics para agregar factores a las unidades; comprobar desfase geométrico.
- [ ] Cálculo de áreas con CRS métrico; comprobar suma.
- [ ] Capas por actividad con campo `clase` y `puntaje`; una fila por unidad-actividad.
- [ ] Regla de agregación implementada en campo calculado/script; documentar fórmula.
- [ ] Productos intermedios guardados y versionados.
- [ ] Riesgos superpuestos como capas/condicionantes separados.
- [ ] Mapas y matrices coherentes; controles aleatorios de unidades.
- [ ] Metadatos de cada derivado.

En QGIS puedes usar: reproyección, intersección/unión, unión espacial, estadísticas por zona, reclasificación de ráster, calculadora ráster, modelos del procesamiento y atlas de impresión. En PostGIS: `ST_Intersects`, `ST_Area`, `ST_Union`, `ST_Intersection`, `ST_Relate`, vistas materializadas. En ArcGIS: geoprocesos de análisis espacial, weighted overlay, zonal statistics. En RustGIS: herramientas de geoprocesamiento y simbología. Carga la skill específica del entorno.

## 10. Conflictos territoriales

### 10.1 Qué es un conflicto

El libro contrapone **capacidad de acogida** con la **situación actual y las tendencias**, las previsiones de planeamiento y las afecciones legales. Un conflicto es una discordancia entre:

- lo que el territorio puede acoger (capacidad);
- el uso actual o previsto;
- las tendencias de ocupación;
- las previsiones de planes sectoriales;
- la clasificación/calificación urbanística;
- las afecciones legales y riesgos.

No confundir con **amenaza**: la amenaza es un proceso natural potencialmente dañino (prospectiva sobre degradaciones), previa a la capacidad; el conflicto surge al comparar capacidad y realidad/previsiones (cap. IV, §3.15; fig. IV.39).

### 10.2 Tipos de conflicto

- **Sobrecarga**: la propuesta o la tendencia supera la capacidad (p. ej., urbanización en zona de conservación).
- **Sobreprotección**: se protege más que lo que la capacidad exige; puede ser un conflicto menor, pero afecta el aprovechamiento y los derechos.
- **Incompatibilidad/disfuncionalidad** entre actividades.
- **Riesgo**: actividades expuestas a amenazas o que incrementan vulnerabilidad.
- **Déficit de accesibilidad/servicios**.
- **Contradicción normativa o de competencias**.
- **Desigualdad territorial** (acceso a servicios, empleo, calidad ambiental).
- **Deforestación/degradación** vs capacidad y servicios ecosistémicos.

### 10.3 Gravedad

La gravedad de un conflicto de capacidad frente al uso/plan:
- aumenta con el **valor de conservación** del suelo;
- aumenta con la **diferencia** entre capacidad y propuesta;
- aumenta con el **grado de compromiso** adquirido;
- aumenta con la **irreversibilidad** y el coste de corrección;
- disminuye con la posibilidad de mitigar/compensar de forma verificable.

Valora la gravedad de forma explícita y localízala. No clasifiques todo como "crítico" ni todo como "leve".

### 10.4 Productos

- Mapa de conflictos: polígonos/áreas con tipo, gravedad, actividad, unidad, causa, propuesta; o coropletas por unidades con conteo de conflictos.
- Tabla/ficha de conflictos: ID, descripción, ubicación, agentes, causas, efectos, gravedad, evolución, fuentes, propuesta de solución.
- Integración en el **árbol de problemas** y en la matriz DAFO.
- Relación con instrumentos de gestión disponibles.

### 10.5 Registro de conflictos no resueltos

Si un conflicto no se puede resolver con la información o el marco disponible, no lo escondas: deja constancia de la decisión pendiente, los actores implicados y el mecanismo previsto. Un plan puede proponer una categoría condicionada o un régimen transitorio.

## 11. Riesgos

- **Peligrosidad**: severidad y probabilidad de un fenómeno.
- **Exposición**: personas y bienes en el área afectable.
- **Vulnerabilidad**: porcentaje de pérdida esperable; puede ser humana, económica, estructural, ambiental.
- **Riesgo anual**: el libro cita la forma general `R = P · E · V` (P: probabilidad anual de excedencia; E: exposición; V: vulnerabilidad, tanto por uno). Verifica las definiciones y unidades de cada estudio; no mezcles metodologías.
- **Estrategias de mitigación**: anti-peligrosidad (obras), anti-exposición (ordenación territorial), anti-vulnerabilidad (diseño, preparación) y evacuación/alerta (temporal).
- **Tipos**: inundación, movimientos en masa, sismicidad, vulcanismo, erosión, incendios, expansividad, subsidencia, entre otros; añade los relevantes según el país.
- **Escala**: el plan da orientación; los estudios de detalle y diseño corresponden a proyecto.
- **Cartografía**: mapas de peligro por fenómeno, exposición, vulnerabilidad y riesgo; síntesis; zonas de exclusión/condicionamiento; no uses el riesgo como si fuera una categoría de ordenación sin decisión.

## 12. Salidas cartográficas y verificación

Mínimo:

- Mapa de unidades de integración.
- Mapas de valoración/fragilidad.
- Capas de capacidad por actividad.
- Capa sintética de capacidad y matriz-leyenda.
- Mapas de impacto y aptitud (si se usaron).
- Mapa de conflictos.
- Mapas de amenazas/riesgo.
- Tablas de matrices y ficha de métodos.

Verifica:

- [ ] Cada matriz tiene todas las unidades y todas las actividades de la lista.
- [ ] Los códigos están en el dominio; "NA" no sustituye "sin dato".
- [ ] La capa y la matriz se corresponden; conteo cruzado.
- [ ] El mapa sintético tiene una regla de agregación explícita.
- [ ] Los riesgos se superponen como condicionantes.
- [ ] El informe documenta modelo, pesos, umbrales, fuentes y limitaciones.
- [ ] Las decisiones que se apartan de la capacidad están justificadas.
- [ ] El lenguaje distingue capacidad (diagnóstico), propuesta (categoría), norma (texto) y conflicto (comparación).

## 13. Piezas de un anexo de capacidad

Un anexo técnico de capacidad debería incluir:

1. Objetivo y ámbito.
2. Metodología (modelo elegido y justificación).
3. Fuentes de datos (tabla con fecha/escala/CRS).
4. Unidades de integración y valoración.
5. Lista de actividades.
6. Matrices (impacto/aptitud, capacidad, mapa-leyenda).
7. Reglas de cruce y umbrales.
8. Pesos y panel de expertos (si aplica).
9. Resultados cartográficos.
10. Conflictos detectados.
11. Limitaciones e incertidumbre.
12. Recomendaciones para el plan.

# Cartografía especializada de ordenamiento territorial

Este es el núcleo operativo de la skill. Su objetivo es producir **mapas que decidan**: cada producto debe tener una pregunta, una escala, una unidad de análisis, una leyenda y un uso institucional definidos. No es un manual de software; para QGIS/ArcGIS/GDAL usa las skills y herramientas del entorno.

## 1. "Un mapa = una pregunta"

Antes de abrir el SIG, escribe la **ficha de mapa** (usa `templates/ficha-mapa.md`):

1. **Código y título** (p. ej. `D14-CAP-01`).
2. **Fase** del plan (diagnóstico, prospectiva, propuesta, normativa, EAE, seguimiento).
3. **Pregunta de decisión**: ¿qué debe decidir el lector con este mapa?
4. **Lector**: técnico, concejal, ciudadanía, comité de aprobación, tribunal.
5. **Ámbito y escala**: nivel territorial, escala de salida, tamaño de hoja.
6. **Unidad de análisis**: unidad de integración, municipio, cuenca, rejilla, parcela, asentamiento.
7. **Variable y clasificación**: categorías, umbrales, fuente y año.
8. **Mensaje principal** en una frase.
9. **Producto**: mapa de síntesis, mapa temático, mapa normativo, atlas, visor web.
10. **Estado**: diagnóstico, avance, propuesta o norma vigente.

Si la "pregunta" no se puede formular, probablemente no se necesita un mapa: puede bastar una tabla, un gráfico o un párrafo. Evita mapas decorativos.

## 2. Familia de mapas de una serie territorial

Una serie coherente suele tener estas familias. No todas son obligatorias; el catálogo debe indicar cuáles son esenciales, cuáles complementarias y cuáles no solicitadas.

| Código | Familia / mapa | Fase | Pregunta típica | Escala típica de salida |
|---|---|---|---|---|
| **C00** | Contexto, límites, localización, recuadro regional | Todas | ¿Dónde está el ámbito y cómo se inserta en su contexto? | 1:100.000-1:1.000.000 |
| **C01** | Base topográfica / ortofoto / hidrografía / red vial | Todas | ¿Cuál es el soporte físico y qué elementos estructurantes se ven? | Según nivel; no más detalle que la fuente |
| **D10** | Unidades de integración / ambientales / de síntesis | Diagnóstico | ¿Cómo se organiza el medio físico en unidades operativas? | 1:50.000-1:10.000 |
| **D11** | Valoración del medio físico | Diagnóstico | ¿Qué unidades tienen mayor valor de conservación? | Igual que D10 |
| **D12** | Amenazas y riesgos (por tipo y síntesis) | Diagnóstico | ¿Dónde hay que evitar exposición o reducir vulnerabilidad? | Igual o mayor; puede requerir detalle 1:25.000 |
| **D13** | Paisaje, visibilidad y fragilidad | Diagnóstico | ¿Qué paisaje se percibe, desde dónde y qué es frágil? | 1:50.000-1:10.000 |
| **D14** | Capacidad de acogida (por actividad, síntesis, matriz-leyenda) | Diagnóstico | ¿Qué usos admite cada unidad, con qué límites? | Igual que D10 |
| **D15** | Conflictos territoriales | Diagnóstico | ¿Dónde la capacidad, el uso actual, la ley o las previsiones chocan? | 1:50.000-1:10.000 |
| **S20** | Población, densidad, dinámica, estructura | Diagnóstico | ¿Dónde, cuánta y cómo es la población? | 1:100.000-1:10.000 |
| **S21** | Actividades económicas, usos y especialización | Diagnóstico | ¿Qué actividades se localizan dónde y con qué relación? | 1:50.000-1:10.000 |
| **S22** | Sistema de asentamientos, jerarquía, áreas de servicio | Diagnóstico y propuesta | ¿Qué núcleos estructuran el sistema y qué servicios ofrecen? | 1:100.000-1:25.000 |
| **S23** | Canales de relación: red, accesibilidad, flujos | Diagnóstico y propuesta | ¿Cómo se conecta el sistema y a qué dan acceso las redes? | 1:100.000-1:25.000 |
| **S24** | Afecciones legales, propiedad/tenencia, planes vigentes | Diagnóstico | ¿Qué límites y gravámenes condicionan el territorio? | 1:50.000-1:10.000 |
| **I30** | Modelo territorial actual | Integración | ¿Cuál es la estructura, funcionamiento e imagen actual? | 1:100.000-1:10.000 |
| **I31** | Problemas y conflictos (localización) | Integración | ¿Dónde se manifiestan los problemas y con qué relación causa-efecto? | 1:50.000-1:10.000 |
| **I32** | Potencialidades y recursos subaprovechados | Integración | ¿Dónde hay recursos ociosos y qué actividades podrían aprovecharlos? | 1:50.000-1:10.000 |
| **F40** | Escenarios tendencial / óptimo / concertación | Prospectiva | ¿Qué pasaría si no se actúa y qué futuros son deseables/viables? | 1:100.000-1:25.000 |
| **P50** | Modelo territorial objetivo (imagen objetivo) | Planificación | ¿Cuál es la estructura territorial deseada y hasta qué horizonte? | 1:100.000-1:10.000 |
| **P51** | Categorías de ordenación del medio físico | Planificación | ¿Qué categorías y niveles de uso se proponen? | 1:50.000-1:10.000 |
| **P52** | Uso primario del suelo / modelo de ordenación | Planificación | ¿Qué uso característico se asigna a cada zona? | Igual que P51 |
| **P53** | Sistema objetivo de asentamientos | Planificación | ¿Qué jerarquía, funciones y áreas de servicio se proponen? | 1:100.000-1:25.000 |
| **P54** | Canales de relación, movilidad e infraestructuras | Planificación | ¿Qué redes, nodos y conexiones se proponen? | 1:100.000-1:25.000 |
| **P55** | Programa de intervención, proyectos y prioridades | Planificación / gestión | ¿Qué actuaciones, dónde, en qué plazo y con qué responsable? | Según proyecto/actuación |
| **N60** | Normativa: categorías y condicionantes superpuestos | Normativa | ¿Qué se permite, se condiciona o se prohíbe en cada zona? | Igual que P51 |
| **N61** | Condicionantes y riesgos superpuestos | Normativa | ¿Qué limitaciones adicionales se sobreponen a la categoría? | Igual o mayor |
| **E70** | Objetivos/efectos/medidas de EAE | EAE | ¿Qué efectos significativos se prevén y qué medidas se adoptan? | Según plan; 1:100.000-1:25.000 |
| **G80** | Seguimiento e indicadores | Gestión | ¿Qué se mide, dónde y con qué línea base? | Según ámbito |

Las familias no son rígidas: en planes pequeños se pueden fusionar; en planes regionales se separan. Lo importante es que el **catálogo** exista y que cada mapa tenga una pregunta y un estado.

## 3. Escalas, precisión y unidad mínima de mapeo

### 3.1 Escala de trabajo según nivel (libro, cap. III, §2.4)

| Nivel | Escala |
|---|---|
| Estatal | 1:1.000.000 a 1:100.000 |
| Regional/autonómico | 1:100.000 a 1:50.000 |
| Subregional/comarcal/supramunicipal | 1:50.000 a 1:10.000 (característica 1:25.000) |
| Local | 1:25.000 a 1:5.000 (característica 1:10.000) |
| Particular | 1:5.000 a 1:1.000 |
| Por debajo | Nivel de proyecto |

La escala de salida debe ser coherente con el nivel y con la fuente. Si la fuente es 1:50.000, no publiques un mapa "1:10.000" como si tuviera ese detalle; puedes ampliar la escala de dibujo, pero debes declarar que la precisión sigue siendo la de la fuente y generalizar/evitar falsa precisión.

### 3.2 Regla de la unidad mínima de mapeo (MMU) **[ampliación operativa]**

En el papel, 1 mm equivale a `S/1000` metros (si la escala es 1:S). La unidad mínima de mapeo es el área más pequeña que se representa de forma fiable; una convención extendida es que no baje de ~2-4 mm² en el mapa impreso. Con `a = 2` mm:

| Escala | 1 mm en el terreno | 4 mm² en el terreno | MMU orientativa (a=2 mm) |
|---|---|---|---|
| 1:1.000.000 | 1.000 m | 4.000.000 m² | 400 ha |
| 1:250.000 | 250 m | 250.000 m² | 25 ha |
| 1:100.000 | 100 m | 40.000 m² | 4 ha |
| 1:50.000 | 50 m | 10.000 m² | 1 ha |
| 1:25.000 | 25 m | 2.500 m² | 0,25 ha |
| 1:10.000 | 10 m | 400 m² | 0,04 ha |
| 1:5.000 | 5 m | 100 m² | 0,01 ha |
| 1:1.000 | 1 m | 4 m² | 0,0004 ha |

Fórmula: `MMU_ha = a² × S² / 10¹⁰`, con `a` en mm y `S` el denominador de la escala. Es una convención, no una norma universal: adáptala al objeto del plano, a la calidad de los datos y a la ley aplicable. Lo importante es **declarar** la unidad mínima y no representar como polígono válido lo que es menor que ella (se puede generalizar, agregar o marcar como "no representable").

La escala no es la precisión: un mapa a 1:25.000 hecho con datos 1:100.000 sigue teniendo la incertidumbre del dato original. Documenta:

- escala nominal de cada fuente;
- exactitud posicional (si se conoce);
- fecha y método de captura (GPS, fotointerpretación, digitalización, LiDAR);
- tolerancia de la base;
- tamaño mínimo de polígono/área y de ancho de línea.

## 4. Sistema de referencia y geodesia

1. **Identifica el CRS oficial/de trabajo** del ámbito y de cada fuente. Guárdalo en los metadatos.
2. **Trabaja en un CRS métrico** para áreas, distancias, buffers, pendientes y reconciliación de superficies. Un CRS geográfico (grados) no sirve para medir áreas ni distancias con rigor.
3. **No mezcles CRS**: reproyecta explícitamente, documenta el método y la transformación de datum. Dos capas "en el mismo lugar" en pantalla pueden no estarlo en la realidad.
4. **Descriptores**: nombre del CRS, EPSG, datum, unidades. Incluye el CRS en el mapa y en el pie de las tablas de áreas.
5. **Áreas grandes o transzonales**: si el ámbito cruza husos o supera el alcance de una proyección, usa una proyección equivalente/geodésica adecuada y declara el método. No midas superficies con una proyección conforme sin decir que es aproximado.
6. **Reproyección**: conserva la fuente original; crea una capa derivada; no edites la original. Verifica el extent tras reproyectar.
7. **Datos de terceros**: respeta el datum y la precisión; no "corrijas" coordenadas sin evidencia.

Ejemplo operativo (hipótesis, no norma): en República Dominicana, si la entidad no fija otro sistema, un CRS métrico UTM 19N (p. ej. EPSG:32619, WGS 84 / UTM 19N) suele cubrir el ámbito; úsalo como hipótesis declarada y verifica el datum y el CRS oficial exigido por la autoridad. No afirmes que un CRS es "el oficial" sin comprobarlo.

## 5. Datos, capas y modelo de datos

### 5.1 Capas mínimas por familia

**Base:**

- límites administrativos y del ámbito (oficiales; con fecha y fuente);
- hidrografía (ríos, quebradas, lagos, humedales, cuencas);
- red vial y ferroviaria, puertos/aeropuertos;
- ortofoto, imagen satelital, hillshade y curvas de nivel (si ayudan; no saturen);
- asentamientos y edificaciones (si existen y están actualizados);
- límites de cuencas y unidades de paisaje.

**Diagnóstico:**

- unidades de integración con ID y atributos;
- factores del medio físico (clima, geología, geomorfología, suelos, cobertura/vegetación, fauna/hábitats, hidrología, paisaje);
- amenazas, exposición, vulnerabilidad, riesgo;
- valoración y fragilidad;
- población y actividades (normalizadas);
- asentamientos, infraestructura y flujos;
- afecciones legales.

**Propuesta y norma:**

- categorías de ordenación (código, categoría, subcategoría, nivel de uso);
- uso primario del suelo;
- condicionantes superpuestos;
- sistema objetivo de asentamientos y canales;
- programas/proyectos;
- límites de la propuesta y del ámbito.

### 5.2 Esquema de atributos sugerido

Nombres de campos en ASCII, sin espacios, en minúsculas; el texto de la leyenda puede estar en español. Ejemplo:

| Capa | Campos mínimos |
|---|---|
| `unidades_integracion` | `uid`, `nombre`, `tipo`, `area_ha`, `geom`; opcional: `valor_eco`, `valor_pais`, `valor_prod`, `valor_func`, `valor_cult`, `descripcion`, `fuente`, `fecha`, `version` |
| `capacidad` | `uid`, `unidad_id`, `actividad`, `clase` (V/Cs/Cl/EIA/I/NA), `puntaje`, `justificacion`, `fuente` |
| `capacidad_capa` | `uid`, `unidad_id`, `actividad`, `clase`, `area_ha`; una capa por actividad o combinación documentada |
| `matriz_capacidad` | `unidad_id`, `unidad`, columnas por actividad con código; tabla independiente |
| `amenazas` | `aid`, `tipo`, `nombre`, `periodo_retorno`, `severidad`, `fuente`, `fecha` |
| `riesgo` | `rid`, `tipo`, `nivel`, `metodo`, `fuente`, `fecha` |
| `conflictos` | `cid`, `tipo`, `descripcion`, `unidad_id`, `actividad`, `gravedad`, `fuente`, `geom` |
| `categorias_ordenacion` | `cid`, `codigo`, `categoria`, `subcategoria`, `nivel_uso`, `norma_ref`, `area_ha`, `fuente`, `version`, `geom` |
| `condicionantes` | `cod`, `tipo`, `descripcion`, `norma_ref`, `fuente`, `fecha`, `geom` |
| `proyectos` | `pid`, `nombre`, `programa`, `subprograma`, `costo`, `plazo`, `responsable`, `estado`, `geom` |
| `indicadores` | `iid`, `unidad_id`, `indicador`, `valor`, `anio`, `unidad`, `fuente` |

Reglas:

- **ID estable** y no reutilizado; no dependas del orden de filas.
- Unidades de superficie en **ha** y documenta el CRS de medida; redondea coherentemente.
- Códigos de categoría y de actividad en una **tabla de dominio**; no escribas variantes ("Agrícola", "agricola", "AGRICOLA") en el mismo campo.
- Guarda la fecha de datos y el origen de cada capa.
- Separa **datos fuente**, **derivados** y **propuesta**. No mezcles en una misma capa la categoría propuesta y la capacidad diagnóstica.
- No guardes en la misma capa de categorías los condicionantes (riesgos, afecciones): son capas superpuestas.

## 6. Simbología y leyendas

### 6.1 Jerarquía visual

1. **Base**: gris/tonos claros, hidrografía en azul suave, relieve en sombreado muy tenue.
2. **Variable temática**: colores/patrones más saturados, sin competir con la base.
3. **Etiquetas**: texto legible, con halo; solo lo necesario.
4. **Anotaciones**: cartelas, flechas, notas; con moderación.

Reglas prácticas:

- No más de **5-7 clases principales** por variable; si hay más, agrupa o usa subcategorías y patrones. Un mapa normativo con 30 colores diferentes es ilegible: usa familias de color + código/label.
- La **leyenda** debe estar ordenada según la lógica (de mayor a menor protección, de más a menos capacidad, de nivel superior a inferior, o alfabética si no hay orden).
- Usa **color + trama + etiqueta**; no dependas solo del color. Evita rojo/verde como único contraste; prueba con simulación de daltonismo.
- Usa la misma paleta y clasificación en toda la serie. Si cambias una paleta, documenta la razón y reexporta toda la serie.
- No uses un degradado continuo para categorías legales ni un arcoíris para datos ordenados.

### 6.2 Paleta orientativa para categorías de ordenación

Los nombres de categorías son **ejemplos genéricos del libro (cap. VI)**; adáptalos al marco legal local. La paleta es una propuesta de trabajo; prevalece la identidad oficial del plan o del organismo.

| Grupo | Categoría de ejemplo | Color hex | Trama | Código |
|---|---|---|---|---|
| Conservación | Preservación estricta | `#14532D` | sólida | C1 |
| Conservación | Conservación activa | `#2E7D32` | sólida | C2 |
| Conservación | Recuperación / mejora | `#86EFAC` | diagonal | C3 |
| Explotación | Uso forestal | `#4D7C0F` | sólida/points | E1 |
| Explotación | Uso agrícola | `#EAB308` | sólida | E2 |
| Explotación | Uso ganadero | `#C8B560` | sólida | E3 |
| Explotación | Uso minero/extractivo | `#8D6E63` | diagonal | E4 |
| Explotación | Esparcimiento/recreo | `#2DD4BF` | puntos | E5 |
| Expansión | Uso urbano/industrial/terciario | `#DC2626` | sólida | X1 |
| Sin vocación definida | Suelo sin vocación de uso definida | `#9CA3AF` | sólida | N1 |
| Agua | Cuerpos y cursos de agua | `#2B8CBE` | sólida | W1 |

**Condicionantes y riesgos** se superponen como capas independientes: por ejemplo, trama roja/naranja para áreas con amenaza, borde violeta para afecciones legales, trama azul para inundación. No los pintes como categorías de ordenación, salvo que el plan los integre expresa y legalmente en una categoría.

### 6.3 Capacidad de acogida y modelos

El libro (cap. IV, §3.10-3.14) propone tres formas de representar la capacidad:

1. **Capas de capacidad por actividad** (una por actividad).
2. **Capa sintética** que resume los "niveles de uso" que caben.
3. **Matriz de capacidad como leyenda** del mapa de unidades de integración; es la representación más completa porque muestra, para cada unidad, los usos vocacionales, compatibles e incompatibles.

Códigos de la matriz:

| Código | Significado |
|---|---|
| **V** | Vocacional: uso/actividad propiciado, coincidente o no con el actual; el área es apta para ello. |
| **Cs** | Compatible sin limitaciones. |
| **Cl** | Compatible con limitaciones (informe, dictamen, licencia favorable del organismo competente). |
| **EIA** | Sometido a Evaluación de Impacto Ambiental en la fase de proyecto. |
| **I** | Incompatible: grave quebranto de valores ecológicos, productivos o paisajísticos. |
| **NA** | No aplica / no tiene sentido en esa unidad. |

En los modelos de **impacto/aptitud** (cap. IV, §3.11-3.13):

- **Impacto**: efecto de la actividad sobre la unidad; escalas del tipo `+2` muy positivo a `-2` muy negativo, con `-∞` excluyente, o de 1 a 5 (muy baja a muy alta).
- **Aptitud**: medida en que la unidad cubre requisitos locacionales y de funcionamiento de la actividad; escalas similares.
- **Capacidad** = cruce de rangos de impacto y aptitud según una regla explícita (fig. IV.28), con umbral excluyente. La capacidad alta surge de alta aptitud + bajo impacto negativo (o alto positivo).

Convenciones del libro:

- Para **impacto**, más intenso/oscuro cuanto más negativo; más claro para los positivos.
- Para **aptitud**, colores claros/suaves para las clases más positivas y oscuros al disminuir; la aptitud excluyente, negro.
- Para **capacidad**, manchas blancas/claras para la mayor capacidad y color más intenso al disminuir.
- Para **riesgo**, superponer las amenazas y riesgos como sobrecargas si no se integraron en el cálculo.

Estas convenciones son útiles, pero no son un estándar obligatorio. Si usas otra paleta, mantén la lógica y **explica la escala en la leyenda**. No uses una rampa verde-rojo sin declarar que el verde no es "bueno" y el rojo "malo" en todos los contextos; en capacidad y riesgo, el color debe estar anclado a la definición.

### 6.4 Leyendas obligatorias

Cada mapa debe llevar:

- **Título** (plan, ámbito, nombre del mapa, año/horizonte, código).
- **Leyenda** completa: clases, códigos, colores, tramas, símbolos; no remitir a una leyenda ausente.
- **Escala** numérica y gráfica; **norte** (o indicación de orientación); **CRS/datum**.
- **Fuentes** con fecha y escala; **elaboración** y **fecha/versión**.
- **Nota de estado**: diagnóstico, propuesta, norma vigente, avance.
- **Notas** sobre unidades, clasificación, generalización, datos faltantes y limitaciones.
- **Número de hoja** y total si es una serie.
- Para mapas normativos: **código de zona** y referencia a la norma/matriz.
- Para mapas de capacidad: **matriz** o resumen de códigos y regla de lectura.

### 6.5 Etiquetas y textos

- Etiqueta las unidades/categorías con nombre o código legible; no saturar.
- Usa halos en etiquetas sobre fondos complejos; evita texto de menos de ~6 pt en impresión; prueba al tamaño final.
- No pongas texto sobre texto; usa leader lines o cartelas si es imprescindible.
- Nombres oficiales de lugares y categorías; revisa tildes y errores (los datos suelen venir con variantes).
- Un mapa con más de una idea compite consigo mismo: separa en mapas o usa un recuadro de detalle.

## 7. Composición y layout

### 7.1 Elementos de una hoja

- **Cuerpo del mapa** ocupando la mayor parte, con el ámbito completo.
- **Título y subtítulo** (claros, jerárquicos).
- **Leyenda** ordenada, al lado o en panel; no tapar el territorio.
- **Escala gráfica** y numérica; **norte**; **CRS**.
- **Localizador/recuadro** de contexto si el ámbito es local o insular.
- **Fuentes, fecha, autor, versión**.
- **Notas** y advertencias.
- **Número de hoja** si es serie.
- **Sello/estado** (borrador, avance, aprobado, norma vigente) cuando corresponda.

### 7.2 Formatos y plantillas

- **A4/A3 horizontal**: memoria, talleres, participación; mapas temáticos de lectura.
- **A1/A0**: planos de ordenación, exposición, norma; mayor detalle y leyenda extensa.
- **A4/A3 vertical**: ámbitos alargados, perfiles, mapas de corredor.
- **Atlas**: portada, índice, mapas de contexto, series, fichas, glosario; numeración continua; mismo layout.
- **Mapa de varias hojas**: hoja de índice, solapes, bordes, norte y escala en cada hoja; evitar cortar unidades en el borde sin continuidad.

Buenas prácticas de layout:

- Deja márgenes generosos y un bloque de título/leyenda alineado.
- Usa una **rejilla** o plantilla común para toda la serie; no cambies de posición elementos entre hojas sin razón.
- La leyenda debe ser legible: no uses más de ~2-3 columnas si la hoja lo permite; jerarquiza por nivel o grupo.
- El mapa debe poder leerse en blanco y negro si se imprime así; usa tramas.
- Usa fuentes con licencia y con soporte de caracteres; incrusta o convierte fuentes en el PDF si es necesario.
- Deja espacio para el cajetín oficial si la entidad lo exige.

## 8. Series, atlas y comparabilidad

- **Misma extensión** para comparar mapas de la misma familia (escenarios, años, escenarios). Si un mapa necesita otra extensión, decláralo y usa un recuadro.
- **Misma escala** y clasificación; si cambias una, dilo en la leyenda y en la comparación.
- **Misma paleta** para la misma categoría en toda la serie. Los mapas de escenarios son comparables solo si comparten categorías y escala.
- **Numeración** y **catálogo**: el usuario debe poder citar `P51-CAT-03` sin ambigüedad.
- **Índice de mapas** con título, fase, estado, archivo, fecha y versión.
- **Control de versiones**: no sobrescribas un mapa aprobado sin conservar versión. Usa `v01`, `v02` y una nota de cambios.
- **Consistencia temporal**: no mezcles en un mismo mapa datos de años muy distintos sin advertirlo; si lo haces, justifica.

## 9. Flujo de trabajo SIG (resumido)

1. **Definir ficha** (pregunta, escala, unidad, estado).
2. **Inventariar datos**: capas, fuentes, fechas, escalas, CRS, licencias, calidad.
3. **Preparar**: reproyectar, recortar al ámbito, corregir geometrías, normalizar atributos, unir tablas, convertir unidades.
4. **Construir la variable**: clasificar, calcular áreas/densidades, agregar a la unidad, aplicar matrices.
5. **Estilar**: simbología, etiquetas, leyenda, transparencias.
6. **Componer**: layout, mapa principal, localizador, título, escalas, fuentes.
7. **QA**: verificar geometría, atributos, leyenda, contenido, escala, ortografía, exportación.
8. **Exportar**: PDF vectorial para entrega; PNG/JPG para revisión; GeoTIFF/COG para ráster; mantener editable.
9. **Documentar**: ficha, metadatos, catálogo, informe de QA y registro de versiones.
10. **Revisar con el cliente/equipo** y corregir.

Para análisis de QGIS, ArcGIS Pro/ArcMap, RustGIS, GDAL, PostGIS, GeoPandas y web, consulta `09-ecosistema-herramientas-glosario.md` y carga las skills correspondientes.

## 10. Cartografía específica por tipo de producto

### 10.1 Unidades de integración

- Polígonos con ID, nombre y atributos; sin huecos ni solapes.
- Ficha por unidad: geomorfología, suelos, vegetación, usos, valores, fragilidad, problemas, fuentes.
- Base para valoración, capacidad, conflictos y categorías.
- Representa los límites con línea fina; no satures con etiquetas si hay muchas unidades; usa códigos y una tabla.
- Si usas cuadrícula, declara tamaño de celda y regla de asignación (mayoría, valor máximo, etc.); el tamaño debe ser coherente con la escala y la heterogeneidad.

### 10.2 Capacidad de acogida

- Genera, en este orden: capas por actividad → capa sintética → matriz-leyenda.
- El mapa de unidades acompañado de la matriz es la representación más fiel de la "lectura" del medio.
- No pintes "capacidad" como un único semáforo si hay múltiples actividades. Si haces una síntesis, declara la regla de agregación y el umbral.
- Superpón riesgos/condicionantes como capas independientes.
- Verifica que cada celda/unidad de la matriz coincide con la capa; si una actividad no tiene datos, usa "no evaluado" y explícalo, no "no aplica" por defecto.

### 10.3 Conflictos

- Compara capacidad con:
  - uso actual;
  - clasificación/calificación urbanística vigente;
  - previsiones de planes sectoriales;
  - tendencias de ocupación;
  - afecciones legales y riesgos.
- Tipos de conflicto (ejemplos):
  - uso/previsión que **supera** la capacidad;
  - **sobreprotección** (protección mayor que la requerida; conflicto menor pero relevante);
  - **incompatibilidad** entre actividades;
  - **déficit** de infraestructura/servicios;
  - **riesgo** no internalizado;
  - **contradicción** entre planes/competencias.
- Mapa: geometría del conflicto, severidad, actividad, unidad, causa, propuesta. Acompaña con tabla/fichas.
- Los conflictos alimentan el árbol de problemas y la planificación de medidas. No los ocultes para hacer un mapa "limpio".

### 10.4 Riesgo

- Mapas separados de peligrosidad, exposición, vulnerabilidad y riesgo; síntesis con método explícito.
- Usa unidades/retornos y fuentes; no mezcles escalas.
- El mapa de riesgo es un **condicionante**, no una categoría de ordenación; se superpone.
- En el plan: restricciones, áreas de expansión condicionada, medidas de mitigación, monitoreo.
- Para proyectos: no sustituyas un estudio de riesgo detallado; el plan da orientación.

### 10.5 Asentamientos y canales

- Círculos proporcionales (población/importancia) + símbolos de funciones; no abuses del tamaño.
- Jerarquía con clases explícitas y justificación (población + funciones + accesibilidad).
- Áreas de servicio: isocronas o buffers de red; documenta velocidades, tiempos y red.
- Flujos: grosor o color proporcional; leyenda de intervalo; indicar dirección y año.
- Redes: jerarquía, estado, capacidad; no dibujes todas las vías con el mismo grosor.
- Mapa de modelo objetivo: distingue **existente**, **mejorado** y **propuesto**; no ocultes lo existente por lo propuesto.

### 10.6 Mapa normativo

- Debe ser claro, estable y apto para la interpretación jurídica. Evita ambigüedades cromáticas y gradientes.
- **Categoría** (zona) y **condicionante** (superpuesto) separados; el mapa de normativa particular se apoya en la matriz categoría-actividad.
- Códigos legibles y estables; referencia al articulado.
- No incluyas zonificación "indicativa" sin marcarla como tal; no presentes una propuesta como norma aprobada.
- Para la matriz, consulta `templates/matriz-normativa.csv`. Reglas del libro para la normativa particular (cap. VI, §6.1): definición de la categoría y referencia cartográfica, criterio general, actividades propiciadas, aceptables (autorizables) con/sin limitaciones, sometidas a EIA y prohibidas.
- Los condicionantes superpuestos se cartografían con tramas y norma complementaria (p. ej. riesgo, afecciones).
- Comprueba que la zonificación cubre todo el ámbito (sin vacíos) y no se solapa; la suma de superficies debe coincidir con el ámbito (salvo agua/mar y exclusiones justificadas).

### 10.7 EAE y seguimiento

- Línea base ambiental, factores, objetivos, alternativas, efectos significativos, medidas, seguimiento.
- Mapas: áreas sensibles, restricciones, efectos previsibles, medidas, puntos de monitoreo.
- Distingue efectos del plan de efectos de proyectos (EIA); no dupliques.
- En seguimiento: mapa de estaciones/muestreo, indicadores georreferenciados, línea base, año de comparación. Ver `07-prospectiva-evaluacion-gestion.md`.

### 10.8 Cartografía para participación

- Mapas simples, con pregunta clara; leyendas en lenguaje llano; no más de 5-7 clases; sin jerga.
- Usa mapas de papel/tabletas, pegatinas, dibujo, cartografía participativa; registra fecha, grupo y resultados.
- Web maps si hay recursos: zoom, leyenda, escala, localizador, capas conmutables, formulario; accesible y rápido; no expone datos sensibles.
- Deja claro qué es información oficial y qué es aporte ciudadano.

### 10.9 Arbolado urbano y sombra

- La unidad de diagnóstico es el tramo de calle, si es posible por acera y conectado a cruces; la unidad de autorización es el punto o superficie que se inspecciona. No cartografíes una decisión de plantación solo a escala de barrio.
- Separa mapas de **necesidad** (déficit de sombra, exposición, vulnerabilidad/uso) de los de **factibilidad** (restricciones, servicios, suelo, accesibilidad). El mapa de necesidad no concede permiso.
- Si sintetizas con un índice multicriterio (D/E/V/F), publica pesos, normalización, restricciones previas y escenarios de sensibilidad; no lo presentes como probabilidad ni como beneficio monetario.
- Representa la factibilidad como APTO / CONDICIONAL / NO APTO, con las condiciones pendientes documentadas. Un condicional no está autorizado.
- El método, los datos y las trampas están en `16-arbolado-urbano-y-zonas-urbanas.md`; plantillas en `templates/arbolado-urbano-*`.

## 11. Control de calidad cartográfico

Aplica `templates/checklist-qa-cartografia.md`. Como mínimo:

### Geometría y datos

- [ ] CRS correcto y uniforme; extent del ámbito; unidades coherentes.
- [ ] Sin geometrías nulas, vacías, inválidas, duplicadas o fuera del ámbito.
- [ ] Topología de la zonificación: sin huecos, solapes ni "slivers" (o justificados).
- [ ] Suma de áreas por categoría ≈ área del ámbito (con tolerancia y explicación de agua/mar).
- [ ] Códigos de atributos dentro del dominio; sin variantes; sin nulos inesperados.
- [ ] Unidades de integración con ID y topología; sin solapes/huecos.
- [ ] Capas de riesgo y condicionantes separadas de las categorías.
- [ ] Matriz y capa consistentes: cada combinación unidad-actividad se puede recontar.
- [ ] Los datos faltantes se marcan; no se confunden con cero.

### Leyenda y simbología

- [ ] Cada clase de la leyenda tiene datos y viceversa.
- [ ] La leyenda incluye códigos y descripciones; orden lógico.
- [ ] Colores/tramas accesibles; no depende solo del color; probado en gris.
- [ ] La simbología coincide con la variable (categórica vs continua).
- [ ] No hay símbolos de más o de menos.
- [ ] Las categorías de la leyenda son las mismas que las del texto normativo.
- [ ] La escala y la orientación son correctas.

### Contenido y edición

- [ ] Título, subtítulo, código, horizonte, fecha y versión.
- [ ] Fuentes con fecha y escala; nota de estado.
- [ ] Etiquetas legibles; sin solapes ni truncamientos; ortografía revisada.
- [ ] Escala gráfica y numérica; norte; CRS.
- [ ] Localizador/recuadro si aplica.
- [ ] No hay recortes indebidos, elementos fuera de la hoja o márgenes insuficientes.
- [ ] Se lee en el tamaño final y en blanco y negro.

### Coherencia con el plan

- [ ] El mapa responde a la pregunta de la ficha.
- [ ] Las categorías y códigos coinciden con la normativa y la matriz.
- [ ] Los conflictos no se ocultan; los supuestos se declaran.
- [ ] Las propuestas que se desvían de la capacidad están justificadas.
- [ ] No se confunde diagnóstico, propuesta y norma vigente.
- [ ] Las cifras de superficie/indicadores coinciden con la memoria y las tablas.

### Entrega

- [ ] Editable (QGIS/ArcGIS/GPKG) + PDF; PNG si se solicita.
- [ ] Metadatos y catálogo actualizados; nombres de archivo versiónados.
- [ ] Registro de cambios y responsable.
- [ ] Fuente de cada capa enlazada o documentada.
- [ ] Licencias de datos respetadas.

## 12. Metadatos, trazabilidad y reproducción

Cada capa y cada mapa deberían tener metadatos (ISO 19115 o el perfil que exija la entidad):

- título, resumen, palabras clave;
- CRS, extensión, escala, resolución;
- fuente, fecha de los datos, método de captura;
- calidad/exactitud, limitaciones;
- procesamiento y transformaciones (lineage);
- restricciones de acceso/uso y licencia;
- autor, contacto, fecha de publicación/versión;
- estado (borrador, revisado, aprobado).

Prácticas reproducibles:

- Guarda el proyecto editable y el geoproceso (modelo, script, cuaderno) con versión del software.
- Anota parámetros (tamaño de celda, pesos, umbrales, distancia de buffer, periodo de retorno).
- Separa insumos, derivados y salidas; no sobrescribas insumos.
- Usa nombres sin espacios/acentos para archivos y capas; documenta la nomenclatura.
- Empaqueta: proyecto + datos + catálogo + fuentes + QA + README + licencias.

## 13. Errores frecuentes

1. **Convertir la capacidad de acogida en zonificación sin decisión política**: la capacidad es diagnóstico.
2. **Omitir la matriz de capacidad** y dejar un mapa de colores sin explicación.
3. **Un mapa con demasiadas variables** y leyendas ilegibles.
4. **Mezclar capas de diagnóstico, propuesta y condicionantes** en una sola.
5. **Escala falsa**: fuente 1:100.000 presentada como 1:10.000 sin advertencia.
6. **CRS sin declarar**, o áreas calculadas en grados.
7. **Categorías con colores rainbow** o paletas inconsistentes entre hojas.
8. **No verificar topología** de la zonificación: huecos, solapes, slivers.
9. **Clasificación de conteos absolutos con coropleta** (debe normalizarse).
10. **Fuentes/leyendas desactualizadas** que no coinciden con el texto.
11. **Ocultar conflictos o datos faltantes** para "mejorar" el mapa.
12. **Falta de metadatos y versión**; no se puede reproducir ni auditar.
13. **Mapas de riesgo sin escala/retorno** y sin distinción entre amenaza y riesgo.
14. **Confundir porcentaje/área**; calcular superficies en grados o sin CRS métrico.
15. **Imprimir sin probar legibilidad** a tamaño final (textos diminutos, leyendas cortadas).
16. **Usar mapas como adorno** sin pregunta de decisión.

## 14. Entrega de una serie

Paquete mínimo:

```
01_editable/        proyecto SIG (.qgz/.aprx/.mxd) + GPKG + estilos
02_export/          PDF (serie), PNG de revisión, TIFF/COG si aplica
03_metadatos/       fichas de mapa, catálogo, metadatos, QA, registro de versiones
04_fuentes/         o referencia documentada a las fuentes (no duplicar datos restringidos)
05_web/             si aplica: visor, WMS/WMTS, tiles, documentación
README.txt          descripción, cómo abrir, CRS, licencias, contacto
```

Nomenclatura sugerida: `OT_<ambito>_<codigo>_<tema>_v<NN>_<AAAAMMDD>.<ext>`. Sin espacios; ASCII; evitar nombres que cambien de sentido. En el catálogo, asocia cada código a su archivo y estado.

## 15. Aplicación a República Dominicana

Esta sección no sustituye los estándares anteriores: los aterriza en el marco del PMOT/IDSU y del PNOT. El detalle está en `10` a `14`.

### 15.1 Capas y códigos

- Parte de la **foto aérea actualizada** y del listado de mapas base de la Herramienta 6 (guía 2016), actualizando fuentes a IGN, ONE, MEPyD, MMARN, INDRHI, INAPA, MOPC, MITUR, MISPAS, MINERD, CODOPESCA, Energía y Minas, etc.
- Usa los **21 códigos** de información sugerida:
  - **AMB-01…AMB-08** (ambiental): relieve/suelo, hidrología, minería, biodiversidad, costa, clima, amenazas, áreas protegidas;
  - **SE-01…SE-05** (socioeconómico): población, condiciones de vida, actividades, patrimonio, organización social;
  - **ESP-01…ESP-08** (espacial): división político-administrativa, asentamientos, polos, infraestructura, servicios/equipamiento, espacio público, patrimonio natural/monumental, vivienda.
- La correspondencia con los 7 sistemas de la guía 2023 y con las familias C/D/S/I/F/P/N/G de esta skill está en `13-rd-codigos-mapas.md`.
- Plantillas: `templates/codigos-informacion-rd.csv` y `templates/catalogo-mapas-base-rd.csv`.

### 15.2 Nomenclatura legal en el mapa

- **Clasificación**: urbano, urbanizable, no urbanizable (art. 33). Sin PMOT solo urbano/no urbanizable, salvo plan supramunicipal.
- **Calificación**: urbanizado, agropecuario, forestal, minero, costero-marino, servicios especiales, áreas protegidas (art. 40).
- **Tipos de uso urbanizado**: residencial, comercial, institucional, turístico, recreativo, industrial, mixto (art. 41).
- **Agropecuario**: seis tipos del art. 49 (ver `14`).
- No uses "rural" como sinónimo de "no urbanizable" sin aclaración (art. 112). **Industrial** no es una calificación separada: es un tipo de uso urbanizado (art. 41.6), aunque la guía 2016 lo listara aparte.
- El mapa de **zonificación de usos preferentes** del PMOT no es el mapa de capacidad de acogida ni el mapa de categorías del libro; es la propuesta normativa local.

### 15.3 Mapas base y productos del PMOT

- **Base**: límites oficiales (IGN/IDERD) y validados; división político-administrativa; ortofoto; hidrografía; red vial; curvas de nivel; asentamientos; equipamientos y servicios; límites urbanos; áreas protegidas; riesgos. Para localizar las fuentes y servicios de estas capas, consulta `15-fuentes-datos-publicos.md`; verifica siempre CRS, fecha y licencia.
- **Diagnóstico**: 7 sistemas (o los ítems del nivel), análisis externo, FODA, matriz de problemas, mapa de problemas; mapas temáticos con su fuente.
- **Prospectiva**: escenarios tendencial/deseable/factible y visión; mapas de escenario.
- **PMOT**: clasificación y calificación; zonificación de usos preferentes; alineaciones y rasantes; normativa de edificación/urbanización; planes especiales/parciales; equipamientos, red vial y transporte; densidades, alturas y parámetros; patrimonio.
- **Implementación**: POA, proyecto/prioridades, seguimiento; mapas de autorizaciones, proyectos y estado del municipio.
- **IDSU**: plano topográfico con curvas cada 5 m; perímetro del suelo urbano georreferenciado; alineaciones y rasantes; memoria justificativa.

### 15.4 Estilo de referencia: mapas del PNOT

Los mapas 1-3 del PNOT (imágenes en `references/assets/`) son un ejemplo de composición y metadatos:

- Título y subtítulo; leyenda; escala numérica y gráfica; norte; rejilla de coordenadas; recuadro de localización; cajetín con fuentes, edición y cartografía.
- **WGS 1984 / UTM 19N**; edición/publicación 12/12/2024; fuentes IGN, MOPC, ONE y MEPyD.
- Usa el mismo rigor: CRS, escala, fuentes, fecha y leyenda. Pero recuerda: son mapas de **política nacional**, no planos municipales ni parcelarios.

### 15.5 Documentos y datos de referencia

- `references/assets/pnot-mapa1-bienestar.png`
- `references/assets/pnot-mapa2-conservacion.png`
- `references/assets/pnot-mapa3-competitividad.png`
- `references/assets/pmot-niveles-p28.png`
- `references/assets/pmot-niveles-p29.png`
- `references/fuentes-rd/` (texto completo) y `scripts/buscar_rd.py`.
- No uses los mapas PNOT como base cartográfica; son imágenes de referencia y de baja resolución.

## 16. Orquestación con skills y herramientas

- **Diseño de mapas**: `cartography-geoviz` (consulta obligada antes de diseñar o revisar un mapa de usuario), `thematic-mapping-methods`, `cartographic-symbology-and-styling`, `cartographic-typography-and-labeling`, `color-theory-and-palettes`, `advanced-map-layouting`, `multiscale-map-design`, `map-qa-and-export`.
- **CRS**: `coordinate-systems-and-crs`, `qgis-core-coordinate-systems`.
- **QGIS**: `qgis-map-workflow`, `qgis-impl-print-layouts`, `qgis-processing-toolbox`, `qgis-syntax-pyqgis-api`, `qgis-impl-vector-analysis`, `qgis-impl-raster-analysis`, `qgis-impl-georeferencing`, `qgis-core-data-providers`.
- **ArcGIS/ArcMap**: `arcgis-pro-automation` y las herramientas MCP disponibles; para ArcMap, `mcp__arcmap__*` si están cargadas.
- **RustGIS**: herramientas `mcp__rustgis__*`.
- **Datos y análisis**: `gdal`, `geopandas`, `postgis-spatial-sql`, `duckdb-spatial`, `spatial-statistics`, `terrain-hydrology`, `flood-susceptibility-map`, `network-accessibility-analysis`, `mcda-suitability-analysis`, `remote-sensing-analysis`.
- **Auditoría**: `existing-project-audit`, `map-qa-and-export`.
- Si una skill no está disponible en la sesión, usa la sección equivalente de esta skill y herramientas generales; no inventes resultados.

## 17. Pregunta final antes de entregar

- ¿El mapa permite decidir algo concreto?
- ¿Un técnico que no participó puede reproducirlo con la leyenda, ficha y metadatos?
- ¿Un concejal o un ciudadano puede entender el mensaje?
- ¿La norma y las categorías se leen sin ambigüedad?
- ¿La belleza del mapa no está ocultando un problema de datos o de decisión?

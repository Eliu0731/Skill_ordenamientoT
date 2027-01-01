# 16. Zonas urbanas: arbolado, sombra y priorización multicriterio

**Referencia:** Martínez Gaitán, Óscar (2027). *¿Dónde plantar el próximo árbol? Modelos
multicriterio de decisión urbana*. **LAM OS® Technical Papers**, 005, enero de 2027, v1.0.
LAMOSTP-005-2027. LOS ÁRBOLES MÁGICOS®. 11 pp.

El PDF y el texto extraído están en `references/fuentes-urbanas/` (ver
`ORIGEN.md` para autoría, cita y derechos). Es un **paper metodológico de un tercero**,
no un estándar oficial ni una norma municipal.

> **Alcance:** propuesta metodológica para situar árboles y priorizar intervenciones.
> Los pesos, umbrales, costes y puntuaciones de ejemplo son **sintéticos**; no constituyen
> una calibración universal. El documento no reporta resultados empíricos de VISAR® ni de
> LAM OS®. Las referencias normativas son españolas/europeas: adáptalas a la jurisdicción.
>
> **Idea que gobierna:** un mapa de necesidad no concede permiso de plantación. Hay que
> separar **necesidad** (dónde hacen falta beneficios), **factibilidad** (dónde puede vivir
> un árbol) y **decisión presupuestaria** (qué cartera ejecutar).

## 1. Fundamento y decisión

- Los árboles aportan sombra y evapotranspiración, pero el efecto depende de la copa, el
  agua disponible, el contexto construido, el clima y la hora. No cabe aplicar una
  reducción térmica fija por árbol (p. 3).
- La evidencia de desigualdad entre cobertura arbórea, renta y temperatura es contextual
  (estudio de ciudades de EE. UU.); no se extrapola automáticamente a cualquier ciudad.
- La regla **3-30-300** (Konijnendijk, 2023) es una orientación de planificación, no una
  garantía de sombra peatonal ni un requisito legal municipal automático. Distingue:
  - ver árboles desde una vivienda;
  - contar árboles en un radio;
  - acceder a una zona verde por una red de itinerarios practicables.
- La **evaluación multicriterio espacial** organiza alternativas, atributos, preferencias
  y restricciones; es una ayuda a la decisión, no una decisión autónoma.
- El Reglamento (UE) 2024/1991, art. 8, fija objetivos de superficie verde urbana y
  cobertura de copas en ámbitos y escalas específicos; no localiza cada árbol. Los
  indicadores locales no deben confundirse con los exigidos por la norma.
- Indicadores distintos: árboles plantados (actividad), copa establecida, supervivencia y
  sombra que alcanza lugares de uso humano, en condiciones definidas. Deben medirse y
  comunicarse por separado (p. 3).

## 2. Unidad espacial y datos

- **Unidad de diagnóstico:** tramo de calle, preferiblemente diferenciado por acera y
  conectado a cruces. Cada tramo debe tener identificador estable, longitud, geometría,
  fecha de datos y vínculo a posibles emplazamientos.
- Si faltan geometrías peatonales, el eje viario es solo un sustituto provisional.
- **Unidad de autorización:** punto o superficie concreta de plantación, comprobada sobre
  el terreno. No es lo mismo que el tramo.
- La tabla de datos y controles de calidad del paper (p. 4) incluye:

| Capa | Uso / resolución o unidad | Control de calidad |
|---|---|---|
| Inventario / copa | Árbol, m² de copa y estado | Fecha, precisión, árboles ausentes |
| Ortoimagen / LiDAR | Copa, edificios, alturas y geometría | Año de vuelo, oclusiones, contraste local |
| Sentinel-2 | Vegetación y humedad relativa; bandas de 10/20 m | Nubes, estación, píxeles mixtos |
| Red peatonal | Aceras, cruces, accesos; metros y minutos | Continuidad real y accesibilidad |
| Clima y exposición | Hora, radiación, temperaturas, geometría de sombra | Resolución y tipo de temperatura |
| Demografía / uso | Datos agregados; equipamientos y demanda | Representatividad, privacidad, fecha |
| Servicios y suelo | Redes, propiedad, subsuelo, riego, hidráulica | Confirmación del gestor y visita |

- **No confundas temperatura superficial con temperatura del aire o confort humano.**
- **NDVI** es un indicador espectral de vegetación; no identifica por sí solo número de
  árboles, especie, volumen de suelo o sombra.
- **NDMI** usa infrarrojo de onda corta de menor resolución nativa que el rojo; si se
  remuestrea, hay que etiquetarlo.
- La sombra y las geometrías compactas pueden ocultar arbolado.
- Conserva fuente, licencia, fecha, resolución, CRS y transformación de cada capa. Las
  ausencias se registran como **desconocido**, nunca como cero por defecto (p. 4).

## 3. Factibilidad: cribado no compensable

El paper propone dos etapas (p. 5):

1. delimitar el área de búsqueda e identificar restricciones determinantes;
2. comparar los emplazamientos técnicamente posibles.

Si falta información, la alternativa queda **pendiente de inspección**, no como apta.
Un mapa de necesidad no compensa una incompatibilidad física.

| Control no compensable | Comprobación antes de autorizar |
|---|---|
| Uso y titularidad | Compatibilidad urbanística, acceso, permiso y gestión del espacio |
| Accesibilidad y seguridad | Continuidad, anchura y condiciones del itinerario; visibilidad y cruces |
| Infraestructuras | Servicios aéreos/enterrados, drenaje y distancia a elementos sensibles |
| Suelo y agua | Espacio radicular útil, compactación, drenaje, disponibilidad hídrica, posibilidad de implantación |
| Copa adulta | Compatibilidad de especie, porte, edificios, circulación, mantenimiento y clima futuro |
| Arbolado existente | Evitar pérdida injustificada y daños a raíces; conservar primero si es viable |

**Tres salidas:** **APTO** (condiciones críticas comprobadas), **CONDICIONAL** (requiere
inspección, dato o adaptación de diseño) y **NO APTO** (incompatibilidad crítica no
resuelta). Una condición pendiente bloquea la autorización, no su estudio.

En España, la **Orden TMA/851/2021** fija condiciones básicas de accesibilidad de espacios
públicos urbanizados; debe comprobarse con normativa autonómica, local, geometría real y
circunstancias del proyecto. El modelo no sustituye el proyecto técnico, la autorización
ni la inspección en campo. Fuera de España, aplica la normativa local equivalente.

## 4. Criterios, normalización y pesos

Se propone un conjunto reducido de criterios para no confundir cantidad de variables con
calidad del modelo (p. 6):

| Criterio | Variable indicativa (0–1) | Sentido |
|---|---|---|
| **D · Déficit de sombra** | Proporción sin sombra sobre la ruta en horas críticas | Mayor = mayor necesidad |
| **E · Exposición térmica** | Índice de exposición relativo a un periodo definido | Mayor = mayor necesidad |
| **V · Vulnerabilidad y uso** | Combinación documentada de demanda y vulnerabilidad | Mayor = mayor prioridad |
| **F · Aptitud residual** | Calidad del emplazamiento tras superar restricciones | Mayor = mejor potencial |

- Revisa correlaciones antes de ponderar: déficit de copa, NDVI y temperatura pueden
  representar en parte el mismo fenómeno; agrupa o justifica la aportación adicional.
- Normalización de un indicador de beneficio creciente:

  `n = máx(0, mín(1, (x − L) / (U − L)))`

  `L` y `U` son límites de referencia **fijados antes de comparar**; para criterios
  decrecientes se usa `1 − n`. Si `U = L`, se omite o redefine el criterio y se documenta.
  Si el indicador ya es una proporción, puede no requerir segunda transformación.
- Mantén la escala constante entre fechas cuando quieras medir evolución. Reajustar la
  escala al mínimo y máximo de cada muestra puede alterar prioridades sin que cambie la
  calle.
- Documenta la agregación espacial: una media de distrito puede ocultar un cruce
  desprotegido.
- Combinación lineal ponderada:

  `P = wD·D + wE·E + wV·V + wF·F`, con pesos no negativos que suman 1.

  `P` es un índice **ordinal/comparativo** bajo las hipótesis adoptadas; `P = 0,80` no
  significa probabilidad de éxito del 80% ni beneficio monetario equivalente.
- **Un índice compensatorio solo es válido después de aplicar las restricciones no
  compensables.** Los pesos son preferencias explícitas y revisables, no constantes
  ecológicas.

## 5. Ejemplo reproducible y sensibilidad

**Datos sintéticos** (pp. 7–8). Tres alternativas aptas; D-04 queda excluida por conflicto
de servicios no resuelto (no recibe prioridad).

| Alternativa | D | E | V | F | Coste hipotético |
|---|---:|---:|---:|---:|---:|
| A · Escolar | 0,90 | 0,80 | 0,85 | 0,60 | 2.400 € |
| B · Intercambio | 0,65 | 0,90 | 0,95 | 0,80 | 2.800 € |
| C · Paseo | 0,70 | 0,55 | 0,45 | 0,95 | 1.900 € |

Escenario base: `wD = 0,35`, `wE = 0,25`, `wV = 0,25`, `wF = 0,15`. El coste no forma
parte del índice y se incorpora después como restricción presupuestaria.

- A: `0,8175`; B: `0,8100`; C: `0,6375`.
- A supera a B por **0,0075**; el margen es insuficiente para afirmar superioridad robusta:
  debe abrir una comparación de escenarios, no cerrar la decisión.
- C combina menor necesidad en E/V y mejor aptitud residual.

**Sensibilidad:** mismos candidatos, indicadores y restricciones; solo cambian los pesos.

| Escenario | Pesos D/E/V/F | A | B | C | Primero |
|---|---|---:|---:|---:|---|
| Base | 35 / 25 / 25 / 15 | 0,8175 | 0,8100 | 0,6375 | A |
| Equidad | 25 / 25 / 35 / 15 | 0,8125 | 0,8400 | 0,6125 | B |
| Aptitud | 25 / 20 / 15 / 40 | 0,7525 | 0,8050 | 0,7325 | B |

El intercambio de posiciones A/B no es incertidumbre estadística: es cambio de preferencias.

**Datos incompletos:** si V de A es desconocido, no se asigna cero. Con las otras
puntuaciones, P queda entre **0,6050 y 0,8550** al variar V de 0 a 1; el intervalo contiene
el valor base de B. El tramo A requiere datos adicionales antes de una prioridad
inequívoca, o una comparación parcial explícita. En una aplicación real se pueden variar
conjuntamente pesos, error de capas y supuestos de crecimiento/supervivencia, con
intervalos justificados; registrar frecuencia de pertenencia al conjunto de prioridades y
cambio de rango. Si dos opciones son indistinguibles, conviene un grupo de prioridad
compartida.

## 6. De la puntuación a la cartera

- El presupuesto, la capacidad de mantenimiento, la continuidad de itinerarios y la
  distribución territorial se deciden conjuntamente. Sumar índices presupone escala
  comparable y beneficios independientes.
- Si dos árboles sombrean la misma superficie en el mismo horario, el beneficio combinado
  se estima por la **unión** de sus áreas de influencia, no por suma ciega.
- Con presupuesto hipotético de 4.500 € (p. 9):

| Combinación | Coste | ¿Admisible? | Suma ilustrativa |
|---|---:|---|---:|
| A + B | 5.200 € | No | 1,6275 |
| A + C | 4.300 € | Sí | 1,4550 |
| B + C | 4.700 € | No | 1,4475 |
| A / B / C por separado | ≤ 2.800 € | Sí | ≤ 0,8175 |

A + C maximiza la suma de índices entre combinaciones asequibles bajo la hipótesis
simplificadora de igual unidad de beneficio e independencia; no es una optimización de
beneficios físicos reales. El rango individual A–B–C no implica elegir A y B.

- Una formulación más completa incorpora variables binarias de elección, presupuesto
  plurianual, costes de establecimiento y conservación, recursos hídricos, objetivos
  mínimos por zona y dependencias con movilidad.
- Evalúa diversidad de especies y adaptación climática sobre la cartera completa, con
  información sanitaria y disponibilidad real de planta.
- Compara la nueva plantación con alternativas: ampliar alcorques, mejorar condiciones
  edáficas, conservar copa madura, cambiar pavimentos o instalar sombra temporal.
- La sombra a medio plazo se estima desde el escenario de copa futura y la probabilidad de
  establecimiento; una plantación reciente no aporta de inmediato la sombra de un adulto.
- El éxito debe ligarse al **beneficio obtenido y mantenido**, no solo al número de
  nuevas plantaciones ni al gasto ejecutado.

## 7. Implantación, validación y seguimiento

Flujo conceptual propuesto (p. 10); no acredita que las funciones estén habilitadas ni
implica resultados medidos:

1. **Leer** — VISAR®: capas de diagnóstico, tramos, calidad y déficit.
2. **Comprobar** — restricciones, candidatos, inspección y compatibilidad.
3. **Decidir** — índices, escenarios, incertidumbre y selección de cartera.
4. **Gestionar** — LAM OS®: registro, programación y seguimiento.

**Validación antes de implantar:** contrastar cobertura y sombra simulada en una muestra
estratificada de tramos, por tipología urbana y disponibilidad de datos; registrar hora
solar, fecha, meteorología, geometría y método de observación; evaluar error absoluto de
fracción sombreada, discordancia de accesibilidad y falsos aptos; fijar criterios de
aceptación con el municipio antes de observar resultados; comparar las prioridades con
una regla simple (por ejemplo, solo déficit de copa) para estimar la utilidad adicional.

**Después de plantar:** conservar coordenadas y fecha, especie, tamaño, desviaciones
respecto al diseño, riego y mantenimiento; revisar establecimiento, mortalidad y cobertura
a intervalos acordados; medir sombra y uso en condiciones comparables con la línea base.
Las diferencias no demuestran causalidad por sí solas: cambios de clima, movilidad o
entorno pueden exigir controles adicionales.

**Gobernanza:** publicar versiones, pesos, exclusiones, calidad de datos y resultados de
revisión; cualquier excepción al orden propuesto debe quedar motivada y fechada.

## 8. Cómo usarlo en esta skill

- Úsalo para **arbolado urbano, sombra, infraestructura verde y priorización de
  plantaciones**; no lo uses como método general de zonificación territorial.
- Antes de puntuar: define la unidad de diagnóstico y la unidad de autorización; aplica el
  cribado de restricciones no compensables; documenta datos y ausencias.
- Usa el índice solo después del cribado. Si faltan datos, declara la incompletitud, no
  rellenes con cero.
- Presenta la sensibilidad de pesos y la cartera, no solo un ranking.
- Adapta la normativa: la Orden TMA/851/2021 y el Reglamento (UE) 2024/1991 son
  españoles/europeos. Para República Dominicana u otro país, verifica accesibilidad,
  arbolado, patrimonio, uso del suelo y competencias municipales.
- Para el contexto de datos y servicios, consulta `15-fuentes-datos-publicos.md` y la
  subskill de fuentes. Para la decisión multicriterio general, `07-prospectiva-evaluacion-gestion.md`.

Plantillas: `templates/arbolado-urbano-candidatos.csv` (registro de candidatos) y
`templates/arbolado-urbano-escenarios.csv` (pesos de ejemplo).

## 9. Referencias citadas

1. Ziter, C. D., Pedersen, E. J., Kucharik, C. J. y Turner, M. G. (2019). Scale-dependent interactions between tree canopy cover and impervious surfaces reduce daytime urban heat during summer. *Proceedings of the National Academy of Sciences*, 116(15), 7575–7580. https://doi.org/10.1073/pnas.1817561116
2. McDonald, R. I. et al. (2021). The tree cover and temperature disparity in US urbanized areas: Quantifying the association with income across 5,723 communities. *PLOS ONE*, 16(4), e0249715. https://doi.org/10.1371/journal.pone.0249715
3. Konijnendijk, C. C. (2023). Evidence-based guidelines for greener, healthier, more resilient neighbourhoods: Introducing the 3-30-300 rule. *Journal of Forestry Research*, 34, 821–830. https://doi.org/10.1007/s11676-022-01523-z
4. Malczewski, J. (2006). GIS-based multicriteria decision analysis: a survey of the literature. *International Journal of Geographical Information Science*, 20(7), 703–726. https://doi.org/10.1080/13658810600661508
5. Unión Europea (2024). Reglamento (UE) 2024/1991 del Parlamento Europeo y del Consejo, de 24 de junio de 2024, relativo a la restauración de la naturaleza, art. 8. https://eur-lex.europa.eu/eli/reg/2024/1991/oj
6. Copernicus Data Space Ecosystem. *Sentinel-2: documentación de productos y resolución espacial*. Consulta: enero de 2027. https://documentation.dataspace.copernicus.eu/Data/Sentinel2.html
7. España (2021). Orden TMA/851/2021, de 23 de julio, de condiciones básicas de accesibilidad y no discriminación para el acceso y la utilización de los espacios públicos urbanizados. BOE. https://www.boe.es/buscar/act.php?id=BOE-A-2021-13488

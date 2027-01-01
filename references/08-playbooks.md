# Playbooks de trabajo

Recetas paso a paso para las tareas más frecuentes. Usa la referencia indicada para el detalle conceptual; aquí está la secuencia operativa.

## Playbook 0 — Encuadre del encargo

**Objetivo:** evitar producir el mapa equivocado.

1. Identificar país, jurisdicción, tipo de plan, norma y órgano competente.
2. Delimitar ámbito, nivel y escala de trabajo; obtener límites oficiales.
3. Definir horizonte temporal y propósito (diagnóstico, plan, norma, EAE, seguimiento).
4. Identificar productos esperados y formato de entrega.
5. Hacer inventario rápido de datos: capas, fuentes, escalas, CRS, fechas, licencias, calidad.
6. Identificar vacíos y riesgos de datos.
7. Proponer un plan de trabajo con hitos y productos; confirmar con el usuario si algo es ambiguo.
8. Cargar las referencias y skills necesarias.

**Salida:** ficha de encargo (1 página): ámbito, escala, norma, horizonte, equipo, datos, productos, supuestos, riesgos.

**Preguntas clave si falta información:** ¿qué debe decidir el lector con el mapa?, ¿qué escala?, ¿qué año?, ¿qué norma?, ¿qué nivel administrativo?, ¿qué formato?, ¿hay datos georreferenciados?, ¿hay cartografía previa?

**No hacer:** asumir país o ley; inventar límites; empezar el layout sin datos; usar escalas no soportadas.

---

## Playbook 1 — Diagnóstico territorial integral

**Objetivo:** interpretar el sistema territorial, no solo inventariar.

1. **Encuadre** (Playbook 0).
2. **Prediagnóstico**: problemas, potencialidades, actores, fuentes; definir estilo y alcance.
3. **Organizar la información** en cinco subsistemas: medio físico, población/actividades, asentamientos, canales, legal/institucional.
4. **Validar y homogeneizar** datos: CRS, escala, fechas, unidades, definiciones. Documentar vacíos.
5. **Diagnóstico del medio físico**:
   - inventario por factores o prospección integrada;
   - unidades de integración (D10);
   - valoración (D11);
   - riesgos (D12);
   - paisaje/fragilidad (D13);
   - capacidad de acogida y matriz (D14);
   - conflictos (D15).
6. **Diagnóstico socioeconómico**: población, actividades, asentamientos, canales; mapas S20-S24.
7. **Marco legal e institucional**: afecciones, normas, instituciones, capacidad de gestión.
8. **Diagnóstico integrado**: modelo territorial actual (I30), problemas (I31), potencialidades (I32), riesgo síntesis, DAFO, instrumentos disponibles, capacidad de intervención; contexto exterior.
9. **Participación**: talleres/entrevistas para validar problemas y potencialidades; documentar.
10. **Síntesis**: informe ejecutivo + cartografía + fichas + indicadores.
11. **QA**: coherencia entre capas, tablas, texto y mapas.
12. **Próximo paso**: preparar prospectiva/objetivos.

**Salida mínima:** memoria de diagnóstico, mapa de unidades, mapas de capacidad/riesgo/conflictos, modelo territorial actual, mapa de problemas, DAFO, base de datos georreferenciada.

**Control:** que el diagnóstico responda "cómo es, cómo funciona, qué problemas/riesgos/potencialidades tiene, qué capacidad tiene y hacia dónde tiende".

---

## Playbook 2 — Mapa de unidades de integración

**Objetivo:** construir la unidad operativa del diagnóstico.

1. Definir criterios: geomorfología, cobertura vegetal, usos del suelo; o criterios de síntesis (valor, problema, oportunidad); o cuadrícula/funcional.
2. Decidir el tipo y tamaño de unidad según escala y heterogeneidad. Declarar.
3. Preparar capas: relieve/geología/geomorfología, cobertura/vegetación, usos, hidrografía, imágenes; misma escala/CRS.
4. Superponer/dividir el territorio; si se superponen muchas capas, priorizar factores explicativos y generalizar.
5. Asignar ID único a cada recinto; comprobar topología (sin huecos/solapes).
6. Describir cada unidad: nombre, geomorfología, suelos, vegetación, usos, valores, fragilidad, problemas, fuentes.
7. Valorar (ecológica, científico-cultural, paisajística, funcional, productiva).
8. Cartografiar con paleta que represente el carácter de la unidad; si son demasiadas, usar códigos y tabla.
9. Ficha de mapa (D10) y catálogo.
10. QA.

**Salida:** capa `unidades_integracion` + tabla de fichas + mapa + leyenda + metadatos.

**Trampas:** generar miles de recintos; recintos ilegibles; no describir; confundir unidad con actividad; cambiar límites sin versión.

---

## Playbook 3 — Capacidad de acogida (modelo empírico o GIS)

**Objetivo:** determinar qué usos admite el territorio y con qué condiciones.

1. Unidades de integración y valoración listas (Playbook 2).
2. Lista de actividades a ordenar: existentes, expectantes, exógenas, demandas de la población; añadir las específicas del ámbito.
3. Elegir modelo (ver `05-capacidad-acogida-y-conflictos.md`).
4. **Empírico**:
   - crear tabla: unidades × actividades;
   - rellenar con V/Cs/Cl/EIA/I/NA; justificar;
   - revisar con expertos;
   - cartografiar capas por actividad, capa sintética y matriz-leyenda.
5. **Impacto/aptitud**:
   - matrices de impacto y aptitud por unidad/actividad;
   - regla de cruce; aplicar;
   - riesgos superpuestos.
6. **GIS ponderado**:
   - factores, clases, valores, pesos;
   - `valor_agregado = Σ(w_i·v_i)/Σw_i`;
   - cruzar impacto/aptitud; sensibilidad.
7. Verificar matrices y capas; documentar supuestos.
8. Generar mapas y matriz; incorporar al diagnóstico.
9. Detectar conflictos (Playbook 4).

**Salida:** matrices, capas por actividad, capa sintética, matriz-leyenda, anexo de método.

**Trampas:** confundir V con "uso actual"; usar "NA" para todo lo desconocido; no documentar pesos; convertir la capacidad en zonificación; ignorar riesgos.

---

## Playbook 4 — Conflictos territoriales

1. Reunir: capacidad (D14), uso actual, clasificación urbanística vigente, planes sectoriales, tendencias, afecciones legales, riesgos.
2. Definir tipos y reglas de gravedad.
3. Comparar espacialmente:
   - intersección de usos/previsiones con unidades de capacidad;
   - identificación de usos incompatibles;
   - identificación de riesgos;
   - contradicciones de planes/competencias.
4. Localizar y describir cada conflicto (tabla/ficha con ID, tipo, gravedad, agentes, causas, efectos, propuesta).
5. Cartografiar con símbolos/tramas; no ocultar.
6. Integrar en árbol de problemas y DAFO.
7. Proponer medidas: regulación, condicionamiento, reasignación, programa, gestión, estudio adicional.
8. QA: conflicto vs amenaza; no duplicar; gravedad justificada.

**Salida:** mapa y tabla de conflictos; insumos para el plan.

---

## Playbook 5 — Escenarios

1. Definir horizonte y supuestos (población, economía, clima, política, tecnología).
2. Diagnóstico y bases: modelo actual, capacidad, conflictos, potencialidades, DAFO.
3. **Tendencial**: proyectar usos, población, asentamientos, canales, estado legal, instituciones.
4. **Ideal**: aplicar criterios del libro (uso coincidente con capacidad, equilibrio huella-capacidad, sistema policéntrico, etc.).
5. **Concertación**: intermedio viable; negociar con actores.
6. Para cada escenario: mapa de categorías/uso primario (Misma escala y paleta), sistema de asentamientos, canales, demandas de suelo, empleo/población, infraestructura.
7. Verificar coherencia y viabilidad.
8. Evaluar con matriz multicriterio (criterios, pesos, puntuaciones, sensibilidad).
9. Seleccionar la imagen objetivo y justificar.
10. Documentar supuestos, narrativa y datos.

**Salida:** 3 escenarios comparables, mapas, tablas, evaluación, memoria.

**Trampas:** escenarios incomparables; mapas con distinta escala; ideal sin coste; tendencial sin datos; mezclar escenario con propuesta; ocultar incertidumbre.

---

## Playbook 6 — Modelo territorial objetivo y categorías de ordenación

1. Partir del escenario de concertación y del sistema de objetivos.
2. Definir borrador de categorías: niveles (conservación, explotación, expansión), categorías y subcategorías adaptadas a la ley local.
3. Aplicar método sistemático o empírico (ver `06-modelo-territorial-zonificacion-normativa.md`):
   - vocación, compatibilidades, prioridades/pesos, demandas;
   - criterios adicionales (accesibilidad, gestión, propiedad, tendencias, riesgos, afecciones).
4. Resolver casos de vocación múltiple y conflictos; documentar.
5. Cartografiar categorías y uso primario; verificar topología y cobertura.
6. Modelar asentamientos y canales.
7. Integrar en mapa de modelo territorial objetivo.
8. Revisar coherencia con capacidad (desviaciones justificadas).
9. Redactar normativa y matriz.
10. QA.

**Salida:** mapa P50/P51/P52, mapa de asentamientos P53, canales P54, memoria y matriz.

**Trampas:** copiar categorías del libro sin ley local; asignar usos sin demanda; no justificar desviaciones; mapas de categorías con huecos/solapes; no diferenciar diagnóstico de propuesta.

---

## Playbook 7 — Mapa normativo con matriz de usos

1. Partir de las categorías aprobadas y del texto de normativa general/particular.
2. Definir tabla de dominios: categorías, actividades, estados (propiciado, permitido, permitido con condiciones, EIA, prohibido, no aplica).
3. Redactar normas particulares: definición, criterio general, usos y condiciones.
4. Cartografiar categorías con colores/patrones estables; etiquetar códigos de zona.
5. Superponer condicionantes (riesgos, afecciones) con tramas y capa separada; referenciar norma.
6. Generar matriz normativa (usa `templates/matriz-normativa.csv`).
7. Verificar que no hay contradicciones entre el texto, la matriz y el mapa.
8. Verificar cobertura y topología; superficies; códigos.
9. Marcar estado: propuesta / aprobada / vigente.
10. QA.

**Salida:** mapa normativo + riesgos/condicionantes + matriz + texto + catálogo.

**Trampas:** colores ambiguos; categorías sin norma; condicionantes confundidos con categorías; códigos inconsistentes; presentar un borrador como norma vigente.

---

## Playbook 8 — Serie cartográfica / atlas

1. Definir preguntas y productos (catálogo).
2. Ficha de mapa para cada producto (`templates/ficha-mapa.md`).
3. Definir plantilla de layout común: tamaño, márgenes, cuerpo, leyenda, título, cajetín, fuentes, norte, escala, localizador.
4. Definir paleta y tipografía comunes.
5. Preparar capas base y derivadas; versionar.
6. Producir la serie en orden de dependencia; no inventar datos nuevos en el layout.
7. Generar PDF vectorial (mapa y serie), PNGs de revisión; GeoTIFF/COG si aplica.
8. Aplicar QA (`templates/checklist-qa-cartografia.md`) y revisar legibilidad a tamaño final.
9. Empaquetar editables + exportados + metadatos + catálogo + README.
10. Presentar al usuario con índice, hallazgos y limitaciones.

**Salida:** carpeta `01_editable`, `02_export`, `03_metadatos`, `04_fuentes`, `README`.

---

## Playbook 9 — Revisión o auditoría de plan/cartografía existente

1. Reunir: plan, mapas, norma, matriz, GPKG/proyecto, memoria.
2. Verificar alcance: escala, CRS, fecha, versión, fuente.
3. Revisar capas:
   - geometría: CRS, extent, topología, nulos, duplicados;
   - atributos: dominios, códigos, nulos, consistencia;
   - áreas y sumas;
   - leyenda vs datos;
   - estilos y símbolos;
   - layout (título, fuentes, norte, escala, leyenda, localizador).
4. Revisar coherencia con el plan:
   - categorías vs capacidad (desviaciones);
   - matriz vs texto vs mapa;
   - condicionantes superpuestos;
   - conflictos no declarados;
   - indicadores y superficies.
5. Revisar lenguaje y estado (diagnóstico/propuesta/norma).
6. Priorizar hallazgos: crítico, mayor, menor; proponer correcciones.
7. Entregar informe con evidencias (capturas, tablas, listados de IDs) y plan de corrección.

**Salida:** informe de auditoría, lista de correcciones, archivos corregidos si se piden.

**Trampas:** revisar solo estética; no verificar geodatos; juzgar sin leer la norma; no distinguir "faltante" de "no aplica"; corregir datos sin autorización.

---

## Playbook 10 — Cartografía para participación y EAE

**Participación:**

1. Definir la pregunta y el público.
2. Elegir mapa simple (una idea, 5-7 clases), lenguaje llano, leyenda comprensible.
3. Preparar base legible y elementos de taller (mapas impresos, pegatinas, formularios, mapa web).
4. Facilitar el taller; registrar aportes (fecha, grupo, lugar, autor).
5. Digitalizar y contrastar con datos oficiales.
6. Devolver resultados; documentar cómo se incorporaron.

**EAE:**

1. Línea base y áreas sensibles; cartografía.
2. Alternativas y efectos; mapas comparables.
3. Medidas y seguimiento; mapas de estaciones/indicadores.
4. Participación y consulta.
5. Informe e integración en la decisión.

**Trampas:** mapas demasiado técnicos; participación solo consultiva; no registrar; mapas de EAE sin escala; confundir efectos del plan con proyectos.

---

## Playbook 11 — Seguimiento y actualización

1. Tomar indicadores y línea base.
2. Definir metas, señales de alerta y responsables.
3. Diseñar mapa de estaciones, indicadores y proyectos.
4. Fijar periodicidad y formato de reporte.
5. Comparar con la línea base; analizar desviaciones; documentar.
6. Evaluar resultados e impactos; ajustar el plan.
7. Mantener versión y trazabilidad de datos.

**Trampas:** indicadores sin línea base; demasiados indicadores; no asignar responsable; confundir producto con resultado; no usar los resultados para decidir.

---

## Playbook 12 — PMOT o IDSU en República Dominicana

1. **Verifica jurisdicción y nivel**: municipio o distrito; OPU; capacidad técnica; ingresos propios; densidad; cabecera provincial; PMD; población >15.000 (Censo 2010); listas oficiales vigentes. Determina PMOT **General / Básico / Mínimo** o **IDSU Vinculado / Simple** con la tabla de `11-rd-guia-pmot.md`.
2. **Marco vigente**: Ley 368-22, reglamento, guía 2023, PNOT/PRODT si existen, ordenanzas municipales y normativa sectorial. Verifica el estado del **PNOT 2024-2054** (propuesta para consulta) y del reglamento.
3. **Organización**: acuerdo político, equipo técnico, OPU, CDM/CESM, plan de trabajo, plan de participación; si no hay OPU, créala y asigna funciones (guía 2016).
4. **Diagnóstico**:
   - 7 sistemas de la guía 2023 (condicionantes biofísicas, funcionales, uso/ocupación, productividad, movilidad, sociocultural, institucionalidad) y análisis externo;
   - si usas la guía 2016, 7 variables y herramientas 5-9;
   - mapas base de la Herramienta 6 y códigos AMB/SE/ESP; verifica límites IGN y CRS.
5. **FODA, matriz de problemas y diagnóstico integrado**.
6. **Prospectiva y estrategias**: escenarios tendencial/deseable/factible; visión y misión; lineamientos; objetivos; alineación con PNOT/PRODT.
7. **Programación**: proyectos por objetivo, plazos, responsables, coste; matriz de proyectos.
8. **PMOT**: clasificación (urbano/urbanizable/no urbanizable); calificación (7 categorías); zonificación de usos preferentes; normativa de edificación/urbanización; alineaciones y rasantes; patrimonio; equipamientos, red vial y transporte; densidades/alturas/parámetros; planes especiales/parciales. **IDSU**: contenidos mínimos de los arts. 66-67 de la ley.
9. **Ordenanza, permisos y tasas**: siete títulos; tarifas por vocación, solar, tipo de proyecto, ubicación y servicios; OPU.
10. **EAE** y proceso de aprobación: socialización (15 días según guía), revisión técnica MEPyD, aprobación por el órgano local, registro en SNIT; verifica la Ley 107-13.
11. **Implementación**: difusión, actualización de procedimientos, POA, presupuesto, ejecución, seguimiento (autorizaciones, proyectos, estado del municipio), evaluación anual, SISMAP.
12. **QA y entrega**: mapa normativo + matriz + ordenanza + memoria; capas GPKG y editable; PDF; metadatos; catálogo; control de versiones.

**No hacer**: confundir PNOT con PNOT aprobado; usar "industrial" como calificación separada; usar el mapa de capacidad de acogida como zonificación; presentar el IDSU como PMOT; omitir EAE; ignorar la revisión técnica del MEPyD; usar límites no oficiales; copiar los mapas de política del PNOT como zonificación local.

## Playbook 13 — Priorizar arbolado urbano y sombra con MCDA

1. **Pregunta y unidad:** define si buscas sombra en un recorrido, confort térmico, cobertura de barrio o una cartera de plantaciones. Trabaja con tramo de calle y acera; identifica por separado la unidad de autorización (punto o superficie que se inspecciona).
2. **Datos:** inventario y copa, ortoimagen/LiDAR, Sentinel-2 si aporta, red peatonal, clima/exposición, población y uso. Registra fuente, fecha, resolución, CRS y calidad; escribe las ausencias como «desconocido», no como cero.
3. **Cribado de factibilidad:** aplica las restricciones no compensables (uso/titularidad, accesibilidad y seguridad, servicios, suelo y agua, copa adulta, arbolado existente). Clasifica APTO / CONDICIONAL / NO APTO; lo condicional no se autoriza sin cerrar la condición.
4. **Criterios:** calcula D (déficit de sombra), E (exposición térmica), V (vulnerabilidad y uso) y F (aptitud residual). Normaliza con límites fijados y documentados; si un criterio tiene `U = L`, redefínelo u omítelo. Revisa correlaciones entre variables.
5. **Pesos:** acuerda pesos no negativos que sumen 1. Calcula `P = wD D + wE E + wV V + wF F` **solo para alternativas que superaron el cribado**. El índice es comparativo, no una probabilidad.
6. **Sensibilidad:** repite con escenarios de pesos (base, equidad, aptitud…), errores de capa y valores faltantes. Si el orden cambia, comunica el cambio de preferencias; si dos alternativas son indistinguibles, usa un grupo de prioridad compartida.
7. **Cartera y presupuesto:** incorpora costes, mantenimiento y restricciones presupuestarias después del índice. No sumes beneficios que se solapan: estima la unión de sombra. Compara plantar con alcorques, suelo, conservación de copa madura, pavimentos o sombra temporal.
8. **Validación:** contrasta una muestra estratificada antes de implantar; registra hora, fecha, meteorología, geometría y método. Compara con una regla simple para estimar la utilidad del modelo.
9. **Autorización y seguimiento:** verifica el emplazamiento en campo, el proyecto y la normativa local. Registra plantación, especie, tamaño, riego, mantenimiento, establecimiento, mortalidad y sombra a intervalos comparables.

**Salida:** tabla de candidatos, matriz de criterios, pesos y escenarios, ranking o grupos de prioridad, cartera con presupuesto, ficha de validación y registro de seguimiento. Plantillas: `templates/arbolado-urbano-candidatos.csv`, `templates/arbolado-urbano-escenarios.csv`.

**Trampas:** convertir un mapa de necesidad en permiso; puntuar antes de cribar; asignar cero a un dato faltante; sumar sombra duplicada; ocultar los pesos; presentar un cambio de ranking como error estadístico; prometer sombra inmediata; confundir árboles plantados con copa establecida o sombra útil. Ver `references/16-arbolado-urbano-y-zonas-urbanas.md`.

## Árbol de decisión rápida

- ¿Tienes datos georreferenciados confiables? **No** → especifica datos necesarios y trabaja con diagnóstico cualitativo; no dibujes falsa precisión. **Sí** → sigue.
- ¿Es diagnóstico o propuesta? **Diagnóstico** → capacidad, riesgo, conflicto. **Propuesta** → categorías, norma, programa.
- ¿Hay ley local? **No** → pregunta y no inventes; marca el producto como preliminar. **Sí** → verifica jerarquía y efectos.
- ¿Es un plan completo o un producto cartográfico? **Producto** → ficha de mapa + QA. **Plan** → metodología completa.
- ¿El usuario pide un mapa "bonito" para presentación? Mantén rigor; la estética no exime de leyenda, fuentes, CRS y rigor; si no hay datos, decláralo.

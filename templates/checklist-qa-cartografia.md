# Checklist de QA cartográfica

Marca cada punto o justifica por qué no aplica. Adjunta este checklist al paquete de entrega.

## A. Geometría y datos

- [ ] CRS de cada capa identificado y documentado; no hay mezcla de CRS.
- [ ] CRS métrico usado para áreas/distancias/buffers; unidades correctas.
- [ ] Extensión y ámbito coinciden; no hay capas globales/desplazadas.
- [ ] Sin geometrías nulas, vacías, inválidas, duplicadas o fuera del ámbito.
- [ ] Topología de la zonificación: sin huecos, solapes ni slivers no justificados.
- [ ] Suma de áreas por categoría ≈ área del ámbito (diferencia y explicación).
- [ ] Unidades de integración sin huecos/solapes; ID únicos.
- [ ] Atributos en dominio; sin variantes de códigos; nulos revisados.
- [ ] Capas de diagnóstico, propuesta, norma y condicionantes separadas.
- [ ] Matriz y capa coherentes; conteo cruzado.
- [ ] Datos faltantes marcados y explicados; no confundidos con cero.
- [ ] Metadatos de fuente, fecha, escala y licencia.

## B. Clasificación y leyenda

- [ ] La variable es la correcta (categórica, ordinal, continua).
- [ ] El método de clasificación es adecuado y está documentado.
- [ ] Leyenda completa: códigos, definiciones, colores, tramas, símbolos.
- [ ] Cada clase de la leyenda tiene datos y viceversa.
- [ ] Orden lógico y legible.
- [ ] Paleta accesible (no solo color; probada en gris; daltonismo).
- [ ] Sin categorías que se confundan visualmente.
- [ ] Misma paleta/clasificación que el resto de la serie.
- [ ] Convenciones de capacidad/impacto/aptitud explicadas.

## C. Mapa y composición

- [ ] Título, subtítulo y código.
- [ ] Horizonte temporal y estado (borrador/avance/propuesta/norma).
- [ ] Escala numérica y gráfica; norte; CRS.
- [ ] Recuadro de localización si aplica.
- [ ] Fuentes con fecha y escala.
- [ ] Elaboración, versión y fecha.
- [ ] Notas y advertencias de interpretación.
- [ ] Número de hoja/total si es serie.
- [ ] Cajetín/plantilla institucional si aplica.
- [ ] Etiquetas legibles, sin solapes; ortografía revisada.
- [ ] Leyenda no tapa el territorio; composición equilibrada.
- [ ] Se lee a tamaño final, en color y en gris.
- [ ] No hay elementos cortados, fuera de página o márgenes insuficientes.

## D. Coherencia con el plan

- [ ] El mapa responde a la pregunta de la ficha.
- [ ] El mensaje es único y visible.
- [ ] Categorías y códigos coinciden con el texto y la matriz normativa.
- [ ] La matriz y el mapa normativo no se contradicen.
- [ ] Condicionantes superpuestos visibles y referenciados.
- [ ] Los conflictos relevantes no se ocultaron.
- [ ] Desviaciones respecto a la capacidad están justificadas.
- [ ] No se confunde diagnóstico con propuesta ni propuesta con norma vigente.
- [ ] Superficies e indicadores coinciden con la memoria.
- [ ] Alternativas/escenarios comparables (misma escala, extensión, clases).

## E. Entrega

- [ ] Proyecto editable (QGIS/ArcGIS) + GPKG.
- [ ] PDF vectorial; PNG si se solicita; GeoTIFF/COG si aplica.
- [ ] Ficha de mapa y catálogo actualizados.
- [ ] Metadatos y registro de versiones.
- [ ] Fuentes/licencias documentadas.
- [ ] README con cómo abrir y usar.
- [ ] Nombres de archivo consistentes.
- [ ] Copia de seguridad/versión anterior si se reemplaza algo.

## F. Revisión final

- [ ] Revisado por una persona distinta de quien elaboró (si es posible).
- [ ] Comentarios resueltos o registrados.
- [ ] Fecha y responsable de la aprobación.

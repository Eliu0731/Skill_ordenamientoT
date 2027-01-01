# Ejemplo: PMOT de nivel Básico, municipio ficticio

**Caso:** municipio de Santa Clara del Yuna (ficticio), República Dominicana.
**Instrumento:** Plan Municipal de Ordenamiento Territorial (PMOT), nivel **Básico**.
**Horizonte:** 2027-2037. Revisión prevista: 2033.
**Estado:** ejemplo pedagógico, no es un plan aprobado y todos los datos son ficticios.

## Cómo recorrer el ejemplo

1. [`01-encuadre.md`](01-encuadre.md): perfil del municipio, justificación del nivel, equipo, alcance y cronograma.
2. [`02-diagnostico.md`](02-diagnostico.md): 7 sistemas, análisis externo, FODA y problemas.
3. [`03-estrategia.md`](03-estrategia.md): escenarios, visión, misión, lineamientos y objetivos.
4. [`04-capacidad.csv`](04-capacidad.csv): matriz de capacidad de acogida (diagnóstico).
5. [`05-zonificacion.csv`](05-zonificacion.csv): categorías propuestas, clasificación y calificación.
6. [`06-matriz-normativa.csv`](06-matriz-normativa.csv): actividades y normas por zona.
7. [`07-catalogo-mapas.csv`](07-catalogo-mapas.csv): serie cartográfica del PMOT Básico.
8. [`08-ficha-mapa-p51.md`](08-ficha-mapa-p51.md): ficha de la zonificación de usos preferentes.
9. [`09-proyectos.csv`](09-proyectos.csv): cartera de proyectos y responsables.
10. [`10-indicadores.csv`](10-indicadores.csv): seguimiento y línea base.
11. [`zonificacion.geojson`](zonificacion.geojson) y [`condicionante-inundacion.geojson`](condicionante-inundacion.geojson): datos geográficos ilustrativos.
12. [`mapa-ejemplo.png`](mapa-ejemplo.png): mapa ilustrativo de la zonificación.

## Idea clave

El ejemplo separa cuatro capas que no deben confundirse:

- **Diagnóstico**: capacidad de acogida y conflictos.
- **Estrategia**: visión, lineamientos y objetivos.
- **Propuesta**: zonificación de usos preferentes.
- **Norma y gestión**: matriz normativa, proyecto y seguimiento.

La zonificación propuesta se apoya en la capacidad, pero también incorpora accesibilidad, riesgo, tendencia de ocupación, patrimonio, viabilidad de servicios y decisión pública. En el ejemplo, la franja de inundación se mantiene como **condicionante superpuesto** sobre las zonas; no es una categoría de ordenación.

## Lectura de la matriz de capacidad

Códigos usados: **V** vocacional; **Cs** compatible sin limitaciones; **Cl** compatible con limitaciones; **EIA** sometido a evaluación de impacto ambiental; **I** incompatible; **NA** no aplica. La matriz es una síntesis metodológica; en un caso real debe documentarse con fichas, fuentes y justificación.

## Mapa ilustrativo

![Mapa de zonificación de usos preferentes del municipio ficticio](mapa-ejemplo.png)

El mapa es un **esquema ilustrativo** elaborado para este ejemplo. No es un producto reglamentario ni tiene validez sobre un territorio real.

## Cómo usar el ejemplo en un caso real

1. Reemplaza los datos ficticios por datos oficiales actualizados (IGN, ONE, MEPyD, MMARN, INDRHI, ministerios, gobierno local).
2. Verifica el nivel del instrumento y los ítems exigidos con la guía PMOT 2023; no asumas que un ejemplo Básico encaja en cualquier municipio.
3. Confirma la clasificación y calificación legal con la Ley 368-22 y la normativa municipal/sectorial.
4. Incorpora EAE, participación, revisión técnica del MEPyD y aprobación por ordenanza.
5. Sustituye las escalas, capas y códigos por los que exija el pliego y la entidad.

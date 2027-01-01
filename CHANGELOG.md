# Changelog

Todos los cambios relevantes de la skill se registran en este archivo.

## [1.1.0] - 2027-01-01

### Añadido

- Subskill `fuentes-datos-publicos` incorporada desde <https://github.com/Eliu0731/Skill_datosgeo_rd>:
  índice propio, cuatro referencias (República Dominicana, mundo base, terreno/clima,
  satélite/naturaleza) y el paquete `fuentes-datos-publicos.skill`.
- Nueva referencia `15-fuentes-datos-publicos.md`, con primeras opciones para RD y mundo,
  reglas de consulta, cita, licencia y estado de los servicios.
- Ruta rápida y sección de fuentes de datos en `SKILL.md`; ejemplos y documentación en el
  README.
- Nota de origen `references/fuentes-datos-publicos/ORIGEN.md`.

### Cambios

- La descripción de la skill ahora incluye las fuentes de datos públicos.
- El README pasa a v1.1.0 y describe la relación entre el corpus legal (`fuentes-rd`) y el
  catálogo de fuentes de datos (`fuentes-datos-publicos`).

### Notas

- La subskill de fuentes no contiene datos: son direcciones, reglas y estados comprobados
  el 1 de enero de 2027. Los servicios pueden cambiar.
- El repositorio de origen no declara una licencia; se conserva la atribución.

## [1.0.0] - 2027-01-01

### Añadido

- Base metodológica de Gómez Orea y Gómez Villarino (2013): marco conceptual, proceso de formulación, diagnóstico territorial, unidades de integración, capacidad de acogida, conflictos, prospectiva, modelo territorial, categorías de ordenación, normativa, EAE y gestión.
- Cartografía especializada: catálogo de mapas, escalas y MMU, CRS, modelo de datos, simbología, leyendas, matrices, layout, QA, metadatos y entrega de series.
- Marco legal, institucional y metodológico de República Dominicana: Ley 368-22, PNOT 2024-2054 (propuesta para consulta), guías PMOT 2016 y 2023, niveles General/Básico/Mínimo, IDSU, planes especiales, SNOT, SNIT, EAE y seguimiento.
- 15 referencias de trabajo (`00` a `14`), 21 códigos de información AMB/SE/ESP, listado de 62 mapas base, clasificación de usos agropecuarios y glosario.
- Corpus de fuentes dominicanas con texto completo extraído de los 8 PDF, índice, manifiesto, índice de artículos de la ley y marcadores del PNOT.
- Imágenes de referencia de los mapas 1-3 del PNOT y de la tabla de niveles del PMOT.
- Plantillas: ficha de mapa, catálogo de mapas, matrices de capacidad y normativa, leyenda orientativa, checklist de QA y catálogos de códigos/mapas base.
- Scripts: `plan_mmu.py`, `check_gpkg.py` y `buscar_rd.py`.
- Ejemplo trabajado de PMOT de nivel Básico, con datos ficticios, diagnóstico, estrategia, capacidad, zonificación, matriz normativa, mapas, proyectos, indicadores, GeoJSON y mapa ilustrativo.
- Documentación de instalación, alcance y limitaciones, fuentes, licencia, aviso de terceros y cómo citar.

### Cambios

- `SKILL.md` con ruta rápida para República Dominicana, playbook PMOT/IDSU, reglas de cartografía y distinción entre diagnóstico, propuesta, norma y gestión.
- README reestructurado para uso público: instalación, ejemplo, alcance, fuentes y licencia.

### Notas

- La versión inicial no incluye el libro completo de Gómez Orea y Gómez Villarino; solo síntesis y citas metodológicas.
- El PNOT 2024-2054 es un documento de consulta, no una norma aprobada.
- Los datos del ejemplo son ficticios.

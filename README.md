# Skill: ordenamiento-territorial

Guía integral de **ordenamiento territorial** y **cartografía especializada** basada en:

**Gómez Orea, Domingo; Gómez Villarino, Alejandro (2013).** *Ordenación Territorial*. 3.ª ed. Madrid: Ediciones Mundi-Prensa.

Ampliada con documentación oficial de **República Dominicana**: Ley 368-22, PNOT 2024-2054 (propuesta para consulta), guías PMOT 2016 y 2023, códigos de mapas y usos agropecuarios.

## Qué contiene

- `SKILL.md` — instrucciones maestras, flujo de trabajo, reglas cartográficas, ruta RD y rutas de lectura.
- `references/` — 15 documentos de trabajo:
  - `00-fuente-y-alcance.md` — obra, cobertura real del PDF, documentación RD, escalas, advertencias.
  - `01-marco-conceptual.md` — sistema territorial, modelo, principios, objetivos.
  - `02-proceso-y-metodologia.md` — fases, equipo, marco legal-institucional, participación.
  - `03-diagnostico-territorial.md` — subsistemas, unidades de integración, diagnóstico integrado.
  - `04-cartografia-territorial.md` — **núcleo**: catálogo de mapas, escalas/MMU, CRS, modelo de datos, simbología, layout, QA, entregables y aplicación RD.
  - `05-capacidad-acogida-y-conflictos.md` — modelos de capacidad, matrices, conflictos, riesgos.
  - `06-modelo-territorial-zonificacion-normativa.md` — imagen objetivo, categorías de ordenación, normativa, programa.
  - `07-prospectiva-evaluacion-gestion.md` — indicadores, DAFO, escenarios, multicriterio, EAE y gestión.
  - `08-playbooks.md` — recetas paso a paso, incluido el playbook PMOT/IDSU en RD.
  - `09-ecosistema-herramientas-glosario.md` — entornos GIS, skills relacionadas y glosario.
  - `10-rd-marco-legal-institucional.md` — Ley 368-22, instituciones, instrumentos, competencias, plazos, régimen de suelo.
  - `11-rd-guia-pmot.md` — guías 2016/2023, niveles General/Básico/Mínimo, IDSU, metodología, herramientas, implementación y seguimiento.
  - `12-rd-pnot-2024-2054.md` — PNOT 2024-2054 (propuesta inicial para consulta), diagnóstico, escenarios, mapas 1-3, políticas.
  - `13-rd-codigos-mapas.md` — 21 códigos AMB/SE/ESP, mapas base, cartografía y estilo PNOT.
  - `14-rd-usos-suelo-agropecuario.md` — art. 49 y clasificación de cultivos dominicanos.
- `references/fuentes-rd/` — **texto completo extraído** de los 8 PDF (Ley, guías, PNOT, nota conceptual, índice comentado, códigos, usos), con `INDICE-FUENTES.md` y `manifest.json`.
- `references/assets/` — imágenes de referencia: mapas 1-3 del PNOT y tablas de niveles del PMOT.
- `templates/` — ficha de mapa, catálogo de mapas, matrices de capacidad y normativa, leyenda orientativa, checklist de QA, `codigos-informacion-rd.csv` y `catalogo-mapas-base-rd.csv`.
- `scripts/` — `plan_mmu.py` (escala/MMU), `check_gpkg.py` (auditoría básica de GeoPackage) y `buscar_rd.py` (búsqueda en el corpus dominicano).

## Uso

En una sesión de DeepSeek Harness, invoca la skill con su nombre:

```text
Usa la skill ordenamiento-territorial para ...
```

La skill se instala en `~/.dsh/skills/ordenamiento-territorial/` (o en `.dsh/skills/` del proyecto). La entrada canónica es `SKILL.md`.

Ejemplos de petición:

- "Haz el diagnóstico territorial de este municipio y propón la serie de mapas."
- "Construye el mapa de unidades de integración y la matriz de capacidad de acogida."
- "Diseña el mapa normativo y la matriz categoría-actividad."
- "Revisa la topología y la coherencia de esta zonificación."
- "Prepara un PMOT de nivel básico para el municipio X (República Dominicana) con los 7 sistemas, FODA y la zonificación de usos preferentes."
- "¿Qué dice la Ley 368-22 sobre la calificación del suelo y quién aprueba el PMOT?"
- "Extrae del PNOT 2024-2054 las políticas de conservación y resiliencia y los mapas de zonificación."
- "Arma el catálogo de mapas base y los códigos AMB/SE/ESP para el diagnóstico municipal."

## Nota sobre la fuente

El PDF del libro de Gómez Orea y Gómez Villarino aportado por el usuario tiene 452 páginas y llega hasta la página impresa 463. No contiene la gestión territorial (pp. 463-478), la EAE (pp. 478-504), el apéndice de Cuenca (pp. 505-534) ni la bibliografía. Las secciones de EAE y gestión de esta skill se completan con práctica estándar y así se indica.

La documentación dominicana se incorporó como texto extraído en `references/fuentes-rd/` y como resúmenes en `10`-`14`. La **Ley 368-22** está vigente; el **PNOT 2024-2054** es una propuesta inicial para consulta y no debe presentarse como plan aprobado; la **guía PMOT 2023** es la versión metodológica actualizada y la de **2016** se conserva por sus herramientas. Verifica reglamento y versiones oficiales.

El libro base y su texto no se distribuyen con la skill. Las referencias a figuras y epígrafes son citas metodológicas.

## Uso de los scripts

```bash
python scripts/plan_mmu.py --scale 25000
python scripts/check_gpkg.py ruta/al/archivo.gpkg
python scripts/buscar_rd.py "nivel básico" --doc guia2023
python scripts/buscar_rd.py --list
```

Los scripts usan solo la biblioteca estándar de Python. `check_gpkg.py` es de solo lectura y no sustituye la validación topológica con GDAL/QGIS/PostGIS. `buscar_rd.py` busca sin distinguir mayúsculas/acentos y cita documento y página del PDF.

## Licencia

MIT para el contenido original de esta skill. El libro de Gómez Orea y Gómez Villarino mantiene sus derechos de autor. Los documentos oficiales dominicanos conservan su condición; los textos extraídos se incluyen como referencia de trabajo y deben citarse con su fuente.

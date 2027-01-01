# Ordenamiento territorial y cartografía especializada

**Skill para DeepSeek Harness · `ordenamiento-territorial` · v1.2.0**

Convierte el método de Gómez Orea y Gómez Villarino (2013) en un flujo de trabajo para diagnosticar, planificar, cartografiar y gestionar territorios. Incluye el marco legal, institucional y metodológico de **República Dominicana** (Ley 368-22, PNOT 2024-2054, guías PMOT 2016 y 2023), con énfasis en cartografía territorial especializada, un catálogo de **fuentes de datos públicos** de República Dominicana y del mundo, y una referencia técnica de **arbolado urbano y sombra** con enfoque multicriterio.

## Alcance y limitaciones

- Es una **guía metodológica y técnica**, no asesoría legal. La norma aplicable y la versión oficial vigente prevalecen sobre este material.
- El PDF del libro de Gómez Orea y Gómez Villarino que se usó como base llega hasta la página impresa 463. Las secciones de **gestión, EAE, apéndice de Cuenca y bibliografía** no estaban en el archivo; se completaron con práctica estándar y se identifican como **[ampliación]** en las referencias.
- El **PNOT 2024-2054** es una **propuesta inicial para consulta**, no un plan aprobado. Sus mapas 1-3 son políticas nacionales y no sustituyen la zonificación municipal.
- La **Ley 368-22** está vigente, pero su reglamento, normas subsidiarias y desarrollos posteriores deben verificarse.
- La **Guía PMOT 2023** es la versión metodológica actualizada; la **Guía 2016** se conserva por su caja de herramientas.
- Los datos del **ejemplo trabajado son ficticios** y solo ilustran el método.
- Las direcciones de las fuentes de datos se comprobaron el **1 de enero de 2027**; los servicios, licencias y estados pueden cambiar. La subskill de fuentes no contiene los datos: hay que consultarlos en el servicio original.
- La referencia de **arbolado urbano** (16) es una propuesta metodológica de Martínez Gaitán (2027). Sus pesos, umbrales y costes son ilustrativos, no una calibración universal; no sustituye el proyecto técnico, la autorización ni la inspección. La Orden TMA/851/2021 y el Reglamento (UE) 2024/1991 son normativa española/europea: adáptalos a la jurisdicción.

## Instalación

Requisitos: DeepSeek Harness Desktop o CLI. Python 3.10 o superior es opcional, solo para los scripts auxiliares.

**Windows (PowerShell):**

```powershell
New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.dsh\skills" | Out-Null
git clone https://github.com/Eliu0731/Skill_ordenamientoT.git "$env:USERPROFILE\.dsh\skills\ordenamiento-territorial"
```

**macOS o Linux:**

```bash
mkdir -p "$HOME/.dsh/skills"
git clone https://github.com/Eliu0731/Skill_ordenamientoT.git "$HOME/.dsh/skills/ordenamiento-territorial"
```

También puedes instalarla en un proyecto concreto clonándola en `<proyecto>/.dsh/skills/ordenamiento-territorial`. La carpeta debe llamarse `ordenamiento-territorial` para coincidir con el `name` del frontmatter. Abre una sesión nueva o actualiza el catálogo de skills después de clonar.

Para actualizar:

```bash
git -C "$HOME/.dsh/skills/ordenamiento-territorial" pull --ff-only
```

## Uso

Invoca la skill por su nombre en una sesión de DeepSeek Harness:

```text
Usa la skill ordenamiento-territorial para ...
```

Ejemplos de petición:

- "Haz el diagnóstico territorial de este municipio y propón la serie de mapas."
- "Construye el mapa de unidades de integración y la matriz de capacidad de acogida."
- "Diseña el mapa normativo y la matriz categoría-actividad."
- "Revisa la topología y la coherencia de esta zonificación."
- "Prepara un PMOT de nivel básico para el municipio X (República Dominicana) con los 7 sistemas, FODA y la zonificación de usos preferentes."
- "¿Qué dice la Ley 368-22 sobre la calificación del suelo y quién aprueba el PMOT?"
- "Extrae del PNOT 2024-2054 las políticas de conservación y resiliencia y sus mapas."
- "Arma el catálogo de mapas base y los códigos AMB/SE/ESP para el diagnóstico municipal."
- "¿Dónde consigo los límites oficiales, el censo o las áreas protegidas de República Dominicana para este diagnóstico?"
- "Prioriza dónde plantar árboles en este barrio y explica los pesos, los datos faltantes y la sensibilidad."

La entrada canónica para el agente es [`SKILL.md`](SKILL.md).

## Ejemplo trabajado

Para ver cómo se aplica el método de principio a fin, consulta [`examples/pmot-nivel-basico/README.md`](examples/pmot-nivel-basico/README.md). Es un caso ficticio de un municipio dominicano de nivel Básico que incluye encuadre, diagnóstico de los 7 sistemas, FODA, capacidad de acogida, zonificación, matriz normativa, catálogo de mapas, ficha de mapa, proyectos, indicadores, GeoJSON y un mapa ilustrativo.

## Qué contiene

- [`SKILL.md`](SKILL.md): instrucciones maestras, flujo de trabajo, reglas cartográficas, ruta RD y rutas de lectura.
- [`references/`](references/): 17 documentos de trabajo.
  - `00-fuente-y-alcance.md`: obra, cobertura real del PDF, documentación RD, escalas, advertencias.
  - `01-marco-conceptual.md`: sistema territorial, modelo, principios, objetivos.
  - `02-proceso-y-metodologia.md`: fases, equipo, marco legal-institucional, participación.
  - `03-diagnostico-territorial.md`: subsistemas, unidades de integración, diagnóstico integrado.
  - `04-cartografia-territorial.md`: **núcleo**: catálogo de mapas, escalas/MMU, CRS, modelo de datos, simbología, layout, QA, entregables y aplicación RD.
  - `05-capacidad-acogida-y-conflictos.md`: modelos de capacidad, matrices, conflictos, riesgos.
  - `06-modelo-territorial-zonificacion-normativa.md`: imagen objetivo, categorías de ordenación, normativa, programa.
  - `07-prospectiva-evaluacion-gestion.md`: indicadores, DAFO, escenarios, multicriterio, EAE y gestión.
  - `08-playbooks.md`: recetas paso a paso, incluidos el playbook PMOT/IDSU en RD y el de arbolado urbano.
  - `09-ecosistema-herramientas-glosario.md`: entornos GIS, skills relacionadas y glosario.
  - `10-rd-marco-legal-institucional.md`: Ley 368-22, instituciones, instrumentos, competencias, plazos, régimen de suelo.
  - `11-rd-guia-pmot.md`: guías 2016/2023, niveles General/Básico/Mínimo, IDSU, metodología, herramientas, implementación y seguimiento.
  - `12-rd-pnot-2024-2054.md`: PNOT 2024-2054 (propuesta inicial para consulta), diagnóstico, escenarios, mapas 1-3, políticas.
  - `13-rd-codigos-mapas.md`: 21 códigos AMB/SE/ESP, mapas base, cartografía y estilo PNOT.
  - `14-rd-usos-suelo-agropecuario.md`: art. 49 y clasificación de cultivos dominicanos.
  - `15-fuentes-datos-publicos.md`: puente a la subskill de fuentes; índices de primera opción para RD y mundo, reglas de consulta y cita.
  - `16-arbolado-urbano-y-zonas-urbanas.md`: marco de decisión para arbolado, sombra y plantación; unidad espacial, datos, factibilidad, criterios D/E/V/F, fórmulas, ejemplo, sensibilidad, cartera y seguimiento.
- [`references/fuentes-datos-publicos/`](references/fuentes-datos-publicos/): subskill `fuentes-datos-publicos`, con su [`SKILL.md`](references/fuentes-datos-publicos/SKILL.md), cuatro referencias detalladas, el paquete `.skill` y su [`ORIGEN.md`](references/fuentes-datos-publicos/ORIGEN.md).
- [`references/fuentes-urbanas/`](references/fuentes-urbanas/): papel técnico LAM OS 005, su texto extraído y [`ORIGEN.md`](references/fuentes-urbanas/ORIGEN.md), con autoría y derechos.
- [`references/fuentes-rd/`](references/fuentes-rd/): texto completo extraído de los 8 PDF (Ley, guías, PNOT, nota conceptual, índice comentado, códigos, usos), con [`INDICE-FUENTES.md`](references/fuentes-rd/INDICE-FUENTES.md) y `manifest.json`.
- [`references/assets/`](references/assets/): imágenes de referencia de los mapas 1-3 del PNOT y de la tabla de niveles del PMOT.
- [`templates/`](templates/): ficha de mapa, catálogo de mapas, matrices de capacidad y normativa, leyenda orientativa, checklist de QA, catálogos RD y plantillas de candidatos/escenarios para arbolado urbano.
- [`scripts/`](scripts/): `plan_mmu.py` (escala/MMU), `check_gpkg.py` (auditoría básica de GeoPackage) y `buscar_rd.py` (búsqueda en el corpus dominicano).
- [`examples/`](examples/): caso completo de PMOT de nivel Básico.
- [`NOTICE.md`](NOTICE.md): separación entre contenido original y fuentes de terceros.
- [`CHANGELOG.md`](CHANGELOG.md): cambios por versión.

## Fuentes

El PDF del libro de Gómez Orea y Gómez Villarino aportado como base tiene 452 páginas y llega hasta la página impresa 463. No contiene la gestión territorial (pp. 463-478), la EAE (pp. 478-504), el apéndice de Cuenca (pp. 505-534) ni la bibliografía. Las secciones correspondientes se completan con práctica estándar y así se indica.

La documentación dominicana se incorporó como texto extraído en [`references/fuentes-rd/`](references/fuentes-rd/) y como resúmenes en las referencias `10` a `14`. La Ley 368-22 está vigente; el PNOT 2024-2054 es una propuesta inicial para consulta; la guía PMOT 2023 es la versión metodológica actualizada y la de 2016 se conserva por sus herramientas. Verifica reglamento y versiones oficiales antes de citar o aplicar.

El libro base y su texto no se distribuyen con la skill. Las referencias a figuras y epígrafes son citas metodológicas. Consulta los créditos y condiciones de las fuentes oficiales en [`NOTICE.md`](NOTICE.md).

Para localizar **datos geoespaciales y estadísticos**, consulta [`references/15-fuentes-datos-publicos.md`](references/15-fuentes-datos-publicos.md). La subskill incorporada proviene de [Skill_datosgeo_rd](https://github.com/Eliu0731/Skill_datosgeo_rd) y conserva sus cuatro referencias (República Dominicana, mapa base, terreno/clima y satélite/naturaleza). No contiene datos: cada consulta se hace en el servicio original y se cita con institución, producto, licencia y fecha.

Para **arbolado urbano**, la referencia es [`references/16-arbolado-urbano-y-zonas-urbanas.md`](references/16-arbolado-urbano-y-zonas-urbanas.md), basada en Martínez Gaitán (2027), *¿Dónde plantar el próximo árbol?* (LAM OS Technical Papers 005). El PDF y el texto extraído están en [`references/fuentes-urbanas/`](references/fuentes-urbanas/). No es una norma ni un estándar oficial: es una metodología con valores de ejemplo.

## Uso de los scripts

```bash
python scripts/plan_mmu.py --scale 25000
python scripts/check_gpkg.py ruta/al/archivo.gpkg
python scripts/buscar_rd.py "nivel básico" --doc guia2023
python scripts/buscar_rd.py --list
```

Los scripts usan solo la biblioteca estándar de Python. `check_gpkg.py` es de solo lectura y no sustituye la validación topológica con GDAL/QGIS/PostGIS. `buscar_rd.py` busca sin distinguir mayúsculas ni acentos y cita documento y página del PDF.

## Licencia

MIT para el contenido original de esta skill. El libro de Gómez Orea y Gómez Villarino mantiene sus derechos de autor. Los documentos oficiales dominicanos y las imágenes tomadas de ellos conservan su condición: los textos extraídos se incluyen como referencia de trabajo y deben citarse con su fuente. La subskill `fuentes-datos-publicos` conserva la atribución de su repositorio de origen; su licencia no consta en ese repositorio. El papel técnico LAM OS 005 mantiene los derechos de su autor; el PDF y su texto se incluyen como referencia de estudio. Consulta [`NOTICE.md`](NOTICE.md).

## Cómo citar

```text
Eliu0731. (2027). ordenamiento-territorial (v1.2.0) [Skill para DeepSeek Harness].
GitHub. https://github.com/Eliu0731/Skill_ordenamientoT
```

Para los métodos y datos originales, cita también las fuentes de [`references/fuentes-rd/INDICE-FUENTES.md`](references/fuentes-rd/INDICE-FUENTES.md) y el libro de Gómez Orea y Gómez Villarino (2013) en su edición oficial.

Para la referencia de arbolado urbano, cita: Martínez Gaitán, Ó. (2027). *¿Dónde plantar el próximo árbol? Modelos multicriterio de decisión urbana*. LAM OS® Technical Papers, 005, v1.0. Los Árboles Mágicos®. LAMOSTP-005-2027. Ver [`references/fuentes-urbanas/ORIGEN.md`](references/fuentes-urbanas/ORIGEN.md).

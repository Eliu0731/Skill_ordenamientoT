# 15. Fuentes de datos públicos: República Dominicana y mundo

Esta referencia conecta la metodología de ordenamiento territorial con la subskill
[`fuentes-datos-publicos`](fuentes-datos-publicos/SKILL.md), incorporada desde
<https://github.com/Eliu0731/Skill_datosgeo_rd>. Es un **catálogo de fuentes**, no un
repositorio de datos: la consulta, la descarga y la validación se hacen en el servicio
original.

La subskill se comprobó el **1 de enero de 2027** desde República Dominicana. Los estados
(`OK`, `responde`, `falló`, `clave`, `navegador`) y los detalles de cada servicio están en
[`fuentes-datos-publicos/SKILL.md`](fuentes-datos-publicos/SKILL.md), con las referencias
[`rd.md`](fuentes-datos-publicos/references/rd.md),
[`mundo-base.md`](fuentes-datos-publicos/references/mundo-base.md),
[`mundo-terreno-clima.md`](fuentes-datos-publicos/references/mundo-terreno-clima.md) y
[`mundo-satelite-naturaleza.md`](fuentes-datos-publicos/references/mundo-satelite-naturaleza.md).

## Cuándo usarla

- Antes de construir un diagnóstico o un mapa, para localizar la fuente oficial de límites,
  censo, suelos, riesgo, agua, imágenes o infraestructura.
- Cuando la persona pide «datos», «capas», «cifras», «dónde consigo» o «qué fuente uso».
- Para decidir entre una fuente oficial dominicana y una fuente global, o para encontrar
  una alternativa si un servicio no responde.

No sustituye a `references/fuentes-rd/`, que contiene los **textos legales y de
planificación** (Ley 368-22, guías PMOT, PNOT). Esta es la puerta para los **datos
geoespaciales y estadísticos**.

## República Dominicana: primeras opciones

| Necesidad | Primera opción | Detalle |
|---|---|---|
| Provincias, municipios, distritos municipales | IDERD (WFS/WMS oficial; capas `ign:provincias`, `ign:municipios`, `ign:distritos_municipales`) | `rd.md` §1 |
| Población, censo, indicadores | Portal Geoestadístico de la ONE | `rd.md` §2 |
| Pobreza, vivienda, servicios por barrio | SIUBEN | `rd.md` §3 |
| Áreas protegidas, inundaciones, capacidad productiva, suelos, presas, zonas de vida | SIGEO RD (MMARN) | `rd.md` §4 |
| Concesiones mineras | Catastro Minero (DGM) | `rd.md` §5 |
| Parcelas | Registro Inmobiliario | `rd.md` §6 |
| Hojas topográficas 1:50.000 | NGA E733 (USGS) | `rd.md` §7 |
| Geología 1:50.000 | Servicio Geológico Nacional | `rd.md` §7 |
| Estaciones de lluvia, caudal, curvas IDF | DATAGUA; INDOMET | `rd.md` §8 |
| Sismos, emergencias, economía, compras | USGS; COE; Banco Central; DGCP | `rd.md` §9 |
| Tablas y datos abiertos del Gobierno | datos.gob.do (CKAN) | `rd.md` §10 |
| OpenStreetMap y capas globales recortadas a RD | Geofabrik, GeoNames, GBIF, HDX, OpenAerialMap | `rd.md` §11 |

## Mundo: primeras opciones

| Necesidad | Fuente | Archivo |
|---|---|---|
| Calles, edificios, puntos de interés | OpenStreetMap; Overture Maps; OpenFreeMap | `mundo-base.md` |
| Población y límites globales | WorldPop; geoBoundaries; HDX | `mundo-base.md` |
| Relieve | GEM-15 (15 m); Copernicus DEM vía OpenTopography; GEBCO | `mundo-terreno-clima.md` |
| Suelos | SoilGrids 2.0; OpenLandMap | `mundo-terreno-clima.md` |
| Clima y agua | Open-Meteo; GloFAS; ERA5 | `mundo-terreno-clima.md` |
| Imágenes ópticas y radar | Planetary Computer; Copernicus Data Space; NASA GIBS/CMR; ASF | `mundo-satelite-naturaleza.md` |
| Cobertura del suelo, construido, bosques | Esri 10 m; GAIA; GHSL; Global Forest Watch | `mundo-satelite-naturaleza.md` |
| Especies | GBIF | `mundo-satelite-naturaleza.md` |

## Reglas de uso

- **Cita** institución, producto, licencia y fecha de consulta. Muchas fuentes dominicanas
  no publican licencia: dilo y cita a la institución.
- **No inventes cifras**. Si el servicio no responde, dilo; no rellenes con una estimación
  silenciosa.
- **Límites oficiales de RD**: usa IDERD u ONE antes que fuentes globales; los conteos y
  geometrías pueden diferir (por ejemplo, geoBoundaries ADM2 no coincide con los 158
  municipios de IDERD).
- **Un servicio que responde no es una descarga validada**. Comprueba cobertura, CRS,
  atributos, fecha y licencia antes de usar.
- **No saltes controles** (captcha, anti-robots, inicio de sesión). Pide a la persona que
  abra el visor o que entregue el archivo.
- **No pidas contraseñas, claves ni tokens en el chat**; que se guarden en los ajustes de
  su programa.
- **Antes de descargar** archivos grandes, indica nombre, fuente y tamaño, y espera
  confirmación.
- **Dato modelado no es medición** (SoilGrids, GloFAS, reanálisis, GHSL, huella construida).
  Dilo al presentarlo.
- **Relación con el método**: usa estos datos para diagnosticar, pero distingue
  diagnóstico, propuesta y norma; un mapa de datos no es un plan aprobado.

## Si el dato no está

1. República Dominicana: busca en datos.gob.do (`/api/3/action/package_search?q=`) y en las
   capas de la ONE.
2. Mundo: consulta STAC Index, HDX y Source Cooperative.
3. Busca en la página de la institución productora.
4. Indica que la fuente es nueva y no está comprobada.

## Paquete y atribución

La carpeta `references/fuentes-datos-publicos/` conserva la subskill original con su
`SKILL.md`, sus cuatro referencias y el archivo empaquetado
`fuentes-datos-publicos.skill` para plataformas que lo acepten. El origen y el estado de
licencia están en [`fuentes-datos-publicos/ORIGEN.md`](fuentes-datos-publicos/ORIGEN.md).

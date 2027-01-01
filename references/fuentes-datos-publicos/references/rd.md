# República Dominicana

Estados comprobados el 1 de enero de 2027.

## Contenido
1. Límites (IDERD, SINI, geoBoundaries)
2. ONE: censo e indicadores
3. SIUBEN
4. SIGEO RD: ambiente
5. Catastro Minero
6. Parcelario
7. Hojas topográficas y geológicas
8. Agua y meteorología
9. Sismos, emergencias, economía
10. datos.gob.do
11. Datos globales ya recortados a RD

---

## 1. Límites oficiales

### IDERD · `OK` · (herramienta `iderd_geoservicios`)
- WFS y WMS: `https://geoportal.iderd.gob.do/geoserver/ows`
- Capas WFS: `ign:provincias` (32), `ign:municipios` (158), `ign:distritos_municipales`
- Ejemplo:
  `https://geoportal.iderd.gob.do/geoserver/ows?service=WFS&version=2.0.0&request=GetFeature&typeNames=ign:municipios&outputFormat=application/json&srsName=EPSG:4326`
- Directorio: `https://iderd.gob.do/recursos/directorio-de-geoservicios/`
- Catálogo de metadatos (CSW): `https://metadatos.iderd.gob.do/geonetwork/srv/spa/csw` · `falló` (503)
- Cita: IDERD y la institución productora de la capa.

### SINI · `falló` (502)
- `https://plataforma.sini.gob.do/geoserver/ows` (WMS, WFS)
- Salud, espacios abiertos, evaluaciones, cuencas. Reintenta antes de darlo por perdido.

### geoBoundaries (no oficial) · `OK`
- `https://www.geoboundaries.org/api/current/gbOpen/DOM/ADM1/` (32 unidades, año 2022, dominio público)
- `https://www.geoboundaries.org/api/current/gbOpen/DOM/ADM2/` (155 unidades, año 2020)
- La respuesta trae el enlace `gjDownloadURL` al GeoJSON. ADM2 no coincide con los 158 municipios de IDERD.

## 2. ONE: Portal Geoestadístico · `OK` · (herramienta `portal_geoestadistico`)
Censo 2022 e históricos, indicadores por provincia, municipio y distrito, y capas geográficas. Sin clave.

- **Añade siempre `?format=json`** a las rutas de la API; sin él puede devolver una página web en vez de datos.
- Indicadores: `https://portalgeoestadistico-api.one.gob.do/api/v1/indicator?format=json` (344)
  - Detalle: `/indicator/{id}/metadata?format=json&lang=es`, `/dimensions`, `/records`; temas en `/thematic-tree`
  - La dirección base `/api/v1` sola da 403: pide una ruta concreta.
  - Ejemplo útil: el indicador 8 es población total por municipio según sexo, 1920-2022.
- Capas: `https://portalgeoestadistico-geo.one.gob.do/api/v2/datasets` (49), WFS 2.0.0 en `/geoserver/ows`
- Cuidado:
  - El censo trae algunos registros duplicados con valores algo distintos: usa el de `id` mayor y avísalo.
  - El `bbox` del WFS va en orden lon,lat y termina en `,EPSG:4326`.
  - Varias capas solo se publican como imagen (WMS), sin tabla.
  - Las capas históricas mezclan vigencias.
- La web `https://www.one.gob.do/` · `navegador`.
- Cita: Oficina Nacional de Estadística (ONE) y el periodo.

## 3. SIUBEN · `OK` · (herramienta `arcgis_hub`)
Indicadores de hogares (alfabetismo, internet, vivienda, agua, combustibles, discapacidad, ingreso, ICV, hacinamiento) por provincia, municipio y barrio o paraje. Son agregados, no microdatos.

- Buscar: `https://siuben-open-data-siuben.hub.arcgis.com/api/search/v1/collections/all/items?q=internet` (pon siempre un término; el catálogo tiene 263 elementos)
- Servicios: `https://services3.arcgis.com/MbPcl2dKgiRRvTKh/arcgis/rest/services`
- Cada indicador tiene una capa por nivel: `_PROVINCIA`, `_MUNICIPIOS`, `_BARRIOS`.
- La geometría es muy detallada (una capa provincial ronda 20 MB): filtra con `bbox` o `where`.
- Cita: SIUBEN, Registro Social Universal de Hogares.

## 4. SIGEO RD (Medio Ambiente) · `OK` · (herramienta `sigeo_rd`)
Servicio ArcGIS público: `https://arcgis.ambiente.gob.do/server/rest/services/Mapas_MIL1/MapServer`

| id | Capa | id | Capa |
|---|---|---|---|
| 0 | reptiles | 8 | Lagunas |
| 1 | Provincias | 9 | inundaciones |
| 2 | arrecife | 10 | Estuarios |
| 3 | dunas | 11 | Capacidad_Product |
| 4 | Presas | 12 | Asoc_suelos |
| 5 | Potencial_eolico | 13 | Areas_Protegidas (144 registros) |
| 6 | mangles_coral | 14 | Zonas_de_vida |
| 7 | mangles | | |

- Envía un `User-Agent` descriptivo: con el de Python por defecto el servidor responde 403.
- Lista: `.../MapServer?f=json`
- Descarga: `.../MapServer/13/query?where=1%3D1&outFields=*&outSR=4326&f=geojson`
  (2000 por página; avanza con `resultOffset`)
- El visor `https://sigeord.ambiente.gob.do` pide sesión. Cuencas, regiones, aves y recarga hídrica solo están ahí: se solicitan al Ministerio. No uses el token interno del visor.
- Cita: Ministerio de Medio Ambiente y Recursos Naturales, SIGEO RD.

## 5. Catastro Minero (DGM) · `OK` · (herramienta `mineria_catastro`)
Concesiones de exploración y explotación, solicitudes, inactivas, reservas, denuncias, áreas protegidas y división política. Sin clave.

- Raíz: `https://mapageneral.mineria.gob.do/arcgis/rest/services/PortalMapa?f=json`
- Servicios: `Portal_CM`, `Portal_RE`, `Portal_DM`, `Portal_AP`, `Portal`
- Consulta: `.../PortalMapa/{servicio}/MapServer/{id}/query?where=1%3D1&outFields=*&outSR=4326&f=geojson`
- Lista las capas con `.../PortalMapa/{servicio}/MapServer?f=json`. En `Portal_CM`, la 1 es concesiones de exploración metálica y la 7, de explotación metálica.
- Usa siempre `outFields=*` (con campos sueltos falla el GeoJSON). Máximo 1000 por petición.
- Los filtros de texto con tildes fallan en el servidor: filtra después de bajar.
- Algunas fechas de vencimiento pasan de 2080: trátalas como dudosas.
- Visor: `https://mapageneral.mineria.gob.do/Site/`
- Cita: DGM, Catastro Minero. Informativo; no es una certificación.

## 6. Parcelario (Registro Inmobiliario) · `falló` (503) · (herramienta `ri_parcelario`)
- WMS (solo imagen): `https://atlas.ri.gob.do/geoserver/wms`
- Visor: `https://servicios.ri.gob.do/ConsultaParcelario`
- Los datos por parcela (KML o Excel) exigen reCAPTCHA: los descarga la persona en el visor y luego entrega el archivo.
- Información referencial; lo certificado se tramita en el Registro.

## 7. Hojas topográficas y geológicas (1:50 000, imágenes escaneadas)

### Topográficas NGA E733 · `OK` · (herramienta `topo_rd`)
- 121 hojas GeoPDF: `https://store.usgs.gov/assets/MOD/StoreFiles/NGA/E733X{hoja}{cuadrante}_geo.pdf`
  - Cuadrante: I=1, II=2, III=3, IV=4. Barahona 5970-I es `E733X59701_geo.pdf`.
  - La tienda del USGS exige un `User-Agent` de navegador. Cada hoja pesa de 5 a 11 MB.
- La biblioteca de la Universidad de Texas (`https://maps.lib.utexas.edu/maps/topo/dominican_republic/`) tiene control anti-robots · `navegador`.
- El sistema de coordenadas viene en cada PDF: léelo, no lo supongas.
- Cita: NGA/NIMA e Instituto Cartográfico Militar.

### Geología SGN · `OK` · (herramienta `sgn_geologia`)
- Índice con enlaces: `https://www.sgn.gob.do/images/mapas/cartog_geologica_sgn/cgeo_rd/` (123 enlaces)
- Archivos: `https://sgn.gob.do/images/docs/repo/mg50/MG_{hoja}-{cuadrante}_{Nombre}.pdf`
  (ejemplo `MG_6071-II_Azua.pdf`). La carpeta no se puede listar.
- Índice en PDF: `https://www.sgn.gob.do/images/docs/indices/indice_mapa_geo.pdf`
- Cita: Servicio Geológico Nacional y la hoja.

## 8. Agua y meteorología

### DATAGUA · `OK` · (herramienta `datagua`)
- Página: `https://www.datagua.com/plataformas`
- Estaciones históricas (KML): `https://www.google.com/maps/d/kml?mid=1LqSKTJWq9EOGVUbxjeLzHIO_u_j0gBai&forcekml=1`
- Estaciones con curvas IDF (KML): `https://www.google.com/maps/d/kml?mid=1BbYPy2jvr6w0ZArBGHtio_xqkTlWtM-i&forcekml=1`
- Caudales (`/plataformas/caudagua`) y máximas diarias (`https://maximasdiarias.streamlit.app/`): aplicaciones sin API · `navegador`. No inventes caudales.
- Muchas estaciones ya no operan: es un registro histórico.
- Cita: DATAGUA y la fuente original (INDRHI, ONAMET, IICA/INAPA).

### INDOMET (antes ONAMET) · `responde`
- `https://indomet.gob.do/`
- En datos.gob.do hay cuatro conjuntos: precipitación mensual y temperatura máxima de la estación Santo Domingo, normales y extremos, y pronósticos generados.

## 9. Sismos, emergencias, economía y otros

| Fuente | Dirección | Estado |
|---|---|---|
| Sismos (USGS, descargable) | `https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&minlatitude=17.5&maxlatitude=20&minlongitude=-72&maxlongitude=-68.3` | `OK` |
| Centro Nacional de Sismología, UASD | `https://sismologico.uasd.edu.do/` | `responde` |
| Centro de Operaciones de Emergencias | `https://www.coe.gob.do/` | `responde` |
| Banco Central | `https://www.bancentral.gov.do/` | `responde` |
| Compras públicas (DGCP, estándar OCDS) | `https://datosabiertos.dgcp.gob.do/datos-abiertos` | `responde` |
| Geoportal del Catastro Nacional (sobre todo mapas web; poco descargable) | `https://geoportal-catastronacional.hub.arcgis.com/` | `responde` |
| Geoportal del MOPC (red vial) | `https://www.mopc.gob.do/geoportal` | `responde` |

## 10. datos.gob.do · `OK`
Portal nacional de datos abiertos (CKAN), 1086 conjuntos. Casi todo son tablas (CSV, ODS, XLSX); no esperes capas geográficas.

- Buscar: `https://datos.gob.do/api/3/action/package_search?q={texto}&rows=20`
- Instituciones: `https://datos.gob.do/api/3/action/organization_list?all_fields=true`
- Para mapear una tabla, únela a los límites de la sección 1 por código o nombre.

## 11. Datos globales ya recortados a RD

| Dato | Dirección | Estado |
|---|---|---|
| OpenStreetMap, isla completa (Haití y RD) | `https://download.geofabrik.de/central-america/haiti-and-domrep-latest.osm.pbf` | `responde` |
| Topónimos GeoNames (herramienta `geonames`) | `https://download.geonames.org/export/dump/DO.zip` | `OK` |
| Límites humanitarios (HDX, conjunto `cod-ab-dom`) | `https://data.humdata.org/api/3/action/package_show?id=cod-ab-dom` | `OK` (búsqueda) |
| Registros de especies GBIF (más de un millón) | `https://api.gbif.org/v1/occurrence/search?country=DO` | `OK` |
| Fotos aéreas y de dron (239 en el rectángulo de la zona) | `https://api.openaerialmap.org/meta?bbox=-72,17.5,-68.3,20` | `OK` |

El rectángulo `-72,17.5,-68.3,20` (oeste, sur, este, norte) cubre el país e incluye parte de Haití y del mar: recorta al límite oficial.

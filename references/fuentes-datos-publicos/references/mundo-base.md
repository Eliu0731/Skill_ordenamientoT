# Mundo: base, límites, población y catálogos

Estados comprobados el 1 de enero de 2027. Marcas explicadas en SKILL.md.

## Contenido
- Mapa base, calles y edificios
- Límites, población y nombres
- Catálogos generales
- Portales de países

## Mapa base, calles y edificios

### OpenStreetMap · `OK`
Calles, edificios, lugares y puntos de interés; editado por voluntarios.
- Overpass (consultas): `https://overpass-api.de/api/interpreter`
- Nominatim (geocodificar): `https://nominatim.openstreetmap.org/search`
- Extractos por país: `https://download.geofabrik.de/`
- Teselas: `https://tile.openstreetmap.org/{z}/{x}/{y}.png`
- Cómo: Overpass necesita una consulta OverpassQL (sin ella da error 406); Nominatim admite 1 petición por segundo. (`overpass_query`)
- Licencia: ODbL; atribuir a colaboradores de OpenStreetMap.

### Overture Maps · `responde`
Edificios, lugares, transporte, divisiones y direcciones, publicación mensual en GeoParquet.
- Catálogo STAC: `https://stac.overturemaps.org/catalog.json`
- Archivos: `s3://overturemaps-us-west-2/release/<RELEASE>/theme=<tema>/type=<tipo>/`
- Cómo: Lee el STAC para saber la versión vigente y consulta siempre con filtro espacial (DuckDB, GDAL o la herramienta `overturemaps`).
- Licencia: ODbL o CDLA según el tema.

### OpenFreeMap · `responde`
Teselas vectoriales de mapa base, sin clave.
- Estilo: `https://tiles.openfreemap.org/styles/liberty`
- TileJSON: `https://tiles.openfreemap.org/planet`
- Cómo: La URL de teselas lleva fecha: tómala del TileJSON.
- Licencia: Datos de OSM (ODbL); atribuir OpenFreeMap y OpenMapTiles.

### Huellas de edificios · `responde`
Contornos de edificios de Microsoft, Google y Overture.
- Microsoft (STAC): `https://planetarycomputer.microsoft.com/api/stac/v1/collections/ms-buildings`
- Google Open Buildings: `https://sites.research.google/gr/open-buildings/`
- Overture: `https://docs.overturemaps.org/guides/buildings`
- Cómo: Valida la cobertura: varía mucho por país.
- Licencia: ODbL o según fuente.

### MapLark (OSM como API) · `clave`
OpenStreetMap como API alojada en GeoJSON.
- API: `https://api.maplark.com/v3/osm_features`
- Documentación: `https://maplark.com/developer`
- Cómo: Cada petición gasta créditos. Sin clave, usa Overpass. (`maplark_query`)
- Licencia: ODbL; servicio comercial con plan gratuito.

### All The Places · `responde`
Ubicación de sucursales de miles de marcas.
- Portal: `https://www.alltheplaces.xyz/`
- Cómo: Un GeoJSON por marca; localiza el archivo desde el portal.
- Licencia: Según los términos de cada marca.

## Límites, población y nombres

### Población y límites · `responde`
WorldPop (población), geoBoundaries (límites por país) y límites humanitarios.
- WorldPop: `https://hub.worldpop.org/`
- geoBoundaries API: `https://www.geoboundaries.org/api/current/gbOpen/<ISO3>/ADM1/`
- OCHA (HDX): `https://data.humdata.org/`
- Cómo: En geoBoundaries cambia `<ISO3>` y el nivel (ADM0 a ADM5).
- Licencia: WorldPop y geoBoundaries: CC BY 4.0 en general; revisa cada conjunto.

### GeoNames · `OK`
Unos 12 millones de nombres de lugares con coordenadas.
- Volcados por país: `https://download.geonames.org/export/dump/`
- Sitio: `https://www.geonames.org/`
- Cómo: Baja el zip del país (código ISO de 2 letras). Son puntos aproximados, no límites. (`geonames`)
- Licencia: CC BY 4.0.

### GHSL y agua superficial (JRC) · `responde`
Población y superficie construida por época; agua superficial.
- GHSL: `https://human-settlement.emergency.copernicus.eu/`
- Descargas GHSL: `https://jeodpp.jrc.ec.europa.eu/ftp/jrc-opendata/GHSL/`
- Agua superficial: `https://global-surface-water.appspot.com/`
- Cómo: Baja solo las teselas de tu zona y revisa el sistema de coordenadas (Mollweide o 4326). 2025 y 2030 son proyecciones.
- Licencia: CC BY 4.0.

### Our World in Data · `OK`
Indicadores por país para mapas temáticos.
- CSV por gráfico: `https://ourworldindata.org/grapher/<slug>.csv`
- Portal: `https://ourworldindata.org/`
- Cómo: Une por el código ISO (columna `Code`).
- Licencia: CC BY 4.0; citar también la fuente original.

### Banco Mundial y otros · `falló` (Banco Mundial sin respuesta)
Indicadores por país.
- API del Banco Mundial: `https://api.worldbank.org/v2/`
- Cómo: Añade `format=json`. Reintenta o usa Our World in Data.
- Licencia: Según fuente.

### OurAirports · `responde`
Aeropuertos, pistas y frecuencias en CSV.
- Aeropuertos: `https://davidmegginson.github.io/ourairports-data/airports.csv`
- Pistas: `https://davidmegginson.github.io/ourairports-data/runways.csv`
- Cómo: Columnas `longitude_deg` y `latitude_deg`.
- Licencia: Dominio público.

### Datos humanitarios (OCHA HDX) · `OK`
Límites, población, conflictos y crisis.
- Búsqueda CKAN: `https://data.humdata.org/api/3/action/package_search`
- Ficha (requiere `?id=`): `https://data.humdata.org/api/3/action/package_show`
- Cómo: Los conjuntos `cod-ab-*` son límites de referencia.
- Licencia: Según cada conjunto.

### Wikidata · `responde`
Monumentos y entidades con coordenadas.
- SPARQL: `https://query.wikidata.org/sparql`
- Cómo: Coordenada en la propiedad `wdt:P625` como `Point(lon lat)`.
- Licencia: CC0.

### Natural Earth · `responde`
Países, costas y ciudades a 1:10, 1:50 y 1:110 millones.
- Descargas: `https://www.naturalearthdata.com/downloads/`
- GeoJSON de ejemplo: `https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_110m_admin_0_countries.geojson`
- Cómo: Sirve para mapas de contexto, no para detalle.
- Licencia: Dominio público.

### Infraestructura y energía · `responde`
Líneas eléctricas, centrales y minas.
- OpenInfraMap: `https://openinframap.org/`
- Global Energy Monitor: `https://globalenergymonitor.org/`
- Cómo: Para líneas eléctricas, Overpass con `power=*`.
- Licencia: Según capa.

## Catálogos generales

### STAC Index · `responde`
Directorio de catálogos STAC del mundo.
- Lista JSON: `https://stacindex.org/api/catalogs`
- Licencia: Cada catálogo tiene la suya.

### Source Cooperative · `responde`
Capas de investigación compartidas (COG, GeoParquet, PMTiles).
- Portal: `https://source.coop/`
- Documentación: `https://docs.source.coop/`
- Licencia: Según repositorio; lee su README.

## Portales de países

### USGS (EE. UU.) · `OK`
Relieve 3DEP, cobertura NLCD, Landsat y sismos.
- The National Map: `https://tnmaccess.nationalmap.gov/api/v1/products`
- Landsat STAC: `https://landsatlook.usgs.gov/stac-server`
- Sismos: `https://earthquake.usgs.gov/fdsnws/event/1/query`
- Cómo: The National Map a veces tarda: reintenta.
- Licencia: Dominio público.

### Canadá · `responde` (StatCan: `navegador`)
Topografía, censo y lidar.
- CKAN: `https://open.canada.ca/data/api/3/action/package_search`
- STAC: `https://datacube.services.geo.ca/stac/api`
- Límites censales: `https://www12.statcan.gc.ca/census-recensement/2021/geo/sip-pis/boundary-limites/index2021-eng.cfm`
- Licencia: Open Government Licence Canada.

### Parques Nacionales (EE. UU.) · `responde`
Límites, senderos e instalaciones.
- Open Data: `https://public-nps.opendata.arcgis.com/`
- Licencia: Dominio público.

### Oficinas SIG estatales (EE. UU.) · `responde`
Parcelas, direcciones y zonificación por estado.
- Directorio NSGIC: `https://www.nsgic.org/`
- Licencia: Varía por estado.

### HIFLD (infraestructura EE. UU.) · `falló` (espejo NASA sin respuesta)
Hospitales, escuelas y líneas eléctricas. HIFLD Open se dio de baja el 26-ago-2025: solo hay copias de esa fecha.
- Copia en Source Cooperative: `https://source.coop/seerai/hifld`
- Espejo NASA: `https://maps.nccs.nasa.gov/mapping/rest/services/hifld_open/public_health/FeatureServer`
- DataLumos (`navegador`): `https://www.datalumos.org/datalumos/project/239108/`
- Cómo: Avisa de que son datos congelados.
- Licencia: Según capa.

### Otros países · `responde` (Australia: `falló` 503)
Irlanda, Reino Unido, Australia, Indonesia.
- Irlanda: `https://data.gov.ie/`
- Reino Unido: `https://www.data.gov.uk/`
- ONS: `https://geoportal.statistics.gov.uk/`
- Australia: `https://data.gov.au/`
- Indonesia: `https://tanahair.indonesia.go.id/`
- Cómo: Muchos son CKAN: `/api/3/action/package_search?q=`.
- Licencia: Según país.

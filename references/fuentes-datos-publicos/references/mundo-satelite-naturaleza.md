# Mundo: satélite, radar, cobertura y naturaleza

Estados comprobados el 1 de enero de 2027. Marcas explicadas en SKILL.md.

## Contenido
- Imágenes ópticas
- Radar y humedad del suelo
- Cobertura, construido y bosques
- Especies y áreas naturales

## Imágenes ópticas

### Microsoft Planetary Computer · `responde`
Sentinel-2, Landsat, Copernicus DEM, cobertura y más de 100 colecciones.
- STAC: `https://planetarycomputer.microsoft.com/api/stac/v1`
- Token temporal: `https://planetarycomputer.microsoft.com/api/sas/v1/token/<coleccion>`
- Cómo: Firma los enlaces (caducan en una hora). Útiles: `sentinel-2-l2a`, `landsat-c2-l2`, `cop-dem-glo-30`. (`search_stac`)
- Licencia: Según colección.

### Copernicus Data Space · `responde`; descargar: `clave`
Sentinel 1, 2, 3 y 5P.
- STAC: `https://stac.dataspace.copernicus.eu/v1/`
- Documentación: `https://documentation.dataspace.copernicus.eu/`
- Monitoreo de tierras: `https://land.copernicus.eu/`
- Cómo: Buscar es público; bajar productos pide cuenta.
- Licencia: Libre con atribución.

### Google Earth Engine · `clave`
Catálogo enorme con cálculo en la nube.
- Catálogo: `https://earthengine-stac.storage.googleapis.com/catalog/catalog.json`
- Conjuntos: `https://developers.google.com/earth-engine/datasets`
- Registro: `https://code.earthengine.google.com/register`
- Cómo: La persona inicia sesión y elige proyecto; no leas sus credenciales. (`earth_engine`)
- Licencia: Según cada dato.

### NASA: GIBS, CMR y FIRMS · `OK` (GIBS)
Imagen diaria, incendios e inundaciones.
- GIBS WMTS: `https://gibs.earthdata.nasa.gov/wmts/epsg4326/best/wmts.cgi`
- GIBS XYZ: `https://gibs.earthdata.nasa.gov/wmts/epsg3857/best/<capa>/default/<AAAA-MM-DD>/GoogleMapsCompatible_Level<N>/{z}/{y}/{x}.<jpg|png>`
- CMR STAC: `https://cmr.earthdata.nasa.gov/stac`
- Incendios FIRMS: `https://firms.modaps.eosdis.nasa.gov/api/`
- Cómo: GIBS es sin cuenta y solo para mirar (añade `SERVICE=WMTS&REQUEST=GetCapabilities`). Descargar pide Earthdata; FIRMS pide una MAP_KEY.
- Licencia: Datos abiertos de NASA.

### OpenAerialMap · `OK`
Fotos aéreas y de dron abiertas.
- Búsqueda: `https://api.openaerialmap.org/meta`
- Mapa: `https://map.openaerialmap.org/`
- Licencia: Mayoría CC BY 4.0; revisa cada imagen.

### Muestras comerciales (Maxar, Capella, Umbra) · `responde`
Muy alta resolución en eventos concretos.
- Maxar: `https://maxar-opendata.s3.amazonaws.com/events/catalog.json`
- Capella: `https://capella-open-data.s3.us-west-2.amazonaws.com/stac/catalog.json`
- Umbra: `https://s3.us-west-2.amazonaws.com/umbra-open-data-catalog/stac/catalog.json`
- Cómo: Son catálogos STAC estáticos.
- Licencia: Maxar CC BY-NC (no comercial); los demás según catálogo.

### Embeddings AlphaEarth · `clave`
64 valores por píxel de 10 m y año, desde 2017.
- En Earth Engine: `GOOGLE/SATELLITE_EMBEDDING/V1/ANNUAL`
- Guía de descarga: `https://developers.google.com/earth-engine/guides/aef_on_gcs_readme`
- Cómo: El bucket cobra la transferencia a quien descarga: avísalo.
- Licencia: CC BY 4.0.

### Digital Earth Africa · `responde`
Agua, cultivos y mosaicos de África.
- STAC: `https://explorer.digitalearth.africa/stac/`
- WMS y WCS: `https://ows.digitalearth.africa/`
- Licencia: CC BY 4.0 según producto.

### ICEYE (radar abierto) · `responde`
Muestras de radar que atraviesa nubes.
- STAC: `https://iceye-open-data-catalog.s3.us-west-2.amazonaws.com/catalog.json`
- Información: `https://www.iceye.com/open-data-initiative`
- Licencia: Términos de ICEYE.

## Radar y humedad del suelo

### ASF DAAC (Sentinel-1, ALOS, NISAR) · `OK` búsqueda; descargar: `clave`
Radar, incluida la banda L de NISAR.
- API de búsqueda (requiere parámetros): `https://api.daac.asf.alaska.edu/services/search/param`
- Vertex: `https://search.asf.alaska.edu/`
- Documentación: `https://docs.asf.alaska.edu/api/basics/`
- NISAR: `https://nisar-docs.asf.alaska.edu/`
- Cómo: NISAR: `dataset=NISAR&processingLevel=SME2` (humedad a 200 m, PROVISIONAL) o `GCOV` (retrodispersión). Los archivos pesan de decenas de MB a GB; lee solo tu zona. La humedad queda vacía en mucha montaña y bosque. (`nisar`, `asf_search`)
- Licencia: Datos abiertos; cuenta Earthdata y aceptar el acuerdo de ASF.

## Cobertura, construido y bosques

### Cobertura del suelo Esri (10 m) · `responde`
Nueve clases por año.
- Colección STAC: `https://planetarycomputer.microsoft.com/api/stac/v1/collections/io-lulc-annual-v02`
- Archivos: `s3://io-10m-annual-lulc/`
- Licencia: CC BY 4.0.

### iEarth: GAIA (superficie impermeable) · `OK` catálogo; descargar: `clave`
Anual 1985-2025 a 30 m.
- Página de GAIA: `https://data-starcloud.pcl.ac.cn/iearthdata/map?id=13&r_id=13`
- Catálogo: `https://data-starcloud.pcl.ac.cn/aiforearth/api/data/getCatalogTree?id=13`
- Cómo: La descarga la hace la persona con su cuenta; no uses su token. 1985-2018 también en Earth Engine: `Tsinghua/FROM-GLC/GAIA/v10`. (`iearth`)
- Licencia: Citar Gong et al. (2020).

### Bosques y manglares · `OK`
Pérdida forestal Hansen y manglares.
- Teselas Hansen: `https://storage.googleapis.com/earthenginepartners-hansen/`
- Global Forest Watch: `https://data-api.globalforestwatch.org/`
- Global Mangrove Watch: `https://www.globalmangrovewatch.org/`
- Cómo: Lista de teselas en `GFC-2025-v1.13/treecover2000.txt` (igual `lossyear.txt`, `gain.txt`).
- Licencia: CC BY 4.0.

### Hábitats del Pacífico · `responde`
Manglares e intermareal del Pacífico (no cubre RD).
- STAC: `https://stac.digitalearthpacific.org`
- Documentación: `https://digitalearthpacific.github.io/data-access`
- Licencia: Según colección.

## Especies y áreas naturales

### GBIF · `OK`
Registros de especies de todo el mundo.
- Registros: `https://api.gbif.org/v1/occurrence/search`
- Buscar nombre: `https://api.gbif.org/v1/species/match`
- Cómo: Páginas de 300; tope de unos 100 000 por búsqueda. (`gbif_occurrences`)
- Licencia: CC0, CC BY o CC BY-NC según conjunto.

### Humedales Ramsar · `navegador`
Humedales protegidos.
- Fichas: `https://rsis.ramsar.org/`
- Polígonos (Protected Planet): `https://www.protectedplanet.net/`
- Cómo: Su API pide token gratuito.
- Licencia: Según Ramsar y Protected Planet.

### Ecorregiones y huella humana · `responde` (WWF: `navegador`)
Hábitats del mundo.
- RESOLVE 2017: `https://ecoregions.appspot.com/`
- WWF: `https://www.worldwildlife.org/publications/terrestrial-ecoregions-of-the-world`
- SEDAC en Earthdata: `https://earthdata.nasa.gov/sedac`
- Cómo: SEDAC se cerró: sus datos (huella humana) están en Earthdata Search y piden cuenta.
- Licencia: Según producto.

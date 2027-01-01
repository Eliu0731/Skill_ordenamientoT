# Mundo: relieve, suelos, clima, agua y peligros

Estados comprobados el 1 de enero de 2027. Marcas explicadas en SKILL.md.

## Contenido
- Relieve y batimetría
- Suelos
- Clima y agua
- Geología y peligros

## Relieve y batimetría

### GEM-15 (Google, 15 m) · `OK`
Terreno (DTM) y superficie (DSM) de 15 m, sin clave. Primera opción para RD.
- STAC: `https://storage.googleapis.com/climate-and-sustainability/gem-15_v1.1.0/stac/catalog.json`
- Datos: `https://storage.googleapis.com/climate-and-sustainability/gem-15_v1.1.0/`
- En Earth Engine: `https://developers.google.com/earth-engine/datasets/catalog/projects_climate-and-sustainability_assets_gem-15_v1`
- Cómo: COG por celdas de 1°; lee solo tu ventana (`/vsicurl`). DTM para pendientes y cuencas; el DSM incluye árboles y edificios. Tiene huecos sin dato en agua y relieve abrupto: rellénalos antes de hidrología. Alturas ortométricas EGM96. (`gem15`)
- Licencia: CC BY 4.0, Google.

### OpenTopography · `clave`
Copernicus 30 y 90 m, SRTM, NASADEM, ALOS, GEBCO y lidar por rectángulo.
- API: `https://portal.opentopography.org/API/globaldem`
- Elevación de un punto: `https://portal.opentopography.org/API/v1/elevation`
- Portal: `https://portal.opentopography.org/`
- Cómo: Casi todos son DSM. (`opentopography_dem`)
- Licencia: Según el conjunto; citar también al productor.

### GEBCO · `responde`
Elevación y fondo marino global.
- WMS: `https://wms.gebco.net/mapserv?`
- Descargas: `https://download.gebco.net/`
- Cómo: El WMS es para ver; para analizar, baja la malla.
- Licencia: Dominio público con atribución.

## Suelos

### SoilGrids 2.0 (ISRIC, 250 m) · `OK`
Arena, limo, arcilla y otras propiedades en 6 profundidades.
- WCS (arcilla): `https://maps.isric.org/mapserv?map=/map/clay.map&SERVICE=WCS&REQUEST=GetCapabilities`
- Archivos: `https://files.isric.org/soilgrids/latest/data/`
- API REST: `https://rest.isric.org/soilgrids/v2.0/docs`
- Cómo: Capas como `clay_0-5cm_mean`; recorta con `SUBSET=Lat(..)&SUBSET=Long(..)`. Valores en g/kg (÷10 = %). El 0 es sin dato. La textura sola no da conductividad hidráulica: no inventes tablas de K. (`soilgrids`)
- Licencia: CC BY 4.0; Poggio et al. (2021).

### OpenLandMap · `responde`
Textura, carbono y pH globales.
- Portal: `https://openlandmap.org/`
- STAC: `https://stac.openlandmap.org/`
- Licencia: CC BY-SA 4.0 según capa.

### FAO · `falló` (catálogo 502)
Carbono del suelo y agua para cultivos.
- Catálogo: `https://data.apps.fao.org/map/catalog/`
- WaPOR: `https://wapor.apps.fao.org/`
- GAEZ: `https://gaez.fao.org/`
- Licencia: Normalmente CC BY.

## Clima y agua

### Open-Meteo · `OK`
Pronóstico y tiempo pasado desde 1940, sin clave.
- Pronóstico: `https://api.open-meteo.com/v1/forecast`
- Histórico: `https://archive-api.open-meteo.com/v1/archive`
- Pronósticos archivados: `https://historical-forecast-api.open-meteo.com/v1/forecast`
- Aire: `https://air-quality-api.open-meteo.com/v1/air-quality`
- Mar: `https://marine-api.open-meteo.com/v1/marine`
- Geocodificación: `https://geocoding-api.open-meteo.com/v1/search`
- Cómo: El pronóstico y el histórico requieren `latitude` y `longitude`; la geocodificación, `name` (sin parámetros dan 400). El histórico es reanálisis en malla, no una estación. (`weather_data`, `weather_models`)
- Licencia: CC BY 4.0; uso gratuito no comercial (hasta 10 000 llamadas al día).

### CHELSA, CRU, WorldClim · `responde`
Normales climáticas en ráster.
- CRU: `https://crudata.uea.ac.uk/cru/data/hrg/`
- WorldClim: `https://www.worldclim.org/data/index.html`
- CHELSA: `https://chelsa-climate.org/`
- Cómo: La antigua página de descargas de CHELSA da 404: entra por la portada.
- Licencia: CHELSA CC BY 4.0; los demás según producto.

### GloFAS y EFAS (Copernicus EWDS) · `clave`
Caudal, escorrentía y humedad del suelo modelados, 0,05°, desde 1979.
- Conjunto: `https://ewds.climate.copernicus.eu/datasets/cems-glofas-historical`
- Cómo usar la API: `https://ewds.climate.copernicus.eu/how-to-api`
- API (proceso GloFAS): `https://ewds.climate.copernicus.eu/api/retrieve/v1/processes/cems-glofas-historical`
- Visor: `https://global-flood.emergency.copernicus.eu/`
- Cómo: Token personal guardado en el programa. Usa siempre un rectángulo: sin recorte cada día pesa unos 90 MB. Con longitudes negativas (caso de RD) el recorte puede salir desplazado: compara la extensión del resultado con la pedida. Es modelo, no aforo. (`ewds_download`)
- Licencia: Productos Copernicus; aceptar la licencia una vez.

## Geología y peligros

### Servicios geológicos · `responde` (USGS mrdata: `falló`)
Unidades de roca y fallas.
- OneGeology: `https://portal.onegeology.org/`
- USGS: `https://mrdata.usgs.gov/`
- BGS: `https://www.bgs.ac.uk/geological-data/`
- Cómo: Para RD usa el Servicio Geológico Nacional (rd.md).
- Licencia: Según servicio.

### Sismos, inundaciones y desastres · `OK` (sismos)
Eventos con fecha y lugar.
- Sismos USGS: `https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson`
- GDACS: `https://www.gdacs.org/gdacsapi/api/events/geteventlist/SEARCH`
- Observatorio de inundaciones: `https://floodobservatory.colorado.edu/`
- ReliefWeb v2: `https://api.reliefweb.int/v2/`
- Cómo: ReliefWeb cambió: la versión 1 ya no funciona (410); la 2 exige un `appname` aprobado.
- Licencia: Según fuente.

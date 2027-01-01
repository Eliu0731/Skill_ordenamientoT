---
name: fuentes-datos-publicos
description: Dónde encontrar datos de acceso público de República Dominicana y del mundo (límites, censo, minería, parcelas, geología, topografía, ambiente, agua, clima, sismos, DEM, suelos, satélite, radar, población, especies y más), con direcciones de servicios, forma de consultarlos, licencia y estado comprobado. Úsala siempre que se pidan datos, capas, mapas, estadísticas o cifras de un lugar, haya que descargar o citar una fuente, o se pregunte dónde está un dato, aunque no se mencione la palabra fuente.
---

# Fuentes de datos públicos: República Dominicana y mundo

Esta skill dice **dónde está cada dato y cómo pedirlo**. No contiene los datos: consulta siempre el servicio en vivo antes de dar una cifra.

No es un inventario de todo lo público que existe. Son las fuentes revisadas; para lo que falte, ver «Si el dato no está aquí».

## Cómo usarla

1. Busca la necesidad en la tabla de abajo.
2. Abre **solo** el archivo de referencia indicado.
3. Consulta el servicio, di la fuente, la licencia y la fecha.

| Archivo | Contiene |
|---|---|
| `references/rd.md` | Fuentes de República Dominicana, con consultas de ejemplo |
| `references/mundo-base.md` | Mapa base, calles, edificios, límites, población, nombres, catálogos, portales de países |
| `references/mundo-terreno-clima.md` | Relieve, suelos, clima, agua, geología, peligros |
| `references/mundo-satelite-naturaleza.md` | Imágenes de satélite y radar, cobertura del suelo, bosques, especies |

## Índice por necesidad

### República Dominicana (`references/rd.md`)

| Necesito | Primera opción | Alternativa |
|---|---|---|
| Provincias, municipios, distritos municipales | IDERD (oficial) | ONE, geoBoundaries |
| Población, censo, indicadores | Portal Geoestadístico ONE | datos.gob.do |
| Pobreza, vivienda, servicios por barrio | SIUBEN | ONE |
| Áreas protegidas, zonas de vida, lagunas, presas, suelos | SIGEO RD | |
| Concesiones mineras | Catastro Minero (DGM) | |
| Parcelas | Registro Inmobiliario | |
| Hojas topográficas 1:50 000 | NGA E733 (tienda del USGS) | |
| Mapa geológico 1:50 000 | Servicio Geológico Nacional | |
| Estaciones de lluvia y caudal, curvas IDF | DATAGUA | INDOMET en datos.gob.do |
| Sismos | Servicio de sismos del USGS | Centro Nacional de Sismología (UASD) |
| Emergencias y alertas | COE | INDOMET |
| Economía | Banco Central | |
| Compras públicas | DGCP datos abiertos | |
| Otros datos del Gobierno | datos.gob.do | |

### Mundo (también sirve para RD)

| Necesito | Primera opción | Archivo |
|---|---|---|
| Calles, edificios, puntos de interés | OpenStreetMap, Overture | base |
| Nombres de pueblos, montañas, ríos | GeoNames | base |
| Límites de otros países | geoBoundaries, HDX | base |
| Elevación (DEM) | GEM-15 (15 m), OpenTopography | terreno-clima |
| Textura del suelo | SoilGrids (250 m) | terreno-clima |
| Clima pasado y pronóstico | Open-Meteo | terreno-clima |
| Caudal modelado e inundaciones | GloFAS (EWDS) | terreno-clima |
| Imagen óptica (Sentinel, Landsat) | Planetary Computer, Copernicus | satelite-naturaleza |
| Imagen diaria, incendios | NASA GIBS y FIRMS | satelite-naturaleza |
| Radar, humedad del suelo | ASF (Sentinel-1, NISAR) | satelite-naturaleza |
| Cobertura del suelo y superficie construida | Esri 10 m, GAIA, GHSL | satelite-naturaleza |
| Especies | GBIF | satelite-naturaleza |

## Marcas de estado

Comprobadas el **1 de enero de 2027** desde un equipo en RD. Los servicios cambian: si una falla, dilo y usa la alternativa.

| Marca | Significa |
|---|---|
| `OK` | Una consulta real devolvió datos |
| `responde` | La dirección contestó; no se probó una descarga |
| `falló` | Dio error o no contestó ese día |
| `clave` | Pide cuenta o clave gratuita; no se probó la descarga |
| `navegador` | Rechaza programas automáticos; la abre la persona |

## Reglas

- **Cita** institución, producto, licencia y fecha de consulta. Muchas fuentes dominicanas no publican licencia: dilo y cita a la institución.
- **No inventes cifras.** Si el servicio no responde, di que no se pudo obtener.
- **No saltes bloqueos** (captcha, control anti-robots, inicio de sesión). Explica a la persona qué hacer en su navegador.
- **Nunca pidas contraseñas, claves ni tokens en el chat.** La persona los guarda en los ajustes de su programa.
- **Antes de descargar**, di nombre del archivo, fuente y tamaño, y espera permiso.
- **Alturas** de picos y nacientes: del modelo de elevación. GeoNames da nombres y posiciones, no alturas fiables.
- **Límites oficiales** de RD: IDERD u ONE antes que fuentes globales, porque los conteos difieren.
- **Dato modelado no es medición** (SoilGrids, GloFAS, reanálisis, humedad NISAR). Dilo al presentarlo.

## Si el dato no está aquí

1. RD: busca en datos.gob.do (`/api/3/action/package_search?q=`) y en las capas de la ONE.
2. Mundo: STAC Index, HDX, Source Cooperative.
3. Después, búsqueda web en la página de la institución productora.
4. Di claramente que la fuente es nueva y no está comprobada.

## Si trabajas dentro del complemento de QGIS

Las referencias indican entre paréntesis la herramienta del complemento (`qgis_claude_agent`) cuando existe. Fuera de él, usa las direcciones tal cual.

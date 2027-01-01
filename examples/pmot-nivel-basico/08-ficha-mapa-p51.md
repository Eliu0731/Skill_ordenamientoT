# Ficha de mapa: P51 — Zonificación de usos preferentes

> **Ejemplo ficticio.** Ficha ilustrativa basada en `templates/ficha-mapa.md`. No es un plano oficial.

## 1. Identificación

| Campo | Valor |
|---|---|
| Código | P51 |
| Título | Zonificación de usos preferentes |
| Plan / proyecto | PMOT de Santa Clara del Yuna (ficticio) |
| Ámbito | Municipio completo |
| Nivel territorial | Municipal; PMOT Básico |
| Fase | Planificación |
| Horizonte temporal | 2027-2037 |
| Versión y fecha | v01 / 2027-01-01 |
| Responsable | OPU |
| Estado | Ejemplo / no oficial |

## 2. Pregunta y mensaje

- **Pregunta de decisión:** ¿Qué usos se proponen en cada zona del municipio y con qué condición?
- **Mensaje principal:** el crecimiento urbano se concentra en la zona U2, se consolida U1, se protege el corredor F1 y se mantiene la llanura A1 para producción agropecuaria.
- **Lector principal:** autoridades locales, OPU, CDM y equipos técnicos.
- **Uso previsto:** informe técnico, taller de socialización y expediente de aprobación.
- **Qué no debe concluirse:** este mapa no es una norma aprobada ni una autorización de uso del suelo para un predio individual.

## 3. Escala y referencia

- **Escala de salida:** 1:25.000.
- **Tamaño de hoja:** A1/A2 para exposición; A3 como reducción de informe (indicar la escala resultante).
- **Extensión:** `380000, 2080000, 390000, 2091800` (EPSG:32619).
- **CRS / datum / EPSG:** WGS 84 / UTM zona 19N (EPSG:32619).
- **Unidad de análisis:** zona de ordenación; municipio ficticio de 118 km².
- **Unidad mínima de mapeo:** 0,25 ha; las manchas menores se agregan a la zona vecina y se documenta.
- **Base:** ortofoto actualizada y límites oficiales del IGN (en un caso real).

## 4. Datos y capas

| Nº | Capa | Fuente | Fecha | Uso |
|---|---|---|---|---|
| 1 | Límite municipal | IGN / gobierno local | 2027 | Ámbito |
| 2 | Zonificación de usos preferentes | `05-zonificacion.csv` / `zonificacion.geojson` | v01 | Categoría |
| 3 | Condicionante de inundación | `condicionante-inundacion.geojson` | v01 | Superposición |
| 4 | Asentamientos y equipamientos | `S22` | 2026 | Referencia |
| 5 | Red vial | `S23` | 2026 | Referencia |
| 6 | Riesgo | `D12` | 2026 | Condicionante |
| 7 | Patrimonio | `S24` | 2026 | Condicionante |

Los archivos de ejemplo son ilustrativos; en un caso real se documentan fuente, escala, fecha y licencia de cada capa.

## 5. Clasificación y leyenda

| Clase | Categoría | Clasificación | Calificación | Color | Trama | Norma |
|---|---|---|---|---|---|---|
| F1 | Conservación y restauración | no urbanizable | forestal | `#1B5E20` | sólida | N-01 |
| A1 | Agropecuario de llanura | no urbanizable | agropecuario | `#EAB308` | sólida | N-02 |
| U1 | Consolidación urbana | urbano | urbanizado | `#B91C1C` | sólida | N-03 |
| U2 | Expansión urbana prioritaria | urbanizable | urbanizado | `#F59E0B` | sólida | N-04 |
| C-RI | Corredor de inundación | condicionante | no aplica | `#2563EB` | diagonal | N-05 |

El condicionante C-RI se superpone a las zonas y no modifica su categoría; se rige por la norma complementaria N-05.

## 6. Composición

- Título, subtítulo, código y horizonte.
- Mapa principal con las cuatro zonas y el corredor de inundación.
- Leyenda jerárquica: primero categorías; después condicionantes.
- Escala gráfica, norte y grilla de coordenadas.
- Recuadro de localización regional.
- Fuentes, fecha, versión y nota de estado.
- Nota visible: "Ejemplo ilustrativo. Datos ficticios. No es un plano oficial".
- Número de hoja: 1 de 1.

## 7. Control de calidad

- [x] CRS y extensión documentados.
- [x] Zonas sin huecos ni solapes (verificado en el GeoJSON: 118 km²).
- [x] Leyenda ↔ atributos de las capas.
- [x] Códigos y normas ↔ matriz normativa.
- [x] Condicionante separado de las categorías.
- [x] Áreas suman 11.800 ha.
- [x] Escala, norte y fuentes.
- [x] Etiquetas legibles y nota de estado.
- [x] Revisión visual del mapa ilustrativo.
- [ ] Validación oficial: pendiente; este es un ejemplo.

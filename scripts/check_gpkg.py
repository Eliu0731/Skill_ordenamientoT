#!/usr/bin/env python3
"""Auditoría básica y de solo lectura de un GeoPackage.

No valida topología ni geometrías con GDAL: revisa metadatos, capas,
CRS, extensión, conteos, nulos de geometría y atributos. Para topología,
geometrías inválidas y cruces espaciales usa GDAL/QGIS/PostGIS.

Uso:
    python check_gpkg.py ruta/al/archivo.gpkg
    python check_gpkg.py archivo.gpkg --json
    python check_gpkg.py archivo.gpkg --strict   # sale con código 1 si hay avisos

Sólo usa la biblioteca estándar. Es de solo lectura.
"""
from __future__ import annotations

import argparse
import json
import os
import sqlite3
import sys
from pathlib import Path
from urllib.parse import quote


def quote_ident(name: str) -> str:
    return '"' + name.replace('"', '""') + '"'


def as_json_value(value):
    if isinstance(value, (bytes, bytearray)):
        return f"<{len(value)} bytes>"
    return value


def audit(path: str) -> dict:
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"No existe el archivo: {path}")
    if not p.is_file():
        raise ValueError(f"No es un archivo: {path}")

    # URI absoluta, sólo lectura. sqlite acepta file:///C:/...
    uri = "file:" + quote(str(p.resolve()).replace("\\", "/"), safe="/:") + "?mode=ro"
    conn = sqlite3.connect(uri, uri=True)
    conn.row_factory = sqlite3.Row
    try:
        tables = {
            row[0]
            for row in conn.execute(
                "SELECT name FROM sqlite_master WHERE type IN ('table','view')"
            )
        }
        if "gpkg_contents" not in tables:
            raise ValueError("No parece un GeoPackage válido: falta gpkg_contents.")
        if "gpkg_spatial_ref_sys" not in tables:
            raise ValueError("No parece un GeoPackage válido: falta gpkg_spatial_ref_sys.")

        contents = [
            dict(row)
            for row in conn.execute(
                "SELECT table_name, data_type, srs_id, min_x, min_y, max_x, max_y, "
                "description, last_change FROM gpkg_contents ORDER BY table_name"
            )
        ]
        geom_cols = {}
        if "gpkg_geometry_columns" in tables:
            for row in conn.execute(
                "SELECT table_name, column_name, geometry_type_name, srs_id, z, m "
                "FROM gpkg_geometry_columns"
            ):
                geom_cols[row["table_name"]] = dict(row)

        srs = {}
        for row in conn.execute(
            "SELECT srs_id, srs_name, organization, organization_coordsys_id, definition "
            "FROM gpkg_spatial_ref_sys"
        ):
            srs[row["srs_id"]] = dict(row)

        layers = []
        attribute_tables = []
        warnings_total = []

        for c in contents:
            table = c["table_name"]
            qt = quote_ident(table)
            if c["data_type"] != "features":
                try:
                    n = conn.execute(f"SELECT COUNT(*) FROM {qt}").fetchone()[0]
                except sqlite3.Error as exc:
                    attribute_tables.append({
                        "table": table,
                        "data_type": c["data_type"],
                        "error": str(exc),
                    })
                    continue
                cols = [r["name"] for r in conn.execute(f"PRAGMA table_info({qt})")]
                attribute_tables.append({
                    "table": table,
                    "data_type": c["data_type"],
                    "rows": n,
                    "columns": cols,
                })
                continue

            g = geom_cols.get(table)
            layer_warnings = []
            if g is None:
                layer_warnings.append("Sin entrada en gpkg_geometry_columns")
                geom_col = None
                geom_type = None
            else:
                geom_col = g["column_name"]
                geom_type = g["geometry_type_name"]

            try:
                total = conn.execute(f"SELECT COUNT(*) FROM {qt}").fetchone()[0]
            except sqlite3.Error as exc:
                layer_warnings.append(f"No se pudo contar: {exc}")
                total = None

            null_geoms = None
            if total is not None and geom_col:
                try:
                    qc = quote_ident(geom_col)
                    null_geoms = conn.execute(
                        f"SELECT COUNT(*) FROM {qt} WHERE {qc} IS NULL"
                    ).fetchone()[0]
                except sqlite3.Error as exc:
                    layer_warnings.append(f"No se pudo contar geometrías nulas: {exc}")

            try:
                cols_info = [dict(r) for r in conn.execute(f"PRAGMA table_info({qt})")]
            except sqlite3.Error as exc:
                cols_info = []
                layer_warnings.append(f"No se pudieron leer campos: {exc}")

            fields = [c["name"] for c in cols_info if c["name"] != geom_col]
            srs_info = srs.get(c.get("srs_id"))
            if c.get("srs_id") is not None and srs_info is None:
                layer_warnings.append(f"SRS {c.get('srs_id')} no está en gpkg_spatial_ref_sys")
            if total == 0:
                layer_warnings.append("La capa no tiene entidades")
            if null_geoms:
                layer_warnings.append(f"{null_geoms} entidad(es) sin geometría")
            if all(c.get(k) is None for k in ("min_x", "min_y", "max_x", "max_y")):
                layer_warnings.append("Extensión no registrada o nula en gpkg_contents")
            if geom_type and geom_type.upper() == "GEOMETRY":
                layer_warnings.append("Tipo de geometría genérico ('GEOMETRY'); revisar si es mixto")
            if not fields:
                layer_warnings.append("La capa no tiene campos de atributos (sólo geometría)")
            if len(fields) > 0 and any(c["notnull"] == 0 for c in cols_info if c["name"] != geom_col):
                # no es un aviso por sí solo; se informa en el detalle
                pass

            warnings_total.extend(f"{table}: {w}" for w in layer_warnings)
            layers.append({
                "table": table,
                "description": c.get("description"),
                "data_type": c.get("data_type"),
                "geometry_column": geom_col,
                "geometry_type": geom_type,
                "srs_id": c.get("srs_id"),
                "srs": srs_info,
                "extent": {
                    "min_x": c.get("min_x"),
                    "min_y": c.get("min_y"),
                    "max_x": c.get("max_x"),
                    "max_y": c.get("max_y"),
                },
                "features": total,
                "null_geometries": null_geoms,
                "fields": fields,
                "columns": cols_info,
                "last_change": c.get("last_change"),
                "warnings": layer_warnings,
            })

        return {
            "path": str(p.resolve()),
            "size_bytes": p.stat().st_size,
            "srs_count": len(srs),
            "feature_layers": layers,
            "attribute_tables": attribute_tables,
            "warnings": warnings_total,
        }
    finally:
        conn.close()


def fmt_extent(ext: dict) -> str:
    vals = [ext.get(k) for k in ("min_x", "min_y", "max_x", "max_y")]
    if any(v is None for v in vals):
        return "(no registrada)"
    return ", ".join(f"{v:.6g}" for v in vals)


def as_markdown(report: dict) -> str:
    lines = [
        "# Auditoría básica de GeoPackage",
        "",
        f"- **Archivo:** `{report['path']}`",
        f"- **Tamaño:** {report['size_bytes']:,} bytes",
        f"- **Capas vectoriales:** {len(report['feature_layers'])}",
        f"- **Tablas sin geometría:** {len(report['attribute_tables'])}",
        f"- **SRS declarados:** {report['srs_count']}",
        "",
        "> Auditoría de metadatos y conteos de solo lectura. No sustituye la validación topológica ni la revisión de geometrías con GDAL/QGIS/PostGIS.",
        "",
    ]
    for layer in report["feature_layers"]:
        srs = layer.get("srs") or {}
        srs_text = "desconocido"
        if srs:
            org = srs.get("organization") or ""
            code = srs.get("organization_coordsys_id")
            srs_text = f"{srs.get('srs_name') or ''} ({org} {code})".strip()
        lines += [
            f"## Capa `{layer['table']}`",
            "",
            f"- **Geometría:** {layer.get('geometry_type')} (`{layer.get('geometry_column')}`)",
            f"- **CRS:** {srs_text} — SRS ID {layer.get('srs_id')}",
            f"- **Extensión:** {fmt_extent(layer['extent'])}",
            f"- **Entidades:** {layer.get('features')}",
            f"- **Geometrías nulas:** {layer.get('null_geometries')}",
            f"- **Campos:** {', '.join(layer.get('fields') or []) or '(ninguno)'}",
        ]
        if layer.get("last_change"):
            lines.append(f"- **Último cambio:** {layer['last_change']}")
        if layer.get("warnings"):
            lines.append("- **Avisos:**")
            lines += [f"  - {w}" for w in layer["warnings"]]
        else:
            lines.append("- **Avisos:** ninguno")
        lines.append("")

    if report["attribute_tables"]:
        lines += ["## Tablas sin geometría", ""]
        for t in report["attribute_tables"]:
            if "error" in t:
                lines.append(f"- `{t['table']}`: error — {t['error']}")
            else:
                lines.append(
                    f"- `{t['table']}`: {t.get('rows')} filas; campos: "
                    f"{', '.join(t.get('columns') or [])}"
                )
        lines.append("")

    lines += [
        "## Resumen",
        "",
        f"- Capas con avisos: {sum(1 for l in report['feature_layers'] if l['warnings'])}",
        f"- Avisos totales: {len(report['warnings'])}",
    ]
    if report["warnings"]:
        lines += ["", "### Lista de avisos", ""]
        lines += [f"- {w}" for w in report["warnings"]]
    lines += [
        "",
        "Siguiente paso recomendado: validación geométrica/topológica con GDAL/QGIS/PostGIS y revisión de la leyenda frente a los atributos.",
    ]
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Auditoría básica de GeoPackage (solo lectura)")
    parser.add_argument("gpkg", help="Ruta al archivo .gpkg")
    parser.add_argument("--json", action="store_true", help="Salida JSON")
    parser.add_argument("--strict", action="store_true", help="Salir con 1 si hay avisos")
    args = parser.parse_args(argv)
    try:
        report = audit(args.gpkg)
    except Exception as exc:  # noqa: BLE001 - mensaje claro para CLI
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2, default=as_json_value))
    else:
        print(as_markdown(report), end="")
    if args.strict and report["warnings"]:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

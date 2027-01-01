#!/usr/bin/env python3
"""Planificación de escala y unidad mínima de mapeo (MMU).

Calcula, para una escala de salida, cuántos metros representa 1 mm en el
terreno y qué superficie mínima (ha) corresponde a un cuadrado de lado
`--side-mm` mm en el papel. Es una convención operativa: la MMU real
depende de la fuente, del objeto del mapa y de la norma aplicable.

Uso:
    python plan_mmu.py --scale 25000
    python plan_mmu.py --series 5000 10000 25000 50000 100000 250000
    python plan_mmu.py --series --side-mm 2 --json

Sólo usa la biblioteca estándar.
"""
from __future__ import annotations

import argparse
import json
import sys


DEFAULT_SERIES = [1_000, 5_000, 10_000, 25_000, 50_000, 100_000, 250_000, 1_000_000]


def compute(scale: float, side_mm: float) -> dict:
    if scale <= 0:
        raise ValueError("La escala debe ser un denominador positivo (p. ej. 25000).")
    if side_mm <= 0:
        raise ValueError("El lado de la MMU debe ser positivo (mm).")
    m_per_mm = scale / 1000.0
    mm_area = side_mm * side_mm
    area_m2 = (side_mm * scale / 1000.0) ** 2
    area_ha = area_m2 / 10_000.0
    return {
        "scale": scale,
        "side_mm": side_mm,
        "mm2": round(mm_area, 6),
        "m_per_mm": round(m_per_mm, 6),
        "mmu_m2": round(area_m2, 6),
        "mmu_ha": round(area_ha, 6),
    }


def fmt_num(x: float) -> str:
    if abs(x - round(x)) < 1e-9:
        return f"{int(round(x))}"
    return f"{x:.4f}".rstrip("0").rstrip(".")


def as_markdown(rows: list[dict], side_mm: float) -> str:
    lines = [
        f"# Escala y unidad mínima de mapeo (MMU)",
        "",
        f"Convención: cuadrado de {fmt_num(side_mm)} mm de lado "
        f"({fmt_num(side_mm * side_mm)} mm²) en el mapa impreso.",
        "",
        "| Escala | 1 mm en el terreno | Lado MMU en terreno | Superficie MMU |",
        "|---|---:|---:|---:|",
    ]
    for r in rows:
        s = fmt_num(r["scale"])
        lines.append(
            f"| 1:{s} | {fmt_num(r['m_per_mm'])} m | "
            f"{fmt_num(r['side_mm'] * r['m_per_mm'])} m | "
            f"{fmt_num(r['mmu_ha'])} ha |"
        )
    lines += [
        "",
        "Fórmula: `MMU_ha = (side_mm × scale / 1000)² / 10000`.",
        "1 ha = 10 000 m²; 1 km² = 100 ha.",
        "",
        "Recuerda: la escala de salida no puede superar la precisión de la fuente.",
        "Declara la MMU, la escala de las fuentes y el CRS métrico usado.",
    ]
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Escala y MMU para cartografía territorial")
    parser.add_argument("--scale", type=float, help="Denominador de escala (p. ej. 25000)")
    parser.add_argument(
        "--series",
        nargs="*",
        type=float,
        metavar="ESCALA",
        help="Lista de escalas; si se usa sin valores, emplea una serie estándar",
    )
    parser.add_argument("--side-mm", type=float, default=2.0, help="Lado del cuadrado MMU en mm (por defecto 2)")
    parser.add_argument("--json", action="store_true", help="Salida JSON")
    args = parser.parse_args(argv)

    if args.scale is None and args.series is None:
        parser.error("Indica --scale o --series")
    scales: list[float] = []
    if args.scale is not None:
        scales.append(args.scale)
    if args.series is not None:
        scales.extend(args.series if args.series else DEFAULT_SERIES)
    # mantiene el orden y elimina duplicados
    seen = set()
    unique = []
    for s in scales:
        if s not in seen:
            seen.add(s)
            unique.append(s)
    try:
        rows = [compute(s, args.side_mm) for s in unique]
    except ValueError as exc:
        parser.error(str(exc))

    if args.json:
        print(json.dumps(rows, ensure_ascii=False, indent=2))
    else:
        print(as_markdown(rows, args.side_mm), end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())

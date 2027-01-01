#!/usr/bin/env python3
"""Busca un término en el corpus dominicano de la skill (textos extraídos de los PDF).

Uso:
    python buscar_rd.py "nivel básico"
    python buscar_rd.py "artículo 21" --doc ley
    python buscar_rd.py "Mapa 2" --doc pnot --max 20
    python buscar_rd.py "presión hídrica" --doc pnot --context 400
    python buscar_rd.py --list

Alias de --doc: pnot, pnot-indice, pnot-nota, guia2023, guia2016, ley,
codigos, usos, pnot-toc, ley-indice. Sin --doc busca en el corpus principal
(excluye índices y TOC para no duplicar).
"""
from __future__ import annotations

import argparse
import os
import re
import sys
import unicodedata
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent / "references" / "fuentes-rd"

ALIASES = {
    "pnot": "pnot-2024-2054-estructura-consultas.txt",
    "pnot-indice": "pnot-indice-comentado-2024-2054.txt",
    "pnot-nota": "pnot-nota-conceptual-2023.txt",
    "guia2023": "guia-pmot-2023.txt",
    "guia2016": "guia-pmot-2016.txt",
    "ley": "ley-368-22.txt",
    "codigos": "codigos-mapas-herramienta5.txt",
    "usos": "usos-suelo-agropecuario-rd.txt",
    "pnot-toc": "pnot-toc-consultas.txt",
    "ley-indice": "ley-368-22-indice-articulos.txt",
}
MAIN_DOCS = [
    "pnot-2024-2054-estructura-consultas.txt",
    "pnot-indice-comentado-2024-2054.txt",
    "pnot-nota-conceptual-2023.txt",
    "guia-pmot-2023.txt",
    "guia-pmot-2016.txt",
    "ley-368-22.txt",
    "codigos-mapas-herramienta5.txt",
    "usos-suelo-agropecuario-rd.txt",
]
DISPLAY = {
    "pnot-2024-2054-estructura-consultas.txt": "PNOT",
    "pnot-indice-comentado-2024-2054.txt": "PNOT índice",
    "pnot-nota-conceptual-2023.txt": "PNOT nota",
    "guia-pmot-2023.txt": "Guía PMOT 2023",
    "guia-pmot-2016.txt": "Guía PMOT 2016",
    "ley-368-22.txt": "Ley 368-22",
    "codigos-mapas-herramienta5.txt": "Codigos Mapas",
    "usos-suelo-agropecuario-rd.txt": "Uso agropecuario",
    "pnot-toc-consultas.txt": "PNOT TOC",
    "ley-368-22-indice-articulos.txt": "Ley índice",
}


def normalize(s: str) -> str:
    """Minúsculas y sin diacríticos, preservando la longitud en lo posible."""
    out = []
    for ch in s:
        if ord(ch) < 128:
            out.append(ch.lower())
            continue
        decomposed = unicodedata.normalize("NFD", ch)
        base = "".join(c for c in decomposed if unicodedata.category(c) != "Mn")
        out.append(base.lower() if len(base) == 1 else ch.lower())
    return "".join(out)


def load_pages(path: Path) -> list[tuple[int, str]]:
    text = path.read_text(encoding="utf-8")
    parts = re.split(r"===== PAGINA (\d+) =====", text)
    pages = []
    if len(parts) == 1:
        pages.append((1, text))
    else:
        for i in range(1, len(parts), 2):
            pages.append((int(parts[i]), parts[i + 1]))
    return pages


def resolve_docs(doc: str | None) -> list[str]:
    if doc is None:
        return [d for d in MAIN_DOCS if (BASE / d).exists()]
    if doc in ALIASES:
        return [ALIASES[doc]]
    p = BASE / doc
    if p.exists():
        return [doc]
    if (BASE / (doc + ".txt")).exists():
        return [doc + ".txt"]
    raise SystemExit(f"Documento no encontrado: {doc}. Usa --list para ver los alias.")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Buscar en el corpus dominicano de la skill")
    parser.add_argument("term", nargs="?", help="Término o frase a buscar (sin distinguir mayúsculas/acentos)")
    parser.add_argument("--doc", help="Alias o nombre de archivo (pnot, ley, guia2023, etc.)")
    parser.add_argument("--max", type=int, default=12, help="Máximo de resultados (por defecto 12)")
    parser.add_argument("--context", type=int, default=260, help="Caracteres de contexto (por defecto 260)")
    parser.add_argument("--list", action="store_true", help="Listar documentos/alias")
    args = parser.parse_args(argv)

    if args.list:
        print("Alias:")
        for k, v in ALIASES.items():
            print(f"  {k:12s} -> {v}")
        print("\nCorpus principal:")
        for d in MAIN_DOCS:
            print(f"  {d}")
        return 0
    if not args.term:
        parser.error("Indica un término o usa --list")

    term = normalize(args.term)
    # Permitir que los espacios del término casen con cualquier espacio en el texto
    # (los artículos de la ley aparecen con doble espacio: "Artículo  21.-").
    pattern = re.compile(r"\s+".join(re.escape(part) for part in term.split()))
    docs = resolve_docs(args.doc)
    shown = 0
    for doc in docs:
        path = BASE / doc
        if not path.exists():
            print(f"AVISO: no existe {path}", file=sys.stderr)
            continue
        for page, body in load_pages(path):
            nb = normalize(body)
            for m in pattern.finditer(nb):
                if shown >= args.max:
                    print(f"\n[... se alcanzó --max {args.max}]")
                    return 0
                idx = m.start()
                a = max(0, idx - args.context // 2)
                b = min(len(body), m.end() + args.context // 2)
                snippet = re.sub(r"\s+", " ", body[a:b]).strip()
                print(f"\n[{DISPLAY.get(doc, doc)} | p.{page}] ...{snippet}...")
                shown += 1
    if shown == 0:
        print(f"Sin coincidencias para: {args.term}")
    else:
        print(f"\n({shown} resultado(s))")
    return 0


if __name__ == "__main__":
    sys.exit(main())

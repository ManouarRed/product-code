"""Command line interface for generating the next product codes."""

from __future__ import annotations

import argparse
import json
from typing import Iterable, List, Sequence, Tuple

from .categories import TARGET_CATEGORIES
from .generator import CategoryNotFoundError, ProductCodeGenerator


def parse_category_path(value: str) -> Tuple[str, ...]:
    """Parse a category path passed on the command line."""

    separators = [">", "/"]
    for sep in separators:
        if sep in value:
            parts = [part.strip() for part in value.split(sep)]
            return tuple(part for part in parts if part)
    return (value.strip(),)


def build_argument_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Generate next product codes from an XML catalog.",
    )
    parser.add_argument(
        "xml_file",
        help="Path to the XML file containing product definitions.",
    )
    parser.add_argument(
        "--category",
        "-c",
        action="append",
        default=None,
        help=(
            "Category path to generate the next code for. Use '>' or '/' to "
            "separate nested levels, for example: 'Men>T-shirts'. "
            "Can be specified multiple times."
        ),
    )
    parser.add_argument(
        "--all",
        action="store_true",
        help="Generate next codes for all predefined categories.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output the results as JSON instead of plain text.",
    )
    return parser


def main(args: Sequence[str] | None = None) -> int:
    parser = build_argument_parser()
    namespace = parser.parse_args(args)

    categories: Iterable[Tuple[str, ...]]
    if namespace.all:
        categories = TARGET_CATEGORIES
    else:
        if not namespace.category:
            parser.error("Specify at least one --category or use --all.")
        categories = tuple(parse_category_path(value) for value in namespace.category)

    generator = ProductCodeGenerator(namespace.xml_file)

    try:
        results = generator.generate_for_categories(categories)
    except CategoryNotFoundError as exc:
        parser.error(str(exc))
        return 2

    if namespace.json:
        serialisable = {
            " > ".join(path): code for path, code in results.items()
        }
        print(json.dumps(serialisable, indent=2))
    else:
        for path, code in results.items():
            print(f"{' > '.join(path)}: {code}")

    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())

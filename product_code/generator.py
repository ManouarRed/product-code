"""Core logic for computing the next product code from an XML catalog."""

from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path
from typing import DefaultDict, Dict, Iterable, Iterator, List, Sequence, Tuple

from .categories import TARGET_CATEGORIES, normalise_path

_CODE_PATTERN = re.compile(r"^([A-Za-z]+)(\d+)$")


class CodeFormatError(ValueError):
    """Raised when a product code does not match the expected pattern."""


class CategoryNotFoundError(KeyError):
    """Raised when a requested category does not exist in the XML catalog."""


class ProductCodeGenerator:
    """Generate new product codes based on an imported XML product catalog."""

    def __init__(self, xml_file: Path | str) -> None:
        self.xml_path = Path(xml_file)
        if not self.xml_path.exists():
            raise FileNotFoundError(f"XML file not found: {self.xml_path}")
        self._codes_by_category: Dict[Tuple[str, ...], List[str]] = self._load_codes()

    def _load_codes(self) -> Dict[Tuple[str, ...], List[str]]:
        """Parse the XML document and index codes by category path."""

        tree = ET.parse(self.xml_path)
        root = tree.getroot()
        codes: DefaultDict[Tuple[str, ...], List[str]] = defaultdict(list)

        for path, code in self._iter_product_codes(root):
            codes[path].append(code)

        return dict(codes)

    def _iter_product_codes(
        self, node: ET.Element, path: Sequence[str] | None = None
    ) -> Iterator[Tuple[Tuple[str, ...], str]]:
        """Yield (category path, code) for every product element."""

        path = list(path or [])
        name = node.attrib.get("name")
        if name:
            path.append(name.strip())

        for child in node:
            if child.tag.lower() == "product":
                code = child.attrib.get("code")
                if not code:
                    continue
                yield normalise_path(path), code.strip()
            else:
                yield from self._iter_product_codes(child, path)

        if name:
            path.pop()

    def get_last_code(self, category_path: Sequence[str]) -> str:
        """Return the highest product code for the given category path."""

        path = normalise_path(category_path)
        codes = self._codes_by_category.get(path)
        if not codes:
            raise CategoryNotFoundError(
                f"No products found for category path: {' > '.join(path)}"
            )

        return max(codes, key=_code_sort_key)

    def generate_next_code(self, category_path: Sequence[str]) -> str:
        """Generate the next code for the given category path."""

        last_code = self.get_last_code(category_path)
        prefix, digits = _split_code(last_code)
        next_number = int(digits) + 1
        return f"{prefix}{next_number:0{len(digits)}d}"

    def generate_for_categories(
        self, categories: Iterable[Sequence[str]] | None = None
    ) -> Dict[Tuple[str, ...], str]:
        """Generate the next codes for the supplied category paths."""

        categories = categories or TARGET_CATEGORIES
        return {tuple(cat): self.generate_next_code(cat) for cat in categories}


def _split_code(code: str) -> Tuple[str, str]:
    match = _CODE_PATTERN.match(code)
    if not match:
        raise CodeFormatError(f"Code does not match expected pattern: {code}")
    prefix, digits = match.groups()
    return prefix, digits


def _code_sort_key(code: str) -> Tuple[str, int]:
    prefix, digits = _split_code(code)
    return prefix, int(digits)


__all__ = [
    "CodeFormatError",
    "CategoryNotFoundError",
    "ProductCodeGenerator",
]

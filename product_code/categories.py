"""Definitions for target product categories."""

from __future__ import annotations

from typing import List, Sequence, Tuple

# Define the category hierarchy we need to support. Each tuple represents the
# sequence of category names from top-level category down to a specific product
# type.
TARGET_CATEGORIES: List[Tuple[str, ...]] = [
    ("Footwear",),
    ("Men", "T-shirts"),
    ("Men", "Sweatshirts"),
    ("Men", "Shorts,Trousers and Sweatpants"),
    ("Men", "Jackets"),
    ("Men", "Tracksuits"),
    ("Women", "T-shirts"),
    ("Women", "Sweatshirts"),
    ("Women", "Shorts,Trousers, leggings and Sweatpants"),
    ("Women", "Skirts"),
    ("Women", "Jackets"),
    ("Women", "Tracksuits"),
    ("Socks",),
    ("Caps",),
]


def normalise_path(path: Sequence[str]) -> Tuple[str, ...]:
    """Return a tuple with category names normalised for dictionary keys."""

    return tuple(part.strip() for part in path)


__all__ = ["TARGET_CATEGORIES", "normalise_path"]

"""Utility package for generating product codes from XML catalogs."""

from .generator import ProductCodeGenerator
from .categories import TARGET_CATEGORIES

__all__ = ["ProductCodeGenerator", "TARGET_CATEGORIES"]

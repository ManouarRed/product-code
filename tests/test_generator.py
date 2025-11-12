import pytest

from product_code.generator import (
    CategoryNotFoundError,
    CodeFormatError,
    ProductCodeGenerator,
)


XML_PATH = "sample_data/products.xml"


def test_generate_next_code_for_specific_category():
    generator = ProductCodeGenerator(XML_PATH)
    assert generator.generate_next_code(["Men", "T-shirts"]) == "DR20396"


def test_generate_for_all_categories():
    generator = ProductCodeGenerator(XML_PATH)
    results = generator.generate_for_categories()

    assert results[("Footwear",)] == "FW10003"
    assert results[("Men", "Sweatshirts")] == "SW30011"
    assert results[("Women", "Skirts")] == "SK01006"
    assert results[("Caps",)] == "CP05011"


def test_missing_category_raises_error():
    generator = ProductCodeGenerator(XML_PATH)
    with pytest.raises(CategoryNotFoundError):
        generator.generate_next_code(["Children", "T-shirts"])


def test_invalid_code_format_raises_error(tmp_path):
    xml_file = tmp_path / "invalid.xml"
    xml_file.write_text(
        """
        <catalog>
          <category name=\"Men\">
            <subcategory name=\"T-shirts\">
              <product code=\"INVALID\" />
            </subcategory>
          </category>
        </catalog>
        """.strip()
    )

    generator = ProductCodeGenerator(xml_file)
    with pytest.raises(CodeFormatError):
        generator.generate_next_code(["Men", "T-shirts"])


def test_category_parser_accepts_custom_list():
    generator = ProductCodeGenerator(XML_PATH)
    # Use a subset to ensure function honours the provided list
    subset = [("Footwear",), ("Socks",)]
    results = generator.generate_for_categories(subset)
    assert set(results) == set(subset)

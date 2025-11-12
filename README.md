# Product Code Generator

This project provides a small Python utility that reads an XML catalog of
products and generates the next code for each of the required product
categories:

- Footwear
- Men (T-shirts, Sweatshirts, Shorts,Trousers and Sweatpants, Jackets, Tracksuits)
- Women (T-shirts, Sweatshirts, Shorts,Trousers, leggings and Sweatpants, Skirts, Jackets, Tracksuits)
- Socks
- Caps

The generator inspects the XML data, finds the latest code used in each category
and returns the next sequential code (for example, `DR20394` becomes `DR20395`).

## Requirements

- Python 3.10+
- `pytest` (for running the test suite)

Install dependencies with:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Usage

The `product_code` package exposes both a Python API and a command line
interface.

### Command line

```
python -m product_code.cli sample_data/products.xml --all
```

Outputs:

```
Footwear: FW10003
Men > T-shirts: DR20396
...
```

To request a specific category, pass the `--category` argument. Separate nested
levels with `>` or `/`:

```
python -m product_code.cli sample_data/products.xml --category "Men>T-shirts"
```

Use `--json` to serialise the response instead of printing plain text.

### Python API

```
from product_code import ProductCodeGenerator

generator = ProductCodeGenerator("sample_data/products.xml")
next_code = generator.generate_next_code(["Men", "T-shirts"])
print(next_code)  # DR20396
```

## Running tests

```
pytest
```

A sample XML file is included under `sample_data/products.xml` for convenience.

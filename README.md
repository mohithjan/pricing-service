# shop-pricing-service

A small Python checkout pricing engine for calculating item subtotals, discounts,
shipping, platform fees, tax, and order totals.

## Run the tests

Install the test dependency and run the regression suite:

```bash
python -m pip install -r requirements.txt
python -m pytest -v
```

## Use in VSCode

Open this folder in VSCode, install the Python extension, and select your Python
interpreter with **Python: Select Interpreter** from the Command Palette. Open a
terminal in VSCode, install the requirements, then run `python -m pytest -v`.
You can also use the **Testing** panel to discover and run the pytest tests.

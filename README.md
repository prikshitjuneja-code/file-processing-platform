# File Processing Platform

Small Python implementation for processing CSV, JSON and XML files. It validates the input, parses the content and returns the number of records found.

## Project Structure

```text
project/
├── src/
│   ├── processors/
│   │   ├── base_processor.py
│   │   ├── csv_processor.py
│   │   ├── json_processor.py
│   │   └── xml_processor.py
│   ├── factory/
│   │   └── processor_factory.py
│   └── main.py
├── tests/
│   └── test_process_file.py
├── README.md
└── pyproject.toml
```

## Setup

Python 3.9 or newer is enough.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

The application itself uses only the Python standard library. The `dev` extra installs coverage tooling for reports.

## Run the Application

```bash
python3 -m src.main
```

Example usage from Python:

```python
import logging

from src.main import process_file

logging.basicConfig(level=logging.INFO, format="%(message)s")

result = process_file("csv", "id,name\n1,John\n2,Mary")
logging.info(result)
```

Output:

```python
{"record_count": 2}
```

## Run Tests

```bash
python3 -m unittest discover
```

## Test Coverage

```bash
coverage run -m unittest discover
coverage report
coverage html
```

The HTML coverage report is generated at `htmlcov/index.html`.

## Code Flow

```text
process_file(type, content)
    -> validate file type and content
    -> ProcessorFactory.get_factory(type) returns the matching factory
    -> factory creates the processor
    -> processor counts records
    -> return {"record_count": count}
```

## Design Patterns Used

### Strategy Pattern

Each file type has its own processor class with the same `count_records` method. The main function does not need to know the parsing details for CSV, JSON or XML.

### Abstract Factory Pattern

`ProcessorFactory` is responsible for choosing the correct concrete factory based on the file type. Each concrete factory knows how to create one processor type.

To add a new type like YAML, add a `YamlProcessor`, then add a matching `YamlProcessorFactory`:

Then add one condition in `ProcessorFactory.get_factory`. No changes are needed in `process_file`.

## Error Handling

The application raises `ValueError` with clear messages:

- `Unsupported file type: yaml`
- `File content cannot be empty`
- `Invalid CSV`
- `Invalid JSON`
- `Invalid XML`
- `JSON content must be an array`
- `File Type Must Be according to Content`

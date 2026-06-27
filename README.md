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

## Flow Diagram

```text
                 +-----------------------------+
                 | process_file(type, content) |
                 +--------------+--------------+
                                |
                                v
                 +-----------------------------+
                 | Validate file type/content  |
                 +--------------+--------------+
                                |
                                v
                 +-----------------------------+
                 | ProcessorFactory.get_factory|
                 | selects concrete factory    |
                 +--------------+--------------+
                                |
                  +-------------+-------------+
                  |             |             |
                  v             v             v
          +-------------+ +-------------+ +-------------+
          | CSV Factory | | JSON Factory| | XML Factory |
          +------+------+ +------+------+ +------+------+
                 |               |               |
                 v               v               v
          +-------------+ +-------------+ +-------------+
          | CSV         | | JSON        | | XML         |
          | Processor   | | Processor   | | Processor   |
          +------+------+ +------+------+ +------+------+
                 |               |               |
                 +---------------+---------------+
                                 |
                                 v
                 +-----------------------------+
                 | Validate and parse content  |
                 +--------------+--------------+
                                |
                                v
                 +-----------------------------+
                 | Return {"record_count": n}  |
                 +-----------------------------+
```

## Design Pattern Explanation

### Strategy Pattern

Each file type has its own processor class with the same `count_records` method:

- `CsvProcessor`
- `JsonProcessor`
- `XmlProcessor`

This keeps parsing logic separate for each format. `process_file` does not need to know how CSV, JSON or XML records are counted.

### Abstract Factory Pattern

`ProcessorFactory` chooses the correct concrete factory based on the requested file type. Each concrete factory knows how to create one processor type:

- `CsvProcessorFactory`
- `JsonProcessorFactory`
- `XmlProcessorFactory`

To add a new type like YAML, add a `YamlProcessor`, then add a matching `YamlProcessorFactory`:

```python
class YamlProcessorFactory(FileProcessorFactory):
    def create_processor(self):
        return YamlProcessor()
```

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

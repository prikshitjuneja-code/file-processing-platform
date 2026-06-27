import json

from src.processors.base_processor import FileProcessor


class JsonProcessor(FileProcessor):
    def count_records(self, file_content):
        try:
            data = json.loads(file_content)
        except json.JSONDecodeError as exc:
            raise ValueError("Invalid JSON") from exc

        if not isinstance(data, list):
            raise ValueError("JSON content must be an array")

        return len(data)

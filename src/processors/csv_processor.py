import csv
from io import StringIO

from src.processors.base_processor import FileProcessor


class CsvProcessor(FileProcessor):
    def count_records(self, file_content):
        stripped_content = file_content.strip()

        if stripped_content.startswith(("{", "[", "<")):
            raise ValueError("Invalid CSV")

        try:
            rows = list(csv.reader(StringIO(file_content), strict=True))
        except csv.Error as exc:
            raise ValueError("Invalid CSV") from exc

        non_empty_rows = [row for row in rows if any(cell.strip() for cell in row)]

        if not non_empty_rows:
            raise ValueError("File content cannot be empty")

        header = non_empty_rows[0]
        column_count = len(header)

        if column_count == 0:
            raise ValueError("Invalid CSV")

        for row in non_empty_rows[1:]:
            if len(row) != column_count:
                raise ValueError("Invalid CSV")

        return max(len(non_empty_rows) - 1, 0)

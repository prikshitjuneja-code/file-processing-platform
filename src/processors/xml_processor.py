import xml.etree.ElementTree as ET

from src.processors.base_processor import FileProcessor


class XmlProcessor(FileProcessor):
    def count_records(self, file_content):
        try:
            root = ET.fromstring(file_content)
        except ET.ParseError as exc:
            raise ValueError("Invalid XML") from exc

        return len(list(root))

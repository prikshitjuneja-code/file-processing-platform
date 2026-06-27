from abc import ABC, abstractmethod

from src.processors.csv_processor import CsvProcessor
from src.processors.json_processor import JsonProcessor
from src.processors.xml_processor import XmlProcessor


class FileProcessorFactory(ABC):
    @abstractmethod
    def create_processor(self):
        pass


class CsvProcessorFactory(FileProcessorFactory):
    def create_processor(self):
        return CsvProcessor()


class JsonProcessorFactory(FileProcessorFactory):
    def create_processor(self):
        return JsonProcessor()


class XmlProcessorFactory(FileProcessorFactory):
    def create_processor(self):
        return XmlProcessor()


class ProcessorFactory:
    @classmethod
    def get_factory(cls, file_type):
        if file_type == "csv":
            return CsvProcessorFactory()

        if file_type == "json":
            return JsonProcessorFactory()

        if file_type == "xml":
            return XmlProcessorFactory()

        raise ValueError(f"Unsupported file type: {file_type}")

    @classmethod
    def get_processor(cls, file_type):
        normalized_type = str(file_type).strip().lower()
        factory = cls.get_factory(normalized_type)
        return factory.create_processor()

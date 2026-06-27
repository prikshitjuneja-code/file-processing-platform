from abc import ABC, abstractmethod


class FileProcessor(ABC):
    @abstractmethod
    def count_records(self, file_content):
        pass

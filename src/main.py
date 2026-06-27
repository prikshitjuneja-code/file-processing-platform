import logging

from src.factory.processor_factory import ProcessorFactory


logger = logging.getLogger(__name__)


def process_file(file_type, file_content):
    if file_type is None or not str(file_type).strip():
        raise ValueError("File type cannot be empty")

    if file_content is None or not str(file_content).strip():
        raise ValueError("File content cannot be empty")

    processor = ProcessorFactory.get_processor(file_type)
    record_count = processor.count_records(file_content)

    return {"record_count": record_count}


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")

    sample_files = {
        "csv": "id,name\n1,John\n2,Mary",
        "json": '[{"id": 1}, {"id": 2}]',
        "xml": "<records><record><id>1</id></record><record><id>2</id></record></records>",
    }

    for file_type, content in sample_files.items():
        logger.info("%s: %s", file_type, process_file(file_type, content))

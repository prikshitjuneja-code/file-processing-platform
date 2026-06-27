import unittest

from src.main import process_file


class ProcessFileTests(unittest.TestCase):
    def test_csv_parsing_counts_rows_without_header(self):
        content = "id,name\n1,John\n2,Mary"

        result = process_file("csv", content)

        self.assertEqual(result, {"record_count": 2})

    def test_json_parsing_counts_items(self):
        content = '[{"id": 1}, {"id": 2}]'

        result = process_file("json", content)

        self.assertEqual(result, {"record_count": 2})

    def test_xml_parsing_counts_child_records(self):
        content = "<records><record><id>1</id></record><record><id>2</id></record></records>"

        result = process_file("xml", content)

        self.assertEqual(result, {"record_count": 2})

    def test_file_type_is_case_insensitive(self):
        content = "id,name\n1,John"

        result = process_file("CSV", content)

        self.assertEqual(result, {"record_count": 1})

    def test_unsupported_file_type(self):
        with self.assertRaisesRegex(ValueError, "Unsupported file type: yaml"):
            process_file("yaml", "name: John")

    def test_empty_content(self):
        with self.assertRaisesRegex(ValueError, "File content cannot be empty"):
            process_file("csv", "   ")

    def test_empty_file_type(self):
        with self.assertRaisesRegex(ValueError, "File type cannot be empty"):
            process_file("", "id,name\n1,John")

    def test_malformed_json(self):
        with self.assertRaisesRegex(ValueError, "Invalid JSON"):
            process_file("json", '[{"id": 1},]')

    def test_csv_content_is_not_accepted_as_json(self):
        with self.assertRaisesRegex(ValueError, "Invalid JSON"):
            process_file("json", "id,name\n1,John")

    def test_json_must_be_array(self):
        with self.assertRaisesRegex(ValueError, "JSON content must be an array"):
            process_file("json", '{"id": 1}')

    def test_malformed_xml(self):
        with self.assertRaisesRegex(ValueError, "Invalid XML"):
            process_file("xml", "<records><record></records>")

    def test_csv_content_is_not_accepted_as_xml(self):
        with self.assertRaisesRegex(ValueError, "Invalid XML"):
            process_file("xml", "id,name\n1,John")

    def test_json_content_is_not_accepted_as_csv(self):
        with self.assertRaisesRegex(ValueError, "Invalid CSV"):
            process_file("csv", '[{"id": 1}]')

    def test_xml_content_is_not_accepted_as_csv(self):
        with self.assertRaisesRegex(ValueError, "Invalid CSV"):
            process_file("csv", "<records><record /></records>")

    def test_csv_rows_must_match_header_columns(self):
        with self.assertRaisesRegex(ValueError, "Invalid CSV"):
            process_file("csv", "id,name\n1,John,extra")


if __name__ == "__main__":
    unittest.main()

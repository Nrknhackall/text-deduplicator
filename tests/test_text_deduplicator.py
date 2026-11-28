import unittest

from text_deduplicator import deduplicate


class DeduplicatorTests(unittest.TestCase):
    def test_stable_first_occurrence_order(self):
        self.assertEqual(deduplicate("b\na\nb\n"), [("b", 2), ("a", 1)])

    def test_preserves_first_original_line(self):
        self.assertEqual(deduplicate("Hello\nhello", ignore_case=True), [("Hello", 2)])

    def test_case_sensitive_by_default(self):
        self.assertEqual(deduplicate("A\na"), [("A", 1), ("a", 1)])

    def test_unicode_casefold(self):
        self.assertEqual(deduplicate("Straße\nSTRASSE", ignore_case=True), [("Straße", 2)])

    def test_normalize_whitespace(self):
        self.assertEqual(deduplicate("a  b\na b", normalize_whitespace=True), [("a  b", 2)])

    def test_whitespace_sensitive_by_default(self):
        self.assertEqual(deduplicate("a b\na  b"), [("a b", 1), ("a  b", 1)])

    def test_blank_lines_deduplicated(self):
        self.assertEqual(deduplicate("\nA\n\n"), [("", 2), ("A", 1)])

    def test_empty_input(self):
        self.assertEqual(deduplicate(""), [])

    def test_counts_reported(self):
        self.assertEqual(deduplicate("x\nx\ny"), [("x", 2), ("y", 1)])

    def test_combined_normalization(self):
        self.assertEqual(deduplicate(" Hello   World \nhello world", ignore_case=True, normalize_whitespace=True), [(" Hello   World ", 2)])

    def test_unicode_lines_preserved(self):
        self.assertEqual(deduplicate("東京\n大阪\n東京"), [("東京", 2), ("大阪", 1)])

    def test_newline_styles(self):
        self.assertEqual(deduplicate("a\r\nb\r\na\r\n"), [("a", 2), ("b", 1)])


if __name__ == "__main__":
    unittest.main()

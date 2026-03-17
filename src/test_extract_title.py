import unittest

from generate_page import extract_title


class TestExtractTitle(unittest.TestCase):

    def test_simple_title(self):
        md = "# Hello"
        self.assertEqual(extract_title(md), "Hello")

    def test_title_with_spaces(self):
        md = "#   Hello World   "
        self.assertEqual(extract_title(md), "Hello World")

    def test_title_in_document(self):
        md = """
Some text

# My Title

More text
"""
        self.assertEqual(extract_title(md), "My Title")

    def test_no_title(self):
        md = "This document has no title"

        with self.assertRaises(Exception):
            extract_title(md)
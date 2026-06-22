#!/usr/bin/env python3
"""Unit tests for frontmatter_fix.py"""
import os
import tempfile
import shutil
import unittest
import datetime

from frontmatter_fix import (
    has_frontmatter,
    extract_title,
    extract_description,
    category_and_tags,
    build_frontmatter,
    process_file,
    read_text,
    write_text,
)


class TestHasFrontmatter(unittest.TestCase):

    def test_with_valid_frontmatter(self):
        text = "---\ntitle: Hello\n---\nContent here"
        self.assertTrue(has_frontmatter(text))

    def test_with_leading_whitespace(self):
        text = "  \n---\ntitle: Hello\n---\n"
        self.assertTrue(has_frontmatter(text))

    def test_without_frontmatter(self):
        text = "# Hello World\nSome content"
        self.assertFalse(has_frontmatter(text))

    def test_empty_string(self):
        self.assertFalse(has_frontmatter(""))

    def test_dashes_not_at_start(self):
        text = "Some text\n---\ntitle: Hello\n---\n"
        self.assertFalse(has_frontmatter(text))

    def test_only_dashes(self):
        text = "---\n"
        self.assertTrue(has_frontmatter(text))


class TestExtractTitle(unittest.TestCase):

    def test_title_from_h1(self):
        text = "# My Great Title\nSome content"
        self.assertEqual(extract_title(text, "file.md"), "My Great Title")

    def test_title_from_h1_with_extra_spaces(self):
        text = "#   Spaced Title   \nContent"
        self.assertEqual(extract_title(text, "file.md"), "Spaced Title")

    def test_title_picks_first_heading(self):
        text = "# First Title\n## Second\n# Third"
        self.assertEqual(extract_title(text, "file.md"), "First Title")

    def test_no_heading_falls_back_to_filename(self):
        text = "Just some plain text without heading"
        self.assertEqual(extract_title(text, "/path/to/my-doc.md"), "my-doc")

    def test_filename_strips_extension(self):
        text = "No heading here"
        self.assertEqual(extract_title(text, "README.md"), "README")

    def test_h2_not_matched(self):
        text = "## Not an H1\nContent"
        self.assertEqual(extract_title(text, "fallback.md"), "fallback")

    def test_heading_after_content(self):
        text = "Some intro\n# Actual Title\nMore content"
        self.assertEqual(extract_title(text, "file.md"), "Actual Title")


class TestExtractDescription(unittest.TestCase):

    def test_basic_paragraph(self):
        text = "# Title\n\nThis is a description paragraph."
        desc = extract_description(text)
        self.assertEqual(desc, "This is a description paragraph.")

    def test_skips_headings(self):
        text = "# Title\n## Subtitle\nActual content here."
        desc = extract_description(text)
        self.assertEqual(desc, "Actual content here.")

    def test_skips_images(self):
        text = "![image](url)\nReal description text."
        desc = extract_description(text)
        self.assertEqual(desc, "Real description text.")

    def test_skips_code_fence_markers(self):
        # extract_description skips lines starting with ``` but not their contents
        text = "```go\nfmt.Println()\n```\nDescription after code."
        desc = extract_description(text)
        self.assertEqual(desc, "fmt.Println() Description after code.")

    def test_truncates_at_220_chars(self):
        long_text = "A" * 300
        desc = extract_description(long_text)
        self.assertEqual(len(desc), 220)

    def test_empty_text(self):
        desc = extract_description("")
        self.assertEqual(desc, "")

    def test_only_headings(self):
        text = "# Title\n## Subtitle\n### Sub-sub"
        desc = extract_description(text)
        self.assertEqual(desc, "")

    def test_multiline_paragraph(self):
        text = "First line of paragraph.\nSecond line of paragraph."
        desc = extract_description(text)
        self.assertEqual(desc, "First line of paragraph. Second line of paragraph.")

    def test_collapses_whitespace(self):
        text = "Word1   Word2\tWord3"
        desc = extract_description(text)
        self.assertEqual(desc, "Word1 Word2 Word3")

    def test_stops_at_empty_line_after_paragraph(self):
        text = "First paragraph.\n\nSecond paragraph."
        desc = extract_description(text)
        self.assertEqual(desc, "First paragraph.")


class TestCategoryAndTags(unittest.TestCase):

    def test_golang_path(self):
        cat, tags = category_and_tags(os.path.join("golang", "核心知识点", "test.md"))
        self.assertEqual(cat, "golang")
        self.assertEqual(tags, ["核心知识点"])

    def test_single_level(self):
        cat, tags = category_and_tags("test.md")
        self.assertEqual(cat, "test.md")
        self.assertEqual(tags, [])

    def test_middleware_path(self):
        cat, tags = category_and_tags(os.path.join("中间件", "redis", "核心知识点", "file.md"))
        self.assertEqual(cat, "中间件")
        self.assertEqual(tags, ["redis"])

    def test_empty_string(self):
        cat, tags = category_and_tags("")
        self.assertEqual(cat, "")
        self.assertEqual(tags, [])


class TestBuildFrontmatter(unittest.TestCase):

    def test_basic_frontmatter(self):
        fm = build_frontmatter("Test Title", "A description", "golang", ["核心知识点"])
        self.assertIn("---", fm)
        self.assertIn("title: Test Title", fm)
        self.assertIn("description: A description", fm)
        self.assertIn("author: 小白debug", fm)
        self.assertIn("category: golang", fm)
        self.assertIn("  - 核心知识点", fm)
        self.assertIn(f"date: {datetime.date.today().isoformat()}", fm)

    def test_frontmatter_starts_and_ends_correctly(self):
        fm = build_frontmatter("T", "D", "cat", ["tag"])
        lines = fm.strip().split("\n")
        self.assertEqual(lines[0], "---")
        self.assertEqual(lines[-1], "---")

    def test_multiple_tags(self):
        fm = build_frontmatter("T", "D", "cat", ["tag1", "tag2", "tag3"])
        self.assertIn("  - tag1", fm)
        self.assertIn("  - tag2", fm)
        self.assertIn("  - tag3", fm)

    def test_no_tags(self):
        fm = build_frontmatter("T", "D", "cat", [])
        self.assertIn("tags:", fm)
        self.assertNotIn("  - ", fm)


class TestReadWriteText(unittest.TestCase):

    def setUp(self):
        self.tmpdir = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.tmpdir)

    def test_write_and_read(self):
        path = os.path.join(self.tmpdir, "test.txt")
        write_text(path, "hello world")
        self.assertEqual(read_text(path), "hello world")

    def test_unicode(self):
        path = os.path.join(self.tmpdir, "unicode.txt")
        content = "中文内容 日本語 한국어"
        write_text(path, content)
        self.assertEqual(read_text(path), content)

    def test_overwrite(self):
        path = os.path.join(self.tmpdir, "over.txt")
        write_text(path, "first")
        write_text(path, "second")
        self.assertEqual(read_text(path), "second")


class TestProcessFile(unittest.TestCase):

    def setUp(self):
        self.tmpdir = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.tmpdir)

    def test_adds_frontmatter_to_file_without(self):
        path = os.path.join(self.tmpdir, "test.md")
        write_text(path, "# My Title\n\nSome content here.")
        result = process_file(path, os.path.join("golang", "核心知识点", "test.md"))
        self.assertTrue(result)
        content = read_text(path)
        self.assertTrue(content.startswith("---\n"))
        self.assertIn("title: My Title", content)
        self.assertIn("# My Title", content)

    def test_skips_file_with_existing_frontmatter(self):
        path = os.path.join(self.tmpdir, "existing.md")
        write_text(path, "---\ntitle: Existing\n---\n# Title\nContent")
        result = process_file(path, os.path.join("golang", "existing.md"))
        self.assertFalse(result)

    def test_preserves_original_content(self):
        path = os.path.join(self.tmpdir, "preserve.md")
        original = "# Original Title\n\nOriginal content with **bold**."
        write_text(path, original)
        process_file(path, "preserve.md")
        content = read_text(path)
        self.assertIn(original, content)

    def test_description_populated_from_content(self):
        path = os.path.join(self.tmpdir, "desc.md")
        write_text(path, "# Title\n\nThis is the description text.")
        process_file(path, os.path.join("cat", "desc.md"))
        content = read_text(path)
        self.assertIn("description: This is the description text.", content)

    def test_category_from_path(self):
        path = os.path.join(self.tmpdir, "cat_test.md")
        write_text(path, "# Title\n\nContent")
        process_file(path, os.path.join("中间件", "redis", "cat_test.md"))
        content = read_text(path)
        self.assertIn("category: 中间件", content)
        self.assertIn("  - redis", content)


if __name__ == "__main__":
    unittest.main()

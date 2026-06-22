#!/usr/bin/env python3
"""Unit tests for gen.py"""
import os
import tempfile
import shutil
import unittest

from gen import create_folders_and_files


class TestCreateFoldersAndFiles(unittest.TestCase):

    def setUp(self):
        self.tmpdir = tempfile.mkdtemp()
        self.orig_cwd = os.getcwd()
        os.chdir(self.tmpdir)

    def tearDown(self):
        os.chdir(self.orig_cwd)
        shutil.rmtree(self.tmpdir)

    def _write_directory_file(self, content):
        path = os.path.join(self.tmpdir, "目录.md")
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        return path

    def test_creates_chapter_folder(self):
        path = self._write_directory_file("第一章：Python 基础知识\n")
        create_folders_and_files(path)
        self.assertTrue(os.path.isdir("第一章：Python 基础知识"))

    def test_creates_topic_files(self):
        content = "第一章：基础\n变量与类型\n函数定义\n"
        path = self._write_directory_file(content)
        create_folders_and_files(path)
        self.assertTrue(os.path.isfile("第一章：基础/变量与类型.md"))
        self.assertTrue(os.path.isfile("第一章：基础/函数定义.md"))

    def test_topic_file_has_h1_title(self):
        content = "第一章：基础\nHello World\n"
        path = self._write_directory_file(content)
        create_folders_and_files(path)
        with open("第一章：基础/Hello World.md", "r", encoding="utf-8") as f:
            text = f.read()
        self.assertEqual(text, "# Hello World\n\n")

    def test_multiple_chapters(self):
        content = "第一章：入门\n基础语法\n第二章：进阶\n高级特性\n"
        path = self._write_directory_file(content)
        create_folders_and_files(path)
        self.assertTrue(os.path.isdir("第一章：入门"))
        self.assertTrue(os.path.isdir("第二章：进阶"))
        self.assertTrue(os.path.isfile("第一章：入门/基础语法.md"))
        self.assertTrue(os.path.isfile("第二章：进阶/高级特性.md"))

    def test_skips_empty_lines(self):
        content = "第一章：基础\n\n\n变量\n\n"
        path = self._write_directory_file(content)
        create_folders_and_files(path)
        self.assertTrue(os.path.isfile("第一章：基础/变量.md"))

    def test_strips_asterisks(self):
        content = "第一章：基础\n*重要概念*\n"
        path = self._write_directory_file(content)
        create_folders_and_files(path)
        self.assertTrue(os.path.isfile("第一章：基础/重要概念.md"))

    def test_replaces_slashes_with_dashes(self):
        content = "第一章：基础\ninput/output操作\n"
        path = self._write_directory_file(content)
        create_folders_and_files(path)
        self.assertTrue(os.path.isfile("第一章：基础/input-output操作.md"))

    def test_topics_before_any_chapter_are_ignored(self):
        content = "orphan_topic\n第一章：基础\n变量\n"
        path = self._write_directory_file(content)
        create_folders_and_files(path)
        self.assertFalse(os.path.isfile("orphan_topic.md"))
        self.assertTrue(os.path.isfile("第一章：基础/变量.md"))

    def test_idempotent_on_existing_dirs(self):
        content = "第一章：基础\n变量\n"
        path = self._write_directory_file(content)
        create_folders_and_files(path)
        create_folders_and_files(path)
        self.assertTrue(os.path.isfile("第一章：基础/变量.md"))


if __name__ == "__main__":
    unittest.main()

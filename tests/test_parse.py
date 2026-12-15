"""Проверки разбора команд эмулятора."""

import unittest

from emulator import CommandError, parse


class ParseTests(unittest.TestCase):
    """Проверяет аргументы, пустой ввод и ошибки."""

    def test_path(self):
        """Сохраняет пробел внутри кавычек."""
        self.assertEqual(parse('cd "a b"'), ("cd", ["a b"]))

    def test_blank(self):
        """Пропускает пустую строку."""
        self.assertEqual(parse("  "), (None, []))

    def test_unclosed(self):
        """Отклоняет незакрытые кавычки."""
        with self.assertRaises(CommandError):
            parse('ls "a')

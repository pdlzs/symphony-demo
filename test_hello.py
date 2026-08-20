"""Tests for the greeting CLI."""

import subprocess
import sys
import unittest

from hello import greet


class GreetTests(unittest.TestCase):
    def test_greet_returns_personalized_greeting(self):
        self.assertEqual(greet("Alice"), "Hello, Alice!")


class CliTests(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run(
            [sys.executable, "hello.py", *args],
            capture_output=True,
            check=True,
            text=True,
        ).stdout

    def test_cli_greets_provided_name(self):
        self.assertEqual(self.run_cli("Alice"), "Hello, Alice!\n")

    def test_cli_greets_world_by_default(self):
        self.assertEqual(self.run_cli(), "Hello, World!\n")

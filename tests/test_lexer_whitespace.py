"""Unit tests for whitespace handling at the start of Lexer input (stdlib unittest)."""
from __future__ import annotations

import io
import itertools
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python-lexical-analyzer"))
from lexer import Lexer  # noqa: E402


def run_tokens(source: str) -> list[str]:
    out = io.StringIO()
    code = 0
    with redirect_stdout(out):
        try:
            Lexer(io.StringIO(source)).analyze()
        except SystemExit as exc:
            code = exc.code if exc.code is not None else 0
    if code != 0:
        raise AssertionError(f"Lexer exited with code {code} on input {source!r}; output={out.getvalue()!r}")
    return out.getvalue().splitlines()


class TestLexerWhitespace(unittest.TestCase):
    def test_leading_whitespace_before_valid_tokens(self):
        body = "if var1\n100 3.14\n"
        expected = ["KEYWORD: if", "IDENTIFIER: var1", "INTEGER: 100", "REAL: 3.14"]
        for prefix in (" ", "\n", "\t", " \n\t  "):
            with self.subTest(prefix=repr(prefix)):
                self.assertEqual(run_tokens(prefix + body), expected)

    def test_empty_and_whitespace_only_inputs_produce_no_tokens(self):
        for source in ("", " ", "\n", " \t \n\n  "):
            with self.subTest(source=repr(source)):
                self.assertEqual(run_tokens(source), [])

    def test_readme_example_output(self):
        self.assertEqual(
            run_tokens("if var1\n100 3.14\n"),
            ["KEYWORD: if", "IDENTIFIER: var1", "INTEGER: 100", "REAL: 3.14"],
        )

    def test_exhaustive_whitespace_separated_streams(self):
        vocab = [
            ("if", "KEYWORD: if"),
            ("else", "KEYWORD: else"),
            ("while", "KEYWORD: while"),
            ("for", "KEYWORD: for"),
            ("var1", "IDENTIFIER: var1"),
            ("count2", "IDENTIFIER: count2"),
            ("100", "INTEGER: 100"),
            ("42", "INTEGER: 42"),
            ("3.14", "REAL: 3.14"),
            ("0.99", "REAL: 0.99"),
        ]
        spaces = [" ", "\n", "\t", " \n\t "]
        checked = 0
        for (wa, ea), (wb, eb), (wc, ec) in itertools.product(vocab, repeat=3):
            for lead, sep1, sep2, trail in itertools.product(spaces, repeat=4):
                src = lead + wa + sep1 + wb + sep2 + wc + trail
                self.assertEqual(run_tokens(src), [ea, eb, ec])
                checked += 1
        self.assertGreater(checked, 10000)


if __name__ == "__main__":
    unittest.main()

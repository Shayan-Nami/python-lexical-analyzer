# Python Lexical Analyzer

A deterministic finite automaton (DFA) lexical analyzer implemented in Python without regular expression libraries. It reads source text character by character and tokenizes keywords, identifiers, integers, and real numbers.

## Supported Tokens

| Token Type | Examples |
| :--- | :--- |
| Keywords | `if`, `else`, `while`, `for` |
| Identifiers | `var1`, `count2` |
| Integers | `100`, `42` |
| Real Numbers | `3.14`, `0.99` |

## State Machine Overview

- **State 1 (Start):** Reads the next character and routes letters to State 2 and digits to State 4.
- **State 2 (Identifiers / Keywords):** Reads alphanumeric characters until whitespace or EOF, then emits `KEYWORD` or `IDENTIFIER`.
- **State 4 (Integers):** Reads digits; transitions to State 5 on `.`, otherwise emits `INTEGER`.
- **State 5 (Real Numbers):** Reads fractional digits and emits `REAL`.
- **State 8 (Accept / Skip Whitespace):** Consumes whitespace and resets back to State 1.

## Usage

Requires Python 3.6 or newer.

```bash
git clone https://github.com/Shayan-Nami/python-lexical-analyzer.git
cd python-lexical-analyzer
python python-lexical-analyzer/lexer.py python-lexical-analyzer/Example.txt
```

Example input (`python-lexical-analyzer/Example.txt`):

```text
if var1
100 3.14
```

Output:

```text
KEYWORD: if
IDENTIFIER: var1
INTEGER: 100
REAL: 3.14
```

## License

MIT License. See [LICENSE](LICENSE).

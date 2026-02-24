# 🔍 Python Lexical Analyzer (State-Machine Based)

![Python Version](https://img.shields.io/badge/python-3.6%2B-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Contributions welcome](https://img.shields.io/badge/contributions-welcome-orange.svg)

A robust, lightweight, and purely Python-based Lexical Analyzer (Lexer). This project demonstrates the foundational phase of compiler design by reading raw source code character by character and grouping them into meaningful sequences called **tokens**. 

It is built entirely from scratch without using regular expression (`re`) libraries, relying instead on a custom **Deterministic Finite Automaton (DFA) / State Machine** architecture.

---

## ✨ Key Features

* **Zero Dependencies:** Built using strictly Python standard libraries.
* **State Machine Architecture:** Implements a clear and educational state transition table.
* **Detailed Tokenization:** Accurately classifies source code into actionable tokens.
* **Robust Error Handling:** Detects and reports invalid characters, malformed identifiers, and invalid number formats with clear console messages.

### Supported Tokens
| Token Type | Description | Example |
| :--- | :--- | :--- |
| **Keywords** | Predefined language reserved words | `if`, `else`, `while`, `for` |
| **Identifiers**| Variable names and function names | `my_var`, `count2` |
| **Integers** | Whole numbers | `42`, `2024` |
| **Real Numbers**| Floating-point numbers with decimals | `3.1415`, `0.99` |

---

## ⚙️ Under the Hood: The State Machine

The core of this Lexer is a state machine that transitions based on the current character being read. Here is a breakdown of the states:

* **State 1 (Start):** The initial state. It reads the first character and branches out (goes to State 2 for letters, State 4 for digits, or triggers an error).
* **State 2 (Identifiers/Keywords):** Continues reading alphanumeric characters. Upon encountering a space or delimiter, it checks if the built string is a keyword or an identifier.
* **State 4 (Integers):** Processes digits. If it encounters a decimal point (`.`), it transitions to State 5. Otherwise, it finalizes the token as an Integer.
* **State 5 (Real Numbers):** Processes the fractional part of a number after a decimal point.
* **State 8 (Accept/Reset):** The accepting state. It finalizes the token generation, resets buffers, skips whitespaces, and returns the machine to State 1 for the next token.

---

## 🚀 Getting Started

### Prerequisites
You only need Python installed on your system.
* Python 3.6 or higher.

### Installation
1. Clone the repository to your local machine:
   ```bash
   git clone [https://github.com/yourusername/python-lexer.git](https://github.com/yourusername/python-lexer.git)



2. Navigate to the project directory:
```bash
cd python-lexer

```



---

## 💻 Usage

1. Create a text file containing the source code you want to analyze (e.g., `input.txt`).
2. Run the analyzer via the command line, passing your text file as an argument.

**Command:**

```bash
python lexer.py input.txt

```

### Example Run

**`input.txt` content:**

```text
if total_score 
100 98.5
while true

```

**Terminal Output:**

```text
KEYWORD: if
IDENTIFIER: total_score
INTEGER: 100
REAL: 98.5
KEYWORD: while
IDENTIFIER: true

```

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!
If you'd like to improve the lexer (e.g., adding string literal parsing, operator recognition like `+`, `-`, `=`, or comments ignoring), feel free to fork the repository and submit a pull request.
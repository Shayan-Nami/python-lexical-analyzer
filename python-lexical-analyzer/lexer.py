import sys
from typing import TextIO


class Lexer:
    def __init__(self, input_file: TextIO):
        self.file = input_file
        self.state = 1
        self.start = 1
        self.loc = 0
        self.current_char = ''
        self.keywords = ['if', 'else', 'while', 'for']

    def is_letter(self, ch: str) -> bool:
        return ch.isalpha()

    def is_digit(self, ch: str) -> bool:
        return ch.isdigit()

    def is_space(self, ch: str) -> bool:
        return ch in [' ', '\n', '\t']

    def is_keyword(self, word: str) -> bool:
        return word in self.keywords

    def fail(self, start: int) -> int:
        if start == 1:
            return 3  
        elif start == 3:
            return 6  
        elif start == 6:
            return 8  
        elif start == 8:
            return -1
        else:
            return -1

    def get_next_char(self) -> str:
        self.current_char = self.file.read(1)
        return self.current_char

    def analyze(self):
        token_buffer = []

        while True:
            if self.state == -1:
                break

            if self.state == 1:
                self.loc = self.file.tell()
                ch = self.get_next_char()
                if self.is_space(ch):
                    continue
                if not ch:
                    break

                if self.is_letter(ch):
                    token_buffer.append(ch)
                    self.state = 2
                elif self.is_digit(ch):
                    token_buffer.append(ch)
                    self.state = 4
                else:
                    self.start = self.fail(self.start)
                    self.state = self.start
                    self.file.seek(self.loc)
                    if self.state == -1:
                        print("Error: Invalid character")
                        sys.exit(1)

            elif self.state == 2:
                ch = self.get_next_char()
                if self.is_letter(ch) or self.is_digit(ch):
                    token_buffer.append(ch)
                elif self.is_space(ch) or not ch:
                    token = ''.join(token_buffer)
                    if self.is_keyword(token):
                        print(f"KEYWORD: {token}")
                    else:
                        print(f"IDENTIFIER: {token}")
                    token_buffer = []
                    self.state = 8
                else:
                    self.start = self.fail(self.start)
                    self.state = self.start
                    self.file.seek(self.loc)
                    token_buffer = []
                    if self.state == -1:
                        print("Error: Invalid identifier")
                        sys.exit(1)

            elif self.state == 4:
                ch = self.get_next_char()
                if self.is_digit(ch):
                    token_buffer.append(ch)
                elif ch == '.':
                    token_buffer.append(ch)
                    self.state = 5
                elif self.is_space(ch) or not ch:
                    print(f"INTEGER: {''.join(token_buffer)}")
                    token_buffer = []
                    self.state = 8
                else:
                    self.start = self.fail(self.start)
                    self.state = self.start
                    self.file.seek(self.loc)
                    token_buffer = []
                    if self.state == -1:
                        print("Error: Invalid integer")
                        sys.exit(1)

            elif self.state == 5:
                ch = self.get_next_char()
                if self.is_digit(ch):
                    token_buffer.append(ch)
                elif self.is_space(ch) or not ch:
                    print(f"REAL: {''.join(token_buffer)}")
                    token_buffer = []
                    self.state = 8
                else:
                    self.start = self.fail(self.start)
                    self.state = self.start
                    self.file.seek(self.loc)
                    token_buffer = []
                    if self.state == -1:
                        print("Error: Invalid real number")
                        sys.exit(1)

            elif self.state == 8:
                ch = self.get_next_char()
                if self.is_space(ch):
                    continue
                elif not ch:
                    break
                else:
                    self.file.seek(self.file.tell() - 1)
                    self.start = 1
                    self.state = 1

            else:
                print("Error: Invalid state")
                sys.exit(1)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python lexer.py <input_file>")
        sys.exit(1)

    try:
        with open(sys.argv[1], 'r') as f:
            lexer = Lexer(f)
            lexer.analyze()
    except FileNotFoundError:
        print(f"Error: File '{sys.argv[1]}' not found")
        sys.exit(1)
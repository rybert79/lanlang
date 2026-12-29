from interpreter import Interpreter
from parser import Parser
from lexer import Lexer
import argparse
import sys

def main():
    arg_parser = argparse.ArgumentParser()
    arg_parser.add_argument("file", help="Path file LanLang yang akan dijalankan", type=str)
    args = arg_parser.parse_args()

    try:
        with open(args.file, "r", encoding="utf-8") as file:
            text = file.read()
    except OSError as error:
        sys.exit(f"Error membuka file: {error}")

    try:
        token = Lexer(text).tokenize()
        program = Parser(token).parse_program()
        Interpreter(program).inter()
    except (SyntaxError, NameError, TypeError, ValueError, ZeroDivisionError) as error:
        sys.exit(f"Error: {error}")


if __name__ == "__main__":
    main()

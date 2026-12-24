from interpreter import Interpreter
from parser import Parser
from lexer import Lexer
import argparse
import sys

arg_parser = argparse.ArgumentParser()
arg_parser.add_argument("file", help="kaih tahu file mana yang harus di eksekusi", type=str)
args = arg_parser.parse_args()

with open(args.file, "r") as file:
    text = file.read()

try:
    token = Lexer(text).tokenize()
    program = Parser(token).parse_program()
    Interpreter(program).inter()
except (SyntaxError, NameError, TypeError, ZeroDivisionError) as error:
    sys.exit(f"Error: {error}")

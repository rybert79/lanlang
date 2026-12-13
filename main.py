from interpreter import Interpreter
from parser import Parser
from lexer import Lexer
import argparse

arg_parser = argparse.ArgumentParser()
arg_parser.add_argument("file", help="kaih tahu file mana yang harus di eksekusi", type=str)
args = arg_parser.parse_args()

with open(args.file, "r") as file:
    text = file.read()

lexer = Lexer(text)
token = Lexer.tokenize(lexer)

parser = Parser(token)
p = Parser.parse_program(parser)

inter = Interpreter(p)
Interpreter.inter(inter)

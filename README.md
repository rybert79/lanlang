# LanLang

A simple interpreted programming language built from scratch using Python.

LanLang is a personal learning project focused on understanding how programming languages work internally, from lexical analysis to code execution.

## Features

- **Lexer** — Converts source code into tokens.
- **Parser** — Processes tokens and builds program structures.
- **Interpreter** — Executes parsed statements.
- **CLI** — Run LanLang source files directly from the terminal.

## Project Structure

```text
LanLang/
├── main.py
├── lexer.py
├── parser.py
├── interpreter.py
├── tokens.py
├── ast_nodes.py
└── program.lang
```

## Getting Started

Clone the repository:

```bash
git clone https://github.com/rybert79/lanlang.git
cd lanlang
```

Run a LanLang program:

```bash
python main.py program.lang
```

## Example

```lanlang
let name = "Rybert"
let age = 16

say("Hello World!")
say(name)
say(age)
```

Output:

```text
Hello World!
Rybert
16
```

## How It Works

LanLang follows a simple execution pipeline:

```text
Source Code
    ↓
Lexer
    ↓
Tokens
    ↓
Parser
    ↓
Program Structures
    ↓
Interpreter
    ↓
Output
```

## Project Status

LanLang is currently in early development. New features and language capabilities will be added gradually.

## Motivation

This project was created as a way to learn Python more deeply and explore the fundamentals of programming language implementation.

---

**Built with Python 🐍**
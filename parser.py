from ast_nodes import VariableDeclaration, Literal, SayStatement, BinaryOperation


class Parser:
    def __init__(self, tokens) -> None:
        self.tokens = tokens
        self.position = 0

    def current_token(self):
        if len(self.tokens) > self.position:
            return self.tokens[self.position]
        else:
            return None

    def location(self, item):
        if item is None or item.line < 0:
            return ""
        return f" (baris {item.line}, kolom {item.column})"

    def advance(self):
        if len(self.tokens) > self.position:
            self.position += 1
        else:
            return None

    def expect(self, token_type, pesan):
        item = self.current_token()
        if item is None or item.type != token_type:
            ditemukan = "akhir file" if item is None else repr(item.value)
            raise SyntaxError(f"{pesan}, tapi ketemu {ditemukan}{self.location(item)}")
        self.advance()
        return item

    def parse_factor(self):
        item = self.current_token()

        if item is not None and item.type in ["NUMBER", "IDENTIFIER", "STRING"]:
            self.advance()
            return Literal(item.value, item.type)

        if item is not None and item.type == "LEFT_PAREN":
            self.advance()
            isi = self.parse_expression()
            self.expect("RIGHT_PAREN", "Harusnya ada ')'")
            return isi

        ditemukan = "akhir file" if item is None else repr(item.value)
        raise SyntaxError(f"Harusnya ada nilai, tapi ketemu {ditemukan}{self.location(item)}")

    def parse_term(self):
        left = self.parse_factor()

        while self.current_token() and self.current_token().type in ["MULTIPLY", "DIVIDE"]:
            op = self.current_token().value
            self.advance()
            left = BinaryOperation(left, op, self.parse_factor())

        return left

    def parse_expression(self):
        left = self.parse_term()

        while self.current_token() and self.current_token().type in ["MINUS", "PLUS"]:
            op = self.current_token().value
            self.advance()
            left = BinaryOperation(left, op, self.parse_term())

        return left

    def parse_variable_declaration(self):
        self.advance()  # lewati "let"
        nama = self.expect("IDENTIFIER", "Harusnya ada nama variabel setelah let").value
        if not nama.isidentifier():
            raise SyntaxError(f"Nama variabel tidak valid: {nama!r}{self.location(self.tokens[self.position - 1])}")
        self.expect("EQUAL", "Harusnya ada '=' setelah nama variabel")
        return VariableDeclaration(nama, self.parse_expression())

    def parse_saystatement(self):
        self.advance()  # lewati "say"
        self.expect("LEFT_PAREN", "Harusnya ada '(' setelah say")
        value = self.parse_expression()
        self.expect("RIGHT_PAREN", "Harusnya ada ')' untuk menutup say")
        return SayStatement(value)

    def parse_program(self):
        parse = []
        while self.current_token():
            item = self.current_token()

            if item.type == "KEYWORD" and item.value == "let":
                parse.append(self.parse_variable_declaration())

            elif item.type == "KEYWORD" and item.value == "say":
                parse.append(self.parse_saystatement())

            else:
                raise SyntaxError(f"Perintah tidak dikenal: {item.value!r}{self.location(item)}")

        return parse

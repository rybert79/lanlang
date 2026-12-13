from ast_nodes import VariableDeclaration, Literal, SayStatement


class Parser:
    def __init__(self, tokens) -> None:
        self.tokens = tokens
        self.position = 0

    def current_token(self):
        if len(self.tokens) > self.position:
            return self.tokens[self.position]
        else:
            return None

    def advance(self):
        if len(self.tokens) > self.position:
            self.position += 1
        else:
            return None

    def parse_variable_declaration(self):
        step = 0
        nama = ""
        while self.current_token():
            item = self.current_token()
            if item.value == "let" and step == 0:
                step += 1

            elif item.type == "IDENTIFIER" and step == 1:
                step += 1
                nama = item.value

            elif item.type == "EQUAL" and step == 2:
                step += 1

            elif item.type in ["STRING", "NUMBER"] and step == 3:
                return (VariableDeclaration(nama, Literal(item.value, item.type)))
            self.advance()

    def parse_saystatement(self):
        step = 0
        literal = ""
        data_type = ""
        while self.current_token():
            item = self.current_token()
            if item.value == "say" and step == 0:
                step += 1

            elif item.type == "LEFT_PAREN" and step == 1:
                step += 1

            elif item.type in ["STRING", "IDENTIFIER"] and step == 2:
                step += 1
                literal += item.value
                data_type += item.type

            elif item.type == "RIGHT_PAREN" and step == 3:
                return (SayStatement(Literal(literal, data_type)))
            self.advance()

    def parse_program(self):
        parse = []
        while self.current_token():
            item = self.current_token()
            if item.value == "let":
                parse.append(self.parse_variable_declaration())

            elif item.value == "say":
                parse.append(self.parse_saystatement())

            self.advance()
        return parse
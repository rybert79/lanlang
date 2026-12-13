from tokens import Token


class Lexer:
    def __init__(self, source) -> None:
        self.source = source.replace("\n", " ")
        self.position = 0
        self.KEYWORD = ["let", "say"]

    def identifikasi(self, value: str, identification=None):
        if identification == "string":
            return Token("STRING", value)

        elif value in self.KEYWORD:
            return Token("KEYWORD", value)

        elif value == "=":
            return Token("EQUAL", value)

        elif value.isdigit():
            return Token("NUMBER", value)

        elif value == "(":
            return Token("LEFT_PAREN", value)

        elif value == ")":
            return Token("RIGHT_PAREN", value)

        elif value == "+":
            return Token("PLUS", value)

        elif value == "-":
            return Token("MINUS", value)

        elif value == "*":
            return Token("MULTIPLY", value)

        elif value == "/":
            return Token("DIVIDE", value)

        else:
            return Token("IDENTIFIER", value)

    def split_diy(self, text):
        pemisah = ["(", ")", '"', " ", "+", "-", "*", "/"]
        temp = ""
        hasil = []
        for i in range(len(text)):

            if text[i] not in pemisah:
                temp += text[i]

            elif text[i] in pemisah:
                if temp:
                    hasil.append(temp)
                hasil.append(text[i])
                temp = ""

        if temp:
            hasil.append(temp)

        return hasil

    def tokenize(self):
        source_baru = [x for x in self.split_diy(self.source) if x != " "]
        tokens = []
        is_string = False
        string = []

        for item in source_baru:
            if item == '"':
                if is_string:
                    tokens.append(self.identifikasi(" ".join(string), identification="string"))
                    string.clear()
                is_string = not is_string

            elif is_string:
                string.append(item)

            if not is_string and item != '"':
                tokens.append(self.identifikasi(item))

        return tokens

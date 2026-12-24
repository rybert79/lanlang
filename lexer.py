from tokens import Token


class Lexer:
    def __init__(self, source) -> None:
        self.source = source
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

    def tokenize(self):
        pemisah = '()"=+-*/'
        tokens = []
        i = 0

        while i < len(self.source):
            char = self.source[i]

            if char.isspace():
                i += 1

            elif char == '"':
                akhir = self.source.find('"', i + 1)
                if akhir == -1:
                    raise SyntaxError('String belum ditutup dengan tanda "')
                isi = self.source[i + 1:akhir]
                tokens.append(self.identifikasi(isi, identification="string"))
                i = akhir + 1

            elif char in pemisah:
                tokens.append(self.identifikasi(char))
                i += 1

            else:
                awal = i
                while (i < len(self.source) and not self.source[i].isspace()
                       and self.source[i] not in pemisah):
                    i += 1
                tokens.append(self.identifikasi(self.source[awal:i]))

        return tokens

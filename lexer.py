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
        line = 1
        column = 1

        while i < len(self.source):
            char = self.source[i]

            if char.isspace():
                if char == "\n":
                    line += 1
                    column = 1
                else:
                    column += 1
                i += 1

            elif char == '"':
                token_line, token_column = line, column
                akhir = self.source.find('"', i + 1)
                if akhir == -1:
                    raise SyntaxError(f'Baris {line}, kolom {column}: string belum ditutup dengan tanda "')
                isi = self.source[i + 1:akhir]
                tokens.append(Token("STRING", isi, token_line, token_column))
                bagian = self.source[i:akhir + 1]
                jumlah_baris = bagian.count("\n")
                if jumlah_baris:
                    line += jumlah_baris
                    column = len(bagian.rsplit("\n", 1)[-1]) + 1
                else:
                    column += len(bagian)
                i = akhir + 1

            elif char in pemisah:
                tokens.append(Token(self.identifikasi(char).type, char, line, column))
                i += 1
                column += 1

            else:
                awal = i
                token_line, token_column = line, column
                while (i < len(self.source) and not self.source[i].isspace()
                       and self.source[i] not in pemisah):
                    i += 1
                value = self.source[awal:i]
                if value.isdigit():
                    token_type = "NUMBER"
                elif value in self.KEYWORD:
                    token_type = "KEYWORD"
                elif value.isidentifier():
                    token_type = "IDENTIFIER"
                else:
                    raise SyntaxError(f"Baris {token_line}, kolom {token_column}: token tidak valid {value!r}")
                tokens.append(Token(token_type, value, token_line, token_column))
                column += len(value)

        return tokens

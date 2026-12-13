class Token:
    def __init__(self, token_type, value, line=-1, column=-1) -> None:
        self.type = token_type
        self.value = value
        self.line = line
        self.column = column


# tokens = Token("KEYWORD", "LET", line=1, column=1)

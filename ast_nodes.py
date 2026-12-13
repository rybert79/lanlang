class VariableDeclaration:
    def __init__(self, name, value) -> None:
        self.name = name
        self.value = value


class SayStatement:
    def __init__(self, value) -> None:
        self.value = value


class BinaryOperation:
    def __init__(self, left, operator, right) -> None:
        self.left = left
        self.operator = operator
        self.right = right


class Literal:
    def __init__(self, value, data_type) -> None:
        self.value = value
        self.data_type = data_type

# p = VariableDeclaration("lop", Literal(0))

from typing import Union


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

    def _resolve(self, operand, variables):
        if isinstance(operand, BinaryOperation):
            value = operand.evaluate(variables)
        else:
            value = operand.resolve(variables)

        # lanlang belum mendukung manipulasi string
        if isinstance(value, str):
            raise TypeError(f"Operator {self.operator} hanya bisa dipakai untuk angka, bukan {value!r}")

        return value

    def evaluate(self, variables) -> Union[int, float]:
        a = self._resolve(self.left, variables)
        b = self._resolve(self.right, variables)

        if self.operator == "+":
            return a + b
        elif self.operator == "-":
            return a - b
        elif self.operator == "*":
            return a * b
        elif self.operator == "/":
            if b == 0:
                raise ZeroDivisionError("Tidak bisa membagi dengan nol")
            return a / b
        else:
            raise ValueError(f"Operator tidak dikenal: {self.operator}")


class Literal:
    def __init__(self, value, data_type) -> None:
        self.value = value
        self.data_type = data_type

    def resolve(self, variables):
        if self.data_type == "NUMBER":
            return int(self.value)

        if self.data_type == "IDENTIFIER":
            if self.value not in variables:
                raise NameError(f"Variabel {self.value!r} belum dibuat")
            return variables[self.value]

        return self.value

# p = VariableDeclaration("lop", Literal(0))

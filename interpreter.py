from ast_nodes import SayStatement, VariableDeclaration, BinaryOperation


class Interpreter:
    def __init__(self, parser) -> None:
        self.variables = {}
        self.parser = parser

    def evaluate(self, node):
        if isinstance(node, BinaryOperation):
            return node.evaluate(self.variables)

        return node.resolve(self.variables)

    def execute_variable_declaration(self, item):
        if item.name in self.variables:
            raise NameError(f"Variabel {item.name!r} sudah dibuat")
        self.variables[item.name] = self.evaluate(item.value)

    def execute_saystatement(self, item):
        print(self.evaluate(item.value))

    def inter(self):
        for item in self.parser:
            if isinstance(item, VariableDeclaration):
                self.execute_variable_declaration(item)

            elif isinstance(item, SayStatement):
                self.execute_saystatement(item)

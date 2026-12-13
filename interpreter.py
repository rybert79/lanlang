from ast_nodes import SayStatement, VariableDeclaration


class Interpreter:
    def __init__(self, parser) -> None:
        self.variables = {}
        self.parser = parser

    def execute_variable_declaration(self, item):
        if item.value.data_type == "NUMBER":
            literal = int(item.value.value)
        else:
            literal = item.value.value
        self.variables[item.name] = literal

    def execute_saystatement(self, item):
        if item.value.data_type == "IDENTIFIER":
            literal = self.variables[item.value.value]

        else:
            literal = item.value.value

        print(literal)

    def inter(self):
        for item in self.parser:
            if isinstance(item, VariableDeclaration):
                self.execute_variable_declaration(item)

            elif isinstance(item, SayStatement):
                self.execute_saystatement(item)

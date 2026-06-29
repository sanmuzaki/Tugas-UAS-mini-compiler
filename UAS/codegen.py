from ast_nodes import *


class CodeGenerator:

    def generate(self, node):

        if node is None:
            return ""

        method = getattr(
            self,
            "gen_" + type(node).__name__,
            self.generic
        )

        return method(node)

    def generic(self, node):
        raise Exception(
            f"Code Generator belum mendukung {type(node).__name__}"
        )

    # ==========================
    # PROGRAM
    # ==========================

    def gen_Program(self, node):

        lines = []

        for stmt in node.statements:
            lines.append(self.generate(stmt))

        return "\n".join(lines)

    # ==========================
    # ASSIGNMENT
    # ==========================

    def gen_Assignment(self, node):

        return f"{node.identifier.name} = {self.generate(node.value)}"

    # ==========================
    # PRINT
    # ==========================

    def gen_Print(self, node):

        return f"print({self.generate(node.expression)})"

    # ==========================
    # IDENTIFIER
    # ==========================

    def gen_Identifier(self, node):

        return node.name

    # ==========================
    # LITERAL
    # ==========================

    def gen_Number(self, node):

        return str(node.value)

    def gen_String(self, node):

        return repr(node.value)

    def gen_Boolean(self, node):

        return "True" if node.value else "False"

    # ==========================
    # BINARY OPERATION
    # ==========================

    def gen_BinaryOperation(self, node):

        left = self.generate(node.left)
        right = self.generate(node.right)

        return f"{left} {node.operator} {right}"

    # ==========================
    # IF
    # ==========================

    def gen_If(self, node):

        cond = self.generate(node.condition)

        result = f"if {cond}:\n"

        if len(node.then_branch) == 0:
            result += "    pass\n"
        else:
            for stmt in node.then_branch:
                result += "    " + self.generate(stmt) + "\n"

        if len(node.else_branch) > 0:

            result += "else:\n"

            for stmt in node.else_branch:
                result += "    " + self.generate(stmt) + "\n"

        return result.rstrip()

    # ==========================
    # WHILE
    # ==========================

    def gen_While(self, node):

        result = f"while {self.generate(node.condition)}:\n"

        if len(node.body) == 0:
            result += "    pass"

        else:

            for stmt in node.body:
                result += "    " + self.generate(stmt) + "\n"

        return result.rstrip()

    # ==========================
    # RETURN
    # ==========================

    def gen_Return(self, node):

        return f"return {self.generate(node.value)}"

    # ==========================
    # FUNCTION
    # ==========================

    def gen_Function(self, node):

        params = ", ".join(node.parameters)

        result = f"def {node.name}({params}):\n"

        if len(node.body) == 0:

            result += "    pass"

        else:

            for stmt in node.body:

                result += "    " + self.generate(stmt) + "\n"

        return result.rstrip()

    # ==========================
    # FUNCTION CALL
    # ==========================

    def gen_FunctionCall(self, node):

        args = ", ".join(
            self.generate(arg)
            for arg in node.arguments
        )

        return f"{node.name}({args})"

    # ==========================
    # BUILTIN
    # ==========================

    def gen_Length(self, node):

        return f"len({self.generate(node.expression)})"

    def gen_ToInteger(self, node):

        return f"int({self.generate(node.expression)})"

    def gen_ToString(self, node):

        return f"str({self.generate(node.expression)})"
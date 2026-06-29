from ast_nodes import *
from symbol_table import SymbolTable


class SemanticAnalyzer:

    def __init__(self):
        self.symbols = SymbolTable()

    def visit(self, node):

        if node is None:
            return None

        method = getattr(
            self,
            "visit_" + type(node).__name__,
            self.generic_visit
        )

        return method(node)

    def generic_visit(self, node):
        raise Exception(
            f"Semantic belum mendukung node {type(node).__name__}"
        )

    # ==========================
    # PROGRAM
    # ==========================

    def visit_Program(self, node):

        for stmt in node.statements:
            self.visit(stmt)

    # ==========================
    # ASSIGNMENT
    # ==========================

    def visit_Assignment(self, node):

        value = self.visit(node.value)

        self.symbols.define(
            node.identifier.name,
            value
        )

        return value

    # ==========================
    # IDENTIFIER
    # ==========================

    def visit_Identifier(self, node):

        if not self.symbols.exists(node.name):

            raise Exception(
                f"Variabel '{node.name}' belum dideklarasikan."
            )

        return self.symbols.get(node.name)

    # ==========================
    # LITERAL
    # ==========================

    def visit_Number(self, node):
        return node.value

    def visit_String(self, node):
        return node.value

    def visit_Boolean(self, node):
        return node.value

    # ==========================
    # PRINT
    # ==========================

    def visit_Print(self, node):

        return self.visit(node.expression)

    # ==========================
    # BINARY OPERATION
    # ==========================

    def visit_BinaryOperation(self, node):

        left = self.visit(node.left)
        right = self.visit(node.right)

        if node.operator == "+":
            return left + right

        elif node.operator == "-":
            return left - right

        elif node.operator == "*":
            return left * right

        elif node.operator == "/":
            return left / right

        elif node.operator == "<":
            return left < right

        elif node.operator == ">":
            return left > right

        elif node.operator == "<=":
            return left <= right

        elif node.operator == ">=":
            return left >= right

        elif node.operator == "==":
            return left == right

        elif node.operator == "!=":
            return left != right

        raise Exception(f"Operator {node.operator} tidak dikenali.")

    # ==========================
    # IF
    # ==========================

    def visit_If(self, node):

        condition = self.visit(node.condition)

        if condition:

            for stmt in node.then_branch:
                self.visit(stmt)

        else:

            for stmt in node.else_branch:
                self.visit(stmt)

    # ==========================
    # WHILE
    # ==========================

    def visit_While(self, node):

        while self.visit(node.condition):

            for stmt in node.body:
                self.visit(stmt)

    # ==========================
    # FUNCTION
    # ==========================

    def visit_Function(self, node):
        pass

    def visit_FunctionCall(self, node):
        pass

    def visit_Return(self, node):
        return self.visit(node.value)

    # ==========================
    # BUILTIN
    # ==========================

    def visit_Length(self, node):
        return len(self.visit(node.expression))

    def visit_ToInteger(self, node):
        return int(self.visit(node.expression))

    def visit_ToString(self, node):
        return str(self.visit(node.expression))
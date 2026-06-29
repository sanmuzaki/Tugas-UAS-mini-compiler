from ast_nodes import *

class Optimizer:

    def optimize(self, node):

        method = getattr(
            self,
            f"optimize_{type(node).__name__}",
            self.generic
        )

        return method(node)

    def generic(self, node):
        return node

    def optimize_Program(self, node):

        node.statements = [
            self.optimize(stmt)
            for stmt in node.statements
        ]

        return node

    def optimize_Assignment(self, node):

        node.value = self.optimize(node.value)

        return node

    def optimize_Print(self, node):

        node.expression = self.optimize(
            node.expression
        )

        return node

    def optimize_BinaryOperation(self, node):

        node.left = self.optimize(node.left)
        node.right = self.optimize(node.right)

        if (
            isinstance(node.left, Number)
            and
            isinstance(node.right, Number)
        ):

            left = node.left.value
            right = node.right.value

            if node.operator == "+":
                return Number(str(left + right))
            elif node.operator == "-":
                return Number(str(left - right))
            elif node.operator == "*":
                return Number(str(left * right))
            elif node.operator == "/":
                return Number(str(left // right))
        return node
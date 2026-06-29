from ast_nodes import *

class ParseTreePrinter:

    def __init__(self):
        self.lines = []

    def print_tree(self, node, level=0):

        indent = "│   " * level

        if node is None:
            return

        name = type(node).__name__

        if isinstance(node, Number):
            name += f" ({node.value})"

        elif isinstance(node, String):
            name += f' ("{node.value}")'

        elif isinstance(node, Identifier):
            name += f" ({node.name})"

        elif isinstance(node, BinaryOperation):
            name += f" [{node.operator}]"

        elif isinstance(node, Assignment):
            if hasattr(node.identifier, "name"):
               name += f" ({node.identifier.name})"

        self.lines.append(indent + "├── " + name)

        for value in vars(node).values():

            if isinstance(value, ASTNode):
                self.print_tree(value, level + 1)

            elif isinstance(value, list):

                for item in value:

                    if isinstance(item, ASTNode):

                        self.print_tree(item, level + 1)

    def get_tree(self, node):

        self.lines.clear()

        self.print_tree(node)

        return "\n".join(self.lines)
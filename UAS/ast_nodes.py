from dataclasses import dataclass, field
from typing import List, Optional, Any


# ==========================
# BASE AST NODE
# ==========================

class ASTNode:
    pass


# ==========================
# PROGRAM
# ==========================

@dataclass
class Program(ASTNode):
    statements: List[ASTNode]


# ==========================
# LITERAL
# ==========================

@dataclass
class Number(ASTNode):
    value: int


@dataclass
class String(ASTNode):
    value: str


@dataclass
class Boolean(ASTNode):
    value: bool


# ==========================
# VARIABLE
# ==========================

@dataclass
class Identifier(ASTNode):
    name: str


@dataclass
class Assignment(ASTNode):
    identifier: Identifier
    value: ASTNode


# ==========================
# OPERATOR
# ==========================

@dataclass
class BinaryOperation(ASTNode):
    left: ASTNode
    operator: str
    right: ASTNode


@dataclass
class UnaryOperation(ASTNode):
    operator: str
    operand: ASTNode


# ==========================
# PRINT
# ==========================

@dataclass
class Print(ASTNode):
    expression: ASTNode


# ==========================
# IF ELSE
# ==========================

@dataclass
class If(ASTNode):

    condition: ASTNode

    then_branch: List[ASTNode]

    else_branch: Optional[List[ASTNode]] = field(default_factory=list)


# ==========================
# WHILE
# ==========================

@dataclass
class While(ASTNode):

    condition: ASTNode

    body: List[ASTNode]


# ==========================
# FOR
# ==========================

@dataclass
class For(ASTNode):

    variable: Identifier

    start: ASTNode

    end: ASTNode

    body: List[ASTNode]


# ==========================
# FUNCTION
# ==========================

@dataclass
class Function(ASTNode):

    name: str

    parameters: List[str]

    body: List[ASTNode]


# ==========================
# RETURN
# ==========================

@dataclass
class Return(ASTNode):

    value: ASTNode


# ==========================
# FUNCTION CALL
# ==========================

@dataclass
class FunctionCall(ASTNode):

    name: str

    arguments: List[ASTNode]


# ==========================
# BUILTIN
# ==========================

@dataclass
class Length(ASTNode):

    expression: ASTNode


@dataclass
class ToInteger(ASTNode):

    expression: ASTNode


@dataclass
class ToString(ASTNode):

    expression: ASTNode


# ==========================
# EMPTY
# ==========================

@dataclass
class Empty(ASTNode):
    pass


# ==========================
# AST PRINTER
# ==========================

class ASTPrinter:

    def print(self, node, indent=0):

        space = "    " * indent

        if node is None:
            return

        print(f"{space}{type(node).__name__}")

        for value in vars(node).values():

            if isinstance(value, ASTNode):

                self.print(value, indent + 1)

            elif isinstance(value, list):

                for item in value:

                    if isinstance(item, ASTNode):

                        self.print(item, indent + 1)

            else:

                print(f"{space}    {value}")
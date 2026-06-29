from lexer import Token
from ast_nodes import *

class Parser:

    def __init__(self, tokens):
        self.tokens = tokens
        self.position = 0

    def current_token(self):
        return self.tokens[self.position]

    def eat(self, token_type):

        token = self.current_token()

        if token.type == token_type:
            self.position += 1
            return token

        raise SyntaxError(
            f"Expected {token_type}, got {token.type}"
        )

    def parse(self):

        statements = []

        while self.current_token().type != "EOF":
            statements.append(
                self.statement()
            )

        return Program(statements)

    def statement(self):

        token = self.current_token()

        if token.type == "IDENTIFIER":
            return self.assignment()

        elif token.type == "PRINT":
            return self.print_stmt()

        elif token.type == "IF":
            return self.if_stmt()

        raise SyntaxError(
            f"Unexpected token {token.type}"
        )

    def assignment(self):

        name = self.eat("IDENTIFIER").value

        self.eat("ASSIGN")

        value = self.expression()

        return Assignment(
            Identifier(name),
            value
        )

    def print_stmt(self):

        self.eat("PRINT")

        self.eat("LPAREN")

        expr = self.expression()

        self.eat("RPAREN")

        return Print(expr)

    def if_stmt(self):

        self.eat("IF")

        self.eat("LPAREN")

        condition = self.condition()

        self.eat("RPAREN")

        self.eat("LBRACE")

        true_branch = []

        while self.current_token().type != "RBRACE":
            true_branch.append(
                self.statement()
            )

        self.eat("RBRACE")

        self.eat("ELSE")

        self.eat("LBRACE")

        false_branch = []

        while self.current_token().type != "RBRACE":
            false_branch.append(
                self.statement()
            )

        self.eat("RBRACE")

        return If(
            condition,
            true_branch,
            false_branch
        )

    def condition(self):

        left = self.expression()

        token = self.current_token()

        if token.type in ("LT", "GT"):

            op = token.value

            self.position += 1

            right = self.expression()

            return BinaryOperation(
                left,
                op,
                right
            )

        raise SyntaxError(
            "Condition operator expected"
        )

    def expression(self):

        node = self.term()

        while self.current_token().type in (
            "PLUS",
            "MINUS"
        ):

            op = self.current_token().value

            self.position += 1

            node = BinaryOperation(
                node,
                op,
                self.term()
            )

        return node

    def term(self):

        node = self.factor()

        while self.current_token().type in (
            "MULTIPLY",
            "DIVIDE"
        ):

            op = self.current_token().value

            self.position += 1

            node = BinaryOperation(
                node,
                op,
                self.factor()
            )

        return node

    def factor(self):

        token = self.current_token()

        if token.type == "NUMBER":

            self.position += 1

            return Number(int(token.value))

        elif token.type == "STRING":

            self.position += 1

            return String(token.value.strip('"'))

        elif token.type == "IDENTIFIER":

            self.position += 1

            return Identifier(token.value)

        elif token.type == "LPAREN":

            self.eat("LPAREN")

            node = self.expression()

            self.eat("RPAREN")

            return node

        raise SyntaxError(
            f"Unexpected token {token.type}"
        )
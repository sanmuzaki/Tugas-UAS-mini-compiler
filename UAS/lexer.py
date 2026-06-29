import re
from compiler_token import Token

class Lexer:

    KEYWORDS = {
        "lamun": "IF",
        "sanesna": "ELSE",
        "salami": "WHILE",
        "keur": "FOR",
        "fungsi": "FUNCTION",
        "balikkeun": "RETURN",
        "cetak": "PRINT",
        "panjang": "LEN",
        "angka": "INT",
        "tulisan": "STR",
        "leres": "TRUE",
        "lepat": "FALSE"
    }

    TOKEN_SPEC = [

        ("NUMBER", r"\d+"),

        ("STRING", r'"[^"]*"'),

        ("ID", r"[A-Za-z_][A-Za-z0-9_]*"),

        ("EQ", r"=="),
        ("NE", r"!="),
        ("LE", r"<="),
        ("GE", r">="),

        ("LT", r"<"),
        ("GT", r">"),

        ("PLUS", r"\+"),
        ("MINUS", r"-"),
        ("MULTIPLY", r"\*"),
        ("DIVIDE", r"/"),

        ("ASSIGN", r"="),

        ("LPAREN", r"\("),
        ("RPAREN", r"\)"),

        ("LBRACE", r"\{"),
        ("RBRACE", r"\}"),

        ("COMMA", r","),

        ("SEMICOLON", r";"),

        ("NEWLINE", r"\n"),

        ("SKIP", r"[ \t]+"),

        ("MISMATCH", r".")
    ]

    def __init__(self, text):

        self.text = text

        self.regex = "|".join(
            f"(?P<{name}>{regex})"
            for name, regex in self.TOKEN_SPEC
        )

    def tokenize(self):

        tokens = []

        line = 1

        column = 1

        for match in re.finditer(self.regex, self.text):

            kind = match.lastgroup

            value = match.group()

            if kind == "NEWLINE":

                line += 1

                column = 1

                continue

            if kind == "SKIP":

                column += len(value)

                continue

            if kind == "MISMATCH":

                raise SyntaxError(
                    f"Karakter '{value}' tidak dikenali di baris {line}"
                )

            if kind == "ID":

                kind = self.KEYWORDS.get(
                    value,
                    "IDENTIFIER"
                )

            token = Token(
                kind,
                value,
                line,
                column
            )

            tokens.append(token)

            column += len(value)

        tokens.append(
            Token(
                "EOF",
                None,
                line,
                column
            )
        )

        return tokens


if __name__ == "__main__":

    source = """

a = 10
b = 20

cetak(a+b)

lamun(a<b){

    cetak("Benar")

}

sanesna{

    cetak("Salah")

}

"""

    lexer = Lexer(source)

    hasil = lexer.tokenize()

    for token in hasil:

        print(token)
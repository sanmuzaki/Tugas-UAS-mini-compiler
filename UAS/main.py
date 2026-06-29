from lexer import Lexer
from parser import Parser
from semantic import SemanticAnalyzer
from optimizer import Optimizer
from codegen import CodeGenerator
from parse_tree import ParseTreePrinter

SOURCE_FILE = "source.sunda"

with open(
    SOURCE_FILE,
    "r",
    encoding="utf-8"
) as file:

    source = file.read()

print("=== LEXER ===")

tokens = Lexer(
    source
).tokenize()

for token in tokens:
    print(token)

print("\n=== PARSER ===")

ast = Parser(tokens).parse()

print("\n=== PARSE TREE ===")

printer = ParseTreePrinter()

print(printer.get_tree(ast))

print("\n=== SEMANTIC ===")

semantic = SemanticAnalyzer()

semantic.visit(ast)

print("Semantic Analysis OK")

print()

print(semantic.symbols)

print("\n=== OPTIMIZER ===")

ast = Optimizer().optimize(ast)

print("Optimization OK")

print("\n=== CODE GENERATION ===")

python_code = CodeGenerator().generate(ast)

with open(
    "output.py",
    "w",
    encoding="utf-8"
) as file:

    file.write(python_code)

print("output.py berhasil dibuat")
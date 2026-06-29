class SymbolTable:

    def __init__(self):
        self.table = {}

    def define(self, name, value):
        self.table[name] = value

    def exists(self, name):
        return name in self.table

    def get(self, name):
        return self.table.get(name)

    def items(self):
        return self.table.items()

    def __str__(self):

        text = []
        text.append("=" * 40)
        text.append("        SYMBOL TABLE")
        text.append("=" * 40)
        text.append(f"{'Nama':<15}{'Nilai'}")
        text.append("-" * 40)

        for k, v in self.table.items():
            text.append(f"{k:<15}{v}")

        return "\n".join(text)
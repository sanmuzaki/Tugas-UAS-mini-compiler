from dataclasses import dataclass

@dataclass
class Token:
    type: str
    value: any
    line: int
    column: int

    def __str__(self):
        return f"{self.type:<15} {self.value}"

    def __repr__(self):
        return self.__str__()
from dataclasses import dataclass

@dataclass
class Livro:
    id: int
    titulo: str
    ano: int
    status: bool

    def emprestar(self):
        pass

    def devolver(self):
        pass

    def mostrarInformacoes(self):
        pass

    
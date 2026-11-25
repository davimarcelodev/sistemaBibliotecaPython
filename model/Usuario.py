from dataclasses import dataclass

@dataclass
class Usuario:
    nome: str
    login: str
    senha: str
    livroEmpretado: bool = False

    
    assert
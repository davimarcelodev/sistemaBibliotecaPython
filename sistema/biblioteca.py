from dataclasses import asdict
import json
from model.Usuario import Usuario

class Biblioteca:

    def __init__(self):
        self.usuarios = []
        self.livros = []
        self.usuario_logado = None

        try:
            with open("usuarios.json", "r", encoding="utf-8") as arquivo:
               self.usuarios = json.load(arquivo)
        except (FileNotFoundError, json.JSONDecodeError):
            self.usuarios = []

    def mostraMenu(self):
        menuInicial = """
    ==================================
            BIBLIOTECA DIGITAL  
    ==================================
    
    1 - Login
    2 - Cadastrar Usuário
    3 - Consultar Livros
    0 - Sair
    """
        print(menuInicial)
        print()
        opcao = int(input("Digite a opcao desejada: "))

        match opcao:
            case 1: 
                self.login()
            case 2:
                self.cadastrarUsuario()
            case 3:
                self.consultarLivro()
            case 0: 
                self.sair()
            case _:
                print("Opção inválida!")

    def menuUsuario(self):
        menuUsuario = """
            ==================================
                    BIBLIOTECA DIGITAL  
            ==================================
            
            1 - Consultar Livros
            2 - Meus empréstimos
            3 - Devolver livro
            0 - Sair da conta
            """
        print(menuUsuario)
    
    def login(self):
        usuario_login = False
        login = input("Digite seu login: ")
        senha = input("Digite sua senha: ")

        for cadastro in self.usuarios:

            if login == cadastro["login"] and senha == cadastro["senha"]:
                usuario_login =  True
                break

        if usuario_login:
            print("login realizado com sucesso")
            self.usuario_logado = cadastro
            self.menuUsuario()
        else:                 
            print ("login ou senha incorreto")
            


    def cadastrarUsuario(self):
        nome = input("Digite, o nome do Usuario? ")
        login = input("Digite, o login do usuario? ")
    
        login_existente = False

        for cadastro in self.usuarios:
            
            if cadastro["login"] == login:
                login_existente = True  
                break 
        
                
        if  login_existente:
           print ("O login informado ja existi!")
        else:
            senha = input("Digite a senha desejada!")

            novo_usuario = Usuario(nome, login, senha)
            usuario_dict = asdict(novo_usuario)
            self.usuarios.append(usuario_dict)
            with open("usuarios.json", "w", encoding="utf-8") as arquivo:
                json.dump(self.usuarios, arquivo, indent=4, ensure_ascii=False)

            print("Usuário cadastrado com sucesso")  
            self.mostraMenu()


           
    def cadastrarLivro(self):
        pass

    def consultarLivro(self):
        pass

    def emprestarLivro(self):
        nome = input("nome do ")

    def devolverLivro(self):
        pass

    def meusEmprestimos(self):
        pass

    def sair(self):
        print("Obrigado por usar a Biblioteca Digital!")


if __name__ == "__main__":
    app = Biblioteca()
    app.mostraMenu()


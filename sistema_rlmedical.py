usuario_cadastro = []
senha_cadastro = []
USUARIO_ADMIN = "admin"
SENHA_ADMIN = "senha1234"
print("======== R L MEDICAL ========")
print()
cadastro = input("Deseja se cadastrar? ")
print()
print("=============================")
print()
if cadastro == "s":
    print("============== CADASTRO ==============")
    print()
    usuario_cadastro = input("Crie o nome do usuario: ")
    senha_cadastro = input("Crie uma senha: ")
    print("Cadastro efetuado!")
    print()
    print("======================================")
    print("Redirecionando para a tela de login.")
    print("============== LOGIN =================")
    usuario = input("Usuario: ")
    senha = input("Senha: ")
    if usuario == usuario_cadastro and senha == senha_cadastro:
        print("Login efetuado.")

elif cadastro == "n":
    resposta = input("Você ja possui login? ")
    if resposta == "s":
        print("Redirecionando para tela de login. . .")
        print()
        print("============== LOGIN =================")
        usuario = input("Usuario: ")
        senha = input("Senha: ")
        if usuario == USUARIO_ADMIN and senha == SENHA_ADMIN:    
            print("Login admin efetuado..")

    elif resposta == "n":
        print("Obrigado por utilizar o nosso sistema!")
    else:
        print("Resposta invalida.")
else:
    print("Resposta invalida.")
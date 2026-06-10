opcao_menu_principal = -1
usuario_cadastro = []
senha_cadastro = []
USUARIO_ADMIN = "admin"
SENHA_ADMIN = "senha1234"
while opcao_menu_principal != 0:
    print("============== R L MEDICAL ==============")
    print()
    print(" [1]- Login")
    print(" [2]- Cadastro")
    print(" [0]- Sair")

    opcao_menu_principal = int(input("Selecione a opção desejada: "))
    print()
    print("==========================================")
    print()
    if opcao_menu_principal == 1:

        print("============== LOGIN =================")
        usuario = input("Usuario: ")
        senha = input("Senha: ")
        if usuario == USUARIO_ADMIN and senha == SENHA_ADMIN:
            print("Login admin efetuado com sucesso")
        elif usuario == usuario_cadastro and senha == senha_cadastro:
            print("Login efetuado com sucesso.")
        else:
            print("Informações incorretas.")
    elif opcao_menu_principal == 2:
    
        print("============== CADASTRO =================")
        usuario_cadastro = input("Crie um nome de usuario: ")
        senha_cadastro = input("Crie uma senha: ")
        print("Usuario cadastro!")

    elif opcao_menu_principal == 0:
        print("Obrigado por utilizar o nosso sistema!")
    else:
        print("Opção invalida.")
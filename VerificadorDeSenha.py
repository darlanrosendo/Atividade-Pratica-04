'''3 - Criar um código que serve para verificar se uma senha digitada pelo usuário atende a critérios básicos de segurança.
a - deve ter pelo menos 8 caracteres.
b - deve conter pelo menos um número.'''

def verificar_senha():
    senha = input("Digite sua senha: ")


    tamanho_ok = len(senha) >= 8

    
    contem_numero = any(char.isdigit() for char in senha)

    
    if tamanho_ok and contem_numero:
        print("Senha válida! Atende aos requisitos de segurança.")
    else:
        print("Senha inválida! Motivos:")
        if not tamanho_ok:
            print("- Deve ter pelo menos 8 caracteres.")
        if not contem_numero:
            print("- Deve conter pelo menos um número.")


verificar_senha()

# Import
import time

# Modelo Python para Sprint 1

# Lista
contatos = []

# Menu
print("""\nBem-vindo a Turma do Bem!
Estamos aqui para de auxiliar sempre!
Segue abaixo nosso menu de opções:""")
time.sleep(2)

while True:
    print("\n--- Menu Principal ---")
    print("1. Cadastrar novo contato")
    print("2. Listar todos os contatos")
    print("3. Atualizar status de contato")
    print("4. Visualizar detalhes de um contato")
    print("5. Sair")
    print("----------------------")

    escolha = input("Escolha uma opção: ")
    time.sleep(1.5)

    # Opção 1:
    if escolha == '1':
        print("\nQual tipo de contato você deseja cadastrar?")
        time.sleep(1.5)
        print("1. Dentista")
        time.sleep(1.5)
        print("2. Pessoa que solicita ajuda")
        time.sleep(1.5)
        tipo_contato_escolha = input("Escolha uma opção: ")

        nome = input("Digite o nome completo: ")
        descricao = input("Digite uma breve descrição do motivo do contato: ")
        status = "Aberto"

        if tipo_contato_escolha == '1':
            tipo_contato = "Dentista"
            matricula = input("Digite o número de matrícula: ")
            especialidade = input("Digite a especialidade: ")
            regiao_atuacao = input("Digite a região de atuação: ")
            cep = input("Digite o CEP da região de atuação: ")

            novo_contato = {
                'nome': nome,
                'tipo': tipo_contato,
                'descricao': descricao,
                'status': status,
                'matricula': matricula,
                'especialidade': especialidade,
                'regiao_atuacao': regiao_atuacao,
                'cep': cep
            }

        elif tipo_contato_escolha == '2':
            tipo_contato = "Pessoa que solicita ajuda"
            idade = input("Digite a idade: ")
            time.sleep(1)
            genero = input("Digite o gênero (M/F): ")

            caso_agressao = "Não se aplica"
            if genero.upper() == 'F':
                verificar = input("Houve caso de agressão? (sim/não): ")
                if verificar.lower() == 'sim':
                    caso_agressao = "Sim"

            endereco = input("Digite o endereço: ")
            cep = input("Digite seu CEP:")
            renda_familiar = input("Digite a renda familiar: R$ ")
            documento = input("Digite seu CPF:")

            novo_contato = {
                'nome': nome,
                'tipo': tipo_contato,
                'descricao': descricao,
                'status': status,
                'idade': idade,
                'genero': genero,
                'caso_agressao': caso_agressao,
                'endereco': endereco,
                'renda_familiar': renda_familiar,
                'documento': documento,
                'cep': cep
            }
        else:
            print("Opção de tipo de contato inválida. Retornando ao menu principal.")
            time.sleep(2)
            continue

        if 'novo_contato' in locals():
            contatos.append(novo_contato)
            print("----------------------")
            print(f"Contato de {nome} ({tipo_contato}) cadastrado com sucesso!")
            print("----------------------")
            time.sleep(2)

    # Opção 2:
    elif escolha == '2':
        if not contatos:
            print("Nenhum contato cadastrado ainda.")
            time.sleep(2)
        else:
            print("\n--- Lista de Contatos ---")
            for indice, contato in enumerate(contatos):
                print(f"{indice + 1}. Nome: {contato['nome']} | Tipo: {contato['tipo']} | Status: {contato['status']}")
            print("--------------------------")
            time.sleep(2)

    # Opção 3:
    elif escolha == '3':
        if not contatos:
            print("Nenhum contato cadastrado para atualizar.")
            time.sleep(2)
        else:
            nome_busca = input("Digite o nome do contato que você quer atualizar: ")
            encontrado = False

            for contato in contatos:
                if contato['nome'].lower() == nome_busca.lower():
                    print(f"Contato de '{contato['nome']}' encontrado. Status atual: {contato['status']}")

                    status_validos = ['Aberto', 'Em Andamento', 'Finalizado']

                    while True:
                        novo_status = input(f"Digite o novo status {status_validos}: ")
                        novo_status_capitalizado = novo_status.capitalize()

                        if novo_status_capitalizado in status_validos:
                            contato['status'] = novo_status_capitalizado
                            print(f"Status atualizado para '{novo_status_capitalizado}' com sucesso!")
                            time.sleep(2)
                            break
                        else:
                            print(f"Status inválido. Por favor, digite um dos status válidos: {status_validos}")
                            time.sleep(1.5)

                    encontrado = True
                    break

            if not encontrado:
                print("Contato não encontrado.")
                time.sleep(2)

    # Opção 4:
    elif escolha == '4':
        if not contatos:
            print("Nenhum contato cadastrado para visualizar.")
            time.sleep(2)
        else:
            nome_busca = input("Digite o nome do contato que você quer ver os detalhes: ")
            encontrado = False

            for contato in contatos:
                if contato['nome'].lower() == nome_busca.lower():
                    print("\n--- DETALHES DO CONTATO ---")
                    for chave, valor in contato.items():
                        print(f"{chave.capitalize()}: {valor}")
                    print("--------------------------")
                    encontrado = True
                    time.sleep(3)
                    break

            if not encontrado:
                print("Contato não encontrado.")
                time.sleep(2)

    # Opção 5:
    elif escolha == '5':
        print("""Saindo do programa... 
              \nAté logo!""")
        break

    else:
        print("Opção inválida. Por favor, escolha uma das opções do menu.")
        time.sleep(2)
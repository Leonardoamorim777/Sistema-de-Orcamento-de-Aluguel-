import csv # importa uma biblioteca do Python que serve para trabalhar com arquivos csv

# def é usado para a criação de funções no código
# CÁLCULO DO ALUGUEL
def calcular_apartamento():  
    aluguel = 700
    while True: # repete até o usuário informar um número válido de quartos (1 ou 2)
        try: # tenta converter a entrada do usuário para número inteiro
            quartos = int(input("Quantos quartos? "))
            if quartos in [1,2]:
                break # encerra o loop quando o valor informado é válido
            else:
                print('Digite apenas 1 ou 2')
        except ValueError:
            print('Digite apenas números')
    # adiciona R$200 ao aluguel caso o apartamento tenha 2 quartos
    if quartos == 2:
        aluguel += 200
    
    tem_crianca = ''
    while tem_crianca != 's' and tem_crianca != 'n':
        tem_crianca = input("Possui crianças? (s/n): ").lower()
        # atribui 5% de desconto caso não aja criança
        if tem_crianca == "n":
            aluguel *= 0.95
                
    garagem = ''
    while garagem != 's' and garagem != 'n':
        garagem = input("Deseja vaga de garagem? (s/n): ").lower()
        # adciona R$300 ao aluguel caso use garagem
        if garagem == "s":
            aluguel += 300
                
    return aluguel


# CÁLCULO DA CASA
def calcular_casa():
    aluguel = 900
    while True:
        try:
            quartos = int(input("Quantos quartos? (1 ou 2): "))
            if quartos in [1,2]:
                break
            else:
                print('Digite apenas 1 ou 2')
        except ValueError:
            print('Digite apenas números')
    if quartos == 2:
        aluguel += 250

    
    garagem = ''
    while garagem != 's' and garagem != 'n':
        garagem = input("Deseja vaga de garagem? (s/n): ").lower()
        if garagem == "s":
            aluguel += 300

    return aluguel


# CÁLCULO DE ESTÚDIO
def calcular_estudio():
    aluguel = 1200
    while True:
        try:
            vagas = int(input("Quantas vagas? (mínimo 2): "))
            if vagas >= 2:
                break
            else:
                print('mínimo é 2 vagas')
        except ValueError:
            print('Digite apenas números')        
            
    aluguel += 250
    if vagas > 2:
        aluguel += (vagas - 2) * 60 # adciona mais R$60 casa escolha mais de 2 vagas
    return aluguel
        
    
# CÁLCULO DE CONTRATO
def calcular_contrato(): # função para calculo de contrato
    valor_contrato = 2000

    while True:
        try: 
            parcelas = int(input('Parcelar contrato (até 5x): '))
            if 1 <= parcelas <= 5:
                break 
            else:
                print('Valor inválido! Digite entre 1 e 5.')
        except ValueError:
            print('Digite apenas números')
    valor_parcela = valor_contrato / parcelas

    return valor_contrato, parcelas, valor_parcela # retorna para os valores do contrato e suas parcelas


# GERAÇÃO DE ARQUIVO CSV
def gerar_csv(aluguel): # abre ou cria um arquivo CSV chamado "orcamento.csv" no modo escrita
    with open("orcamento.csv", "w", newline="") as file:
        writer = csv.writer(file) # cria um objeto writer para escrever dados no arquivo CSV
        writer.writerow(["Mês", "Aluguel Mensal"]) # escreve o cabeçalho do arquivo (nomes das colunas)
        
        for mes in range(1, 13): # percorre os 12 meses do ano
            writer.writerow([mes, f"{aluguel:.2f}"]) # escreve em cada linha o mês e o valor do aluguel formatado

    print("Arquivo CSV gerado com sucesso!")


# CADASTRO DE CLIENTE
def cadastrar_cliente(): # função responsável por cadastrar os dados do cliente
    # coleta os dados do cliente informados pelo usuário
    nome = input("Nome do cliente: ")
    telefone = input("Telefone: ")
    email = input("Email: ")
    # criação de dicionário para armazenamento de dados do cliente
    cliente = {  
        "nome": nome,
        "telefone": telefone,
        "email": email
    }

    print("Cliente cadastrado com sucesso!")
    return cliente


# AGENDAMENTO DE VISITA
def agendar_visita(cliente): # função responsável por agendamento de visitas
    data = input("Data da visita: ")
    horario = input("Horário: ")
    # criação de dicionário para armazenamento de dados do cliente para visita
    visita = {
        "cliente": cliente["nome"],
        "data": data,
        "horario": horario
    }

    print("Visita agendada com sucesso!")
    return visita


# GERAÇÃO DE CONTRATO
def gerar_contrato(cliente, aluguel, parcelas): # função responsável pela geração de contrato
    # criação de dicionário para armazenamento de dados do contrato
    contrato = {
        "cliente": cliente["nome"],
        "valor_aluguel": aluguel,
        "parcelas": parcelas
    }

    print("Contrato gerado com sucesso!")
    return contrato


# MENU PRINCIPAL
def main(): # função principal que controla o fluxo do sistema
    tipo = ''
     
    print("=== SISTEMA DE ORÇAMENTO IMOBILIÁRIO ===")

    cliente = cadastrar_cliente() # aqui está solicitando a função "cadastrar_cliente"

    while tipo != 'apartamento' and tipo != 'casa' and tipo != 'estudio':
        tipo = input("Tipo de imóvel (apartamento/casa/estudio): ").lower()

        if tipo == "apartamento":
            aluguel = calcular_apartamento() # chama a função e armazena o valor do aluguel do partamento
        elif tipo == "casa":
            aluguel = calcular_casa() # chama a função e armazena o valor do aluguel da casa
        elif tipo == "estudio":
            aluguel = calcular_estudio() # chama a função e armazena o valor do aluguel do estúdio
        else:
            print('\n******************************************')
            print('Tipo inválido! digite novamente')
            print('******************************************\n')   

    valor_contrato, parcelas, valor_parcela = calcular_contrato()
    contrato = gerar_contrato(cliente, aluguel, parcelas)

    agendar = ''
    while agendar != 's' and agendar != 'n':
        agendar = input("Deseja agendar uma visita? (s/n): ").lower()
        if agendar == "s":
            visita = agendar_visita(cliente)
            print(f"Visita agendada para {visita['data']} às {visita['horario']}")
    
    print("\n=== RESULTADO FINAL ===")
    print(f"Cliente: {cliente['nome']}")
    print(f'Telefone: {cliente['telefone']}')
    print(f'Email: {cliente['email']}')
    print(f"Aluguel: R$ {aluguel:.2f}")
    print(f"Contrato: R$ {valor_contrato:.2f}")
    print(f"Parcelas do contrato: {parcelas}x de R$ {valor_parcela:.2f}")
    

    gerar = ''
    while gerar != 's' and gerar != 'n':
        gerar = input("Deseja gerar CSV? (s/n): ").lower()
        if gerar == "s":
            gerar_csv(aluguel)

main()
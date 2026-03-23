# Escreva um programa que leia o nome e o sexo de uma pessoa, e mostre o nome precedido da mensagem “Ilmo Sr.”, caso seja informado o sexo masculino, ou “Ilma Sra.” se for informado o sexo feminino. Use o número inteiro 1 para identificar masculino e 2 para identificar feminino.

# Entrada de dados
def entrada_dados():
    # Solicitar o nome e o sexo da pessoa
    nome = input("Digite o nome da pessoa: ")
    sexo = int(input("Digite o sexo da pessoa (1 para masculino, 2 para feminino): "))
    return nome, sexo

# Processamento dos dados
# condicional para verificar o sexo e retornar a mensagem apropriada
def processar_dados(nome, sexo):
    if sexo == 1:
        return f"Ilmo Sr. {nome}"
    elif sexo == 2:
        return f"Ilma Sra. {nome}"
    
# Saída de dados
# funcao para imprimir a mensagem final
def saida_dados(mensagem):
    print(mensagem)

# Função principal
def main():
    # Chamar as funções para realizar as operações
    nome, sexo = entrada_dados()
    mensagem = processar_dados(nome, sexo)
    saida_dados(mensagem)

if __name__ == "__main__":
    main()
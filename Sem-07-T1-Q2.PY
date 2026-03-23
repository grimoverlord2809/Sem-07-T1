# Escreva um programa que leia um número e mostra o valor booleano True (verdadeiro) se o número for ímpar ou o valor booleano False (falso) caso contrário.
# se usuario digitar letra ou simbolo, o programa deve gerar um erro, 
# o codigo de erro deve conter a mensagem "Entrada inválida. Por favor, insira um número inteiro." e o programa deve ser encerrado.

# Essa funcao solicita ao usuario que insira um numero inteiro e retorna esse numero para ser processado posteriormente
def entrada_dados():
    try:
        numero = int(input("Digite um número inteiro: "))
        return numero
    except ValueError:
        print("Entrada inválida. Por favor, insira um número inteiro.")
        exit()

# Processamento dos dados
# Essa funcao recebe o numero digitado pelo usuario e verifica se ele e impar ou par
def processar_dados(numero):
    if numero % 2 != 0:
        return True
    else:
        return False
    
# Saída de dados
# Essa funcao recebe o valor booleano resultante da verificacao e imprime o resultado para
# o usuario
def saida_dados(resultado):
    print(f"Este número é ímpar? {resultado}")
# Função principal
def main():
    numero = entrada_dados()
    resultado = processar_dados(numero)
    saida_dados(resultado)

if __name__ == "__main__":
    main()
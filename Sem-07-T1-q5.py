# Escreva um programa que leia três números inteiros correspondentes a três notas de um aluno. Apresente a média das três notas, mas, se a terceira nota for superior a 8, o aluno deve ganhar mais um ponto na média. Além disso, se a média final, em função do ponto extra, ficar acima de 10 ela deve ser ajustada para 10.

# Entrada de dados
def entrada_dados():
    nota1 = float(input("Digite a primeira nota: "))
    nota2 = float(input("Digite a segunda nota: "))
    nota3 = float(input("Digite a terceira nota: "))
    return nota1, nota2, nota3
    
# Processamento dos dados
# funcao para calcular a média das três notas, adicionar um ponto extra se a terceira nota for superior a 8, e ajustar a média para 10 se ela ficar acima de 10 após o ajuste do ponto extra
def processar_dados(nota1, nota2, nota3):
    media = (nota1 + nota2 + nota3) / 3

    if nota3 > 8:
        media += 1
        
# Verificar se a média final é superior a 10 e ajustá-la para 10, se necessário
    if media > 10:
        media = 10
    return media

# Saída de dados
# função para imprimir a média final, formatada para mostrar apenas duas casas decimais se for um número decimal, ou como um inteiro se for um número inteiro
def saida_dados(media):
    print(f"A média final é: {media:.2f}" if media != int(media) else f"A média final é: {int(media)}")

# Função principal

def main():
    nota1, nota2, nota3 = entrada_dados()
    media = processar_dados(nota1, nota2, nota3)
    saida_dados(media)

# Chamando a função principal para executar o programa
if __name__ == "__main__":
    main()
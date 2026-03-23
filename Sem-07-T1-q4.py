# Escreva um programa que leia um caractere e mostra uma das mensagens: “vogal”, “consoante”, “número” ou “símbolo”. Observação: O cedilha “ç”, caracteres acentuados, espaço em branco e outros como “símbolo”.
# Observação: O cedilha “ç”, caracteres acentuados, espaço em branco e outros como “símbolo”.

def entrada_dados():
    caractere = input("Digite um caractere: ")
    return caractere
# Processamento dos dados
def processar_dados(caractere):
    # Verificar se o caractere é uma letra, número ou símbolo
    # nesse if verificamos se o caractere é uma letra, e se for, verificamos se é vogal ou consoante
    if caractere in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ":
        # verificar se o caractere é uma vogal ou consoante, usando o método lower() para garantir que a comparação seja feita de forma case-insensitive
        if caractere.lower() in "aeiouAEIOU":
            return "vogal"
        else:
            # se o caractere for uma letra mas não for vogal, então é consoante
            return "consoante"
        # se o caractere não for uma letra, verificamos se é um número usando o método isdigit()
    elif caractere.isdigit():
        return "número"
    else:
        # se o caractere não for uma letra nem um número, então é um símbolo
        return "símbolo"
    # a função processar_dados retorna a mensagem apropriada com base no tipo do caractere
def saida_dados(mensagem):
    print(f"{mensagem}")
def main():
    caractere = entrada_dados()
    mensagem = processar_dados(caractere)
    saida_dados(mensagem)
if __name__ == "__main__":    main()
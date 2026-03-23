# Escreva um programa que leia a cor de um sinal de trânsito (“V” é verde; “A” é amarelo; “E” é vermelho) e retorne a respectiva mensagem “Siga”, “Atenção”, ou “Pare”. Assuma entradas válidas.

def entrada_dados():
    cor = input("Digite a cor do sinal de trânsito (V para verde, A para amarelo, E para vermelho): ").upper()
    return cor

def processar_dados(cor):
    if cor == "V":
        return "Siga"
    elif cor == "A":
        return "Atenção"
    elif cor == "E":
        return "Pare"

def saida_dados(mensagem):
    print(f"{mensagem}")

def main():
    cor = entrada_dados()
    mensagem = processar_dados(cor)
    saida_dados(mensagem)

if __name__ == "__main__":
    main()

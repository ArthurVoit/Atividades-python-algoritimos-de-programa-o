def calcular_media(notas):
    if not notas:
        raise ValueError("Informe pelo menos uma nota.")
    return sum(notas) / len(notas)


def ler_nota(numero):
    while True:
        try:
            nota = float(input(f"Digite o valor da {numero}ª nota: "))
            if 0 <= nota <= 10:
                return nota
            print("A nota deve estar entre 0 e 10.")
        except ValueError:
            print("Digite um número válido.")


if __name__ == "__main__":
    notas = [ler_nota(1), ler_nota(2)]
    media = calcular_media(notas)
    print(f"Média: {media:.2f}")
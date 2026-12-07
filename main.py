def calcular_media(notas):
    """Calcula e retorna a média de uma lista de notas."""
    return sum(notas) / len(notas)


def main():
    print("======================================")
    print("       SISTEMA DE GESTAO DE NOTAS")
    print("======================================\n")

    notas = []

    while True:
        entrada = input("Digite uma nota de 0 a 10 (ou -1 para encerrar): ")

        try:
            nota = float(entrada)
        except ValueError:
            print("Entrada invalida! Digite um numero.\n")
            continue

        if nota == -1:
            break
        elif nota < 0 or nota > 10:
            print("Nota invalida! Digite uma nota entre 0 e 10.\n")
        else:
            notas.append(nota)
            print("Nota registrada com sucesso!\n")

    print("\n--- RELATORIO FINAL ---")

    if len(notas) == 0:
        print("Nenhuma nota foi informada.")
        print("Nao foi possivel calcular a media.")
        return

    media = calcular_media(notas)

    if media >= 7:
        situacao = "Aprovado"
    else:
        situacao = "Reprovado"

    print(f"Notas inseridas: {notas}")
    print(f"Media final: {media:.1f}")
    print(f"Situacao: {situacao}")


if __name__ == "__main__":
    main()

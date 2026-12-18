# Controle de qualidade de amostras
# Projeto de estudo em Python — Patrícia Raquel da Silva
#
# O programa cadastra amostras, confere se o pH está dentro da faixa
# aceitável (6,5 a 7,5) e mostra um resumo no final.

PH_MINIMO = 6.5
PH_MAXIMO = 7.5


def verificar_amostra(nome, ph):
    """Retorna 'aprovada' se o pH estiver na faixa, senão 'reprovada'."""
    if PH_MINIMO <= ph <= PH_MAXIMO:
        return "aprovada"
    return "reprovada"


def main():
    amostras = []

    print("=== Controle de qualidade de amostras ===")
    print("Digite 'fim' no nome da amostra para encerrar.\n")

    while True:
        nome = input("Nome da amostra: ").strip()
        if nome.lower() == "fim":
            break

        texto_ph = input("pH da amostra (ex.: 7.0): ").strip().replace(",", ".")
        try:
            ph = float(texto_ph)
        except ValueError:
            print("pH inválido, tente de novo.\n")
            continue

        resultado = verificar_amostra(nome, ph)
        amostras.append((nome, ph, resultado))
        print(f"-> {nome}: pH {ph:.1f} — {resultado}\n")

    if not amostras:
        print("Nenhuma amostra cadastrada.")
        return

    aprovadas = [a for a in amostras if a[2] == "aprovada"]
    reprovadas = [a for a in amostras if a[2] == "reprovada"]
    media_ph = sum(a[1] for a in amostras) / len(amostras)

    print("\n=== Resumo ===")
    print(f"Total de amostras: {len(amostras)}")
    print(f"Aprovadas: {len(aprovadas)}")
    print(f"Reprovadas: {len(reprovadas)}")
    print(f"pH médio: {media_ph:.2f}")

    if reprovadas:
        print("\nAmostras reprovadas (revisar):")
        for nome, ph, _ in reprovadas:
            print(f"- {nome}: pH {ph:.1f}")


if __name__ == "__main__":
    main()

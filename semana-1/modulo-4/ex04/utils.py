def format_cents(valor: int) -> str:
    """ """
    # Determina o símbolo com base no sinal do valor
    simbolo = "[+]" if valor >= 0 else "[-]"

    # Usa o valor absoluto para evitar sinal duplo na formatação
    valor_em_reais = abs(valor) / 100

    # Formata com separador de milhar e vírgula decimal (padrão brasileiro)
    valor_formatado = (
        f"{valor_em_reais:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    )

    # Retorna a string final com símbolo e valor formatado
    return f"{simbolo} R$ {valor_formatado}"


def valorInteiro(valor: str) -> bool:
    """
    verifica se o conteudo enviado é um texto
    """
    return isinstance(valor, int)

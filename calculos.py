def soma(a, b):
    return a + b


def media(valores):
    if not valores:
        raise ValueError("lista vazia")
    return sum(valores) / len(valores)

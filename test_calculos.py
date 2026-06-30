from calculos import media, soma


def test_soma_dois_mais_tres():
    assert soma(2, 3) == 5


def test_soma_negativos():
    assert soma(-1, -1) == -2


def test_media_simples():
    assert media([10, 20, 30]) == 20

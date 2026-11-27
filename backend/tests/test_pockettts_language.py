import pytest

from engines.pockettts import main as pocket


@pytest.mark.parametrize(
    "text, expected",
    [
        ("Quanto vai custar o GTA seis? A Rockstar ainda não confirmou o preço, mas os sinais apontam para cima.", "portuguese"),
        ("How much will GTA six cost? Rockstar has not confirmed the price yet, but the signs point up.", "english"),
        ("¿Cuánto va a costar GTA seis? Rockstar todavía no ha confirmado el precio, pero las señales son claras.", "spanish"),
        ("Wie viel wird GTA sechs kosten? Rockstar hat den Preis noch nicht bestätigt, aber alles deutet darauf hin.", "german"),
        ("Combien va coûter GTA six ? Rockstar n'a pas encore confirmé le prix, mais les signes sont là.", "french"),
        ("Quanto costerà GTA sei? Rockstar non ha ancora confermato il prezzo, ma i segnali sono chiari.", "italian"),
    ],
)
def test_language_is_guessed_from_the_text(text, expected):
    assert pocket.guess_language(text) == expected
    assert pocket._pocket_language(None, text) == expected
    assert pocket._pocket_language("auto", text) == expected


def test_unclear_text_falls_back_to_english():
    assert pocket.guess_language("GTA 6") is None
    assert pocket._pocket_language(None, "GTA 6") == "english"
    assert pocket._pocket_language("", None) == "english"


def test_an_explicit_language_always_wins():
    assert pocket._pocket_language("en", "Quanto vai custar o jogo? Não sabemos ainda.") == "english"
    assert pocket._pocket_language("pt-BR", "Hello there, how are you?") == "portuguese"
    with pytest.raises(ValueError):
        pocket._pocket_language("ja", "anything")

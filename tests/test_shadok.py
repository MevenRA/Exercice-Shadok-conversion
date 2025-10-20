SHADOK_CONVERSION = {"GA": 0, "BU": 1, "ZO": 2, "MEU": 3}
HUMAN_CONVERSION = {v: k for k, v in SHADOK_CONVERSION.items()}

def translate_shadok_number_to_human_number(message: str) -> int:
    # Sépare les mots (ex: "BU MEU ZO" → ["BU", "MEU", "ZO"])
    mots = message.split()
    # Convertit chaque mot shadok en chiffre base 4
    chiffres = [SHADOK_CONVERSION[mot] for mot in mots]
    # Convertit le tout en base 10
    valeur = 0
    for chiffre in chiffres:
        valeur = valeur * 4 + chiffre
    return valeur


def translate_human_number_to_shadok_number(value: int) -> str:
    if value == 0:
        return "GA"
    mots = []
    while value > 0:
        reste = value % 4
        mots.append(HUMAN_CONVERSION[reste])
        value //= 4
    # On inverse car on a calculé du dernier chiffre au premier
    mots.reverse()
    return " ".join(mots)


def test_conv_shadok_human():
    # M. Shadok, quelle est la date de diffusion du premier épisode de cette série culte?
    assert translate_shadok_number_to_human_number("BU MEU ZO MEU GA GA") == 1968

    # Combien d'épisodes par saison ?
    assert translate_shadok_number_to_human_number("MEU BU GA") == 52


def test_conv_human_shadok():
    # Combien y'as-t-il eu d'épisodes
    assert translate_human_number_to_shadok_number(208).strip() == "MEU BU GA GA"

    # La réponse est
    assert translate_human_number_to_shadok_number(42).strip() == "ZO ZO ZO"




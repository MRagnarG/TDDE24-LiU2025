def sums(seq: list[int]) -> list[int]:
    """Funktionen som tar en lista med tal (int) och returnerar en
    ny lista där alla tal är summa av föregående tal + sig själv
    om den tal inte är den första i den givna lista.

    Args:
        seq (list[int]): Listan som ska användas fär att summera sina
        tal, där listan element endast är int tal.

    Returns:
        list[int]: Nya lista med summerade tal.
    """
    # Om givna lista är tom
    if not seq:
        return seq

    nya_listan = []
    for num in seq:  # Itererar efter varje siffra i listan
        # Om första element, lägga sig själv i nya listan
        if num == seq[0]:
            nya_listan.append(num)

        # Lägga till tal frå orig lista summerat med nya
        # listan sista tal, alltså, summan av föregående tal.
        else:
            nya_listan.append(num + nya_listan[-1])

    return nya_listan





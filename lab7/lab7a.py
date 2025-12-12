
def match(seq:list, pattern:list)-> bool:
    """Returns whether given sequence matches the given pattern."""

    # --- Basfall ---
    if not pattern:
        # Tomt mönster bara matchar om seq också är tom
        return not seq

    if not seq:
        # Mönster kvar
        # (inklusive ev. '--'), så tom seq kan inte matcha.
        return False

    # Hantera specialfallet '--' (antingen som str eller som ['--'])
    if pattern == '--' or (
        isinstance(pattern, list)
        and len(pattern) == 1
        and pattern[0] == '--'
    ):
        return True

    # --- Hantera ev. nästlade listor ---
    if isinstance(seq[0], list) and isinstance(pattern[0], list):
        return match(seq[0], pattern[0])

    first = pattern[0]

    # --- '&' ---
    if first == '&':
        # Enstaka '&' mot ett ord -> matchar alltid
        if len(pattern) == 1 and len(seq) == 1:
            return True

        # Mönster som bara består av '&' (t.ex. ['&', '&'])
        # då antal ord måste stämma
        if all(p == '&' for p in pattern):
            return len(seq) == len(pattern)

        # '&' följt av något konkret (t.ex. ['&', 'zelle'])
        #  -> hoppa ett ord fram i båda
        return match(seq[1:], pattern[1:])

    # --- Match på första elementet ---
    if seq[0] == first:
        return match(seq[1:], pattern[1:])

    # --- '--' ---
    if first == '--':
        # '--' kan stå för godtycklig (ev. tom) delsekvens i början,
        # så vi testar att kolla om resten av mönster stämmer med seq.
        return match(seq, pattern[1:])

    # --- Första elementet matchar inte ---
    if first != seq[0]:
        # Om mönstret bara har ett element kvar -> ingen träff
        if len(pattern) == 1:
            return False
        # Annars försöker vi matcha mönstret lite längre fram i seq
        return match(seq[1:], pattern)
    

def search(mönster:list , database:list)-> list:
    """Function that given a database and a search parameter, finds
    the items in the database that matches the searched parameter.

    Args:
        mönster (list[str/list]): Searched parameter
        database (list[list[str]]): Database with different items.

    Returns:
        list: Matched items
    """
    
    # Base case 
    if not mönster:
        return database
    
    if not database:
        return False
    
    parametrar = {}
    
    # Lägger till alla möjliga parameter i parametrar dictionary
    for i in range(len(mönster)):
        parametrar[f"p{i}"] = mönster[i]

    res = [] 
    for item in database:
        alla_matchar = True  # anta att alla matchar tills motsatsen bevisas

        for param, kategori in zip(parametrar.values(), item):
            if not match(kategori, param):
                alla_matchar = False
                break   # sluta kolla denna item
        
        if alla_matchar:
            res.append(item)

    return res
    


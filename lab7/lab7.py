from books import db


# ------------------ EXEMPEL PÅ PATTERN --------------------------------
[['författare', ['&', 'zelle']], ['titel', ['--', 'python', '--']], ['år', '&']]
# lista[ p1[p1.1, list[p1.2]], p2[p2.1, [p.2]], p3[] ]
# vars huvudparameter (pn): [huvudnyckel, parameter]
# vars parameter i pn: [&, arg]; [---, arg, ---], [parameter , &]

['--', ['år', 2042], '--']
['--', ['titel', ['&', '&']], '--']
# lista[---, arg, ---]
# huvudparameter: [---, p1, ---]
# parameter: [&, &]

# --------------------SAMMANFATTNING--------------------------------
# 1sta lager: lista[-- , [arg], --] eller 
#             lista[ [p1], [p2], [p3] ]

# 2nda lager: [huvudnyckel, [parameter], [--, [parameter], --];

#3de lager: [&, arg]; [--, arg, --], [parameter , &], [&, &]

"""
SLUTSATS:
varje mönster, har följande struktur:

1sta lager : [författare, titel, år]
    där: det finns 3 olika parameter (författare, titel, år)
    som kan i sin tur vara: riktiga nästlastade listor, eller --

2nda lager (om inte --) : parameter , sökt_info / &

3:e lager (om inte &): &, sökt_info ; --, sökt_info, -- ; sökt_info, & ;
                       &, & .
"""
def match(seq, pattern):
    """
    Returns whether given sequence matches the given pattern
    """

    if not pattern:
        return not seq
    
    elif not seq:
        return False
    
    elif pattern == '--' or (pattern[0] == '--' and len(pattern) == 1):
        return True
    
    if isinstance(seq[0], list) and isinstance(pattern[0], list):
        return match(seq[0][0:], pattern[0][0:])
    
    if pattern[0] == '&':
        if len(pattern) == 1 and len(seq) == 1:
            return True
        
        elif pattern[1] == '&' and all(x == '&' for x in pattern):
            if len(seq) == len(pattern):
                return True
            else:
                return match(seq[2:], pattern[2:])
        
        else:
            return match(seq[1:], pattern[1:])
    
    elif seq[0] == pattern[0]:
        return match(seq[1:], pattern[1:])
    
    elif pattern[0] == '--':
        return match(seq, pattern[1:])
    
    elif pattern[0] != seq[0]:
        if len(pattern) == 1:
            return False
        else:
            return match(seq[1:], pattern)
    
    elif isinstance(pattern[1], list):
        return match[seq[1], pattern[1]]
    
    else:
        return False

        

def search(mönster, database):

    if not mönster:
        return database
    
    if not database:
        return False
    
    parametrar = {}
    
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
    
print(search([['författare', ['&', 'zelle']], ['titel', ['--', 'python', '--']], ['år', '&']], db))
print("\n")
print(search(['--', ['titel', ['&', '&']], '--'], db))
print("\n")
print(search(['--', ['år', 2042], '--'], db))

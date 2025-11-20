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
# 1sta lager: lista[---, [arg], ---] eller 
#             lista[ [p1], [p2], [p3] ]

# 2nda lager: [huvudnyckel, [parameter], [---, [parameter], ---];

#3de lager: [&, arg]; [---, arg, ---], [parameter , &], [&, &]

"""

"""
# -----------------------------------------------------------------
def match(seq, pattern):
    """
    Returns whether given sequence matches the given pattern
    """
    if not pattern:
        return not seq
    elif not seq:
        return False
    elif pattern[0] == '--':
        if match(seq, pattern[1:]):
            return True
        else:
            return match(seq[1:], pattern)
    elif pattern[0] == '&':
        return match(seq[1:], pattern[1:])
    elif seq[0] == pattern[0]:
        return match(seq[1:], pattern[1:])
    else:
        return False

def search(mönster, database):

    if not mönster:
        return database
    
    if not database:
        return False
    
    författare, titel, år = mönster

    parameter1 = []
    parameter2 = []
    parameter3 = []
    for item in database:
        if match(item[0], författare):
            parameter1.append(item)
        
        elif match(item[1], titel):
            parameter2.append(item)
        
        elif match(item[2], år):
            parameter3.append(item)
        
        else:
            pass

    if not (a and b and c):
        return []
    
    else:
        return new_function(a, b, c)
    

def new_function(a, b, c):
    return
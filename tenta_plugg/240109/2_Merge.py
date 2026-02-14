
def merge(s1: list, s2: list)-> list:
    """Function to merge two lists that contains either only numbers or
      only letters. Returns a final organized and sorted list.

    Args:
        s1 (list): List with elements (int/str)
        s2 (list): List with elements (int/str)

    Returns:
        list: Final organized and sorted list
    """

    # Base cases    
    if not s1:
            return s2
    
    if not s2:
        return s1
    
    org_list = []
    
    # Copies it's first elements, and the lists to recursive usage
    el1, el2 = s1[0], s2[0]
    l1, l2 = s1, s2

    if el1 <= el2:
        org_list.append(el1)
        l1.remove(el1)
    else:
        org_list.append(el2)
        l2.remove(el2)
    
    rest_list = merge(l1, l2)
    return org_list + rest_list

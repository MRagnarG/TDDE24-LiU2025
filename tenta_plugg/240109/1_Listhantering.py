
def sums(lista : list[int])-> list:
    """Function that given a list with integers, returns a new list
    which each new element is the sum of the element before it from
    the original list.
    Obs.: First element remains the same, though there is no element
    before it.

    Args:
        lista (list[int]): List with integers

    Returns:
        list: New list with summed elements.
    """
    # Ensures type
    assert isinstance(lista, list), f"Object {lista} is not a list."

    if not lista:
        return []

    sum_list = []
    first = lista[0]
    for element in lista:
        # Ensures type
        assert isinstance(element, int), f"Element {element} is not a integer."

        if element == first:
            sum_list.append(element)
        
        else:
            # Sums the element with already summed previous elements.
            sum_list.append(element + sum_list[-1])
    
    return sum_list


tests = {
    # Test name                  [input, expected output/Error ]
    "test_empty_list" :          [[], []],
    "test_one_element_list" :    [[99], [99]],
    "test_negative_element" :    [[1, 2, -4], [1, 3, -1]],
    "test_only_negative" :       [[-1 , -2, -3], [-1, -3, -6]],
    "test_tuple" :               [(), AssertionError],
    "test_letters" :             [["a", "b"], AssertionError],
    "test_correct" :             [[1,2,3,4,5], [1,3,6,10,15]]
}

def test_all():

    for name, (inp, expected) in tests.items():
        if expected is AssertionError:
            try:
                sums(inp) 
            except AssertionError:
                continue
            raise AssertionError(f"{name} failed: expected AssertionError, got success")
        else:
            result = sums(inp)
            assert result == expected, f"{name} failed: expected {expected}, got {result}"

    print("All tests passed.")

if __name__ == "__main__":
    test_all()
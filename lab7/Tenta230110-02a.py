def split_lists(seq: list, sizes: str)-> list:
    """Given a list with numbers and sizes with numbers, as long as : 
    - seq has at least one number
    - sizes only contains numbers 
    - the sum of the numbers in size correspond to the amount of 
    elements in seq

    Function will return a list with sublists equivalent of the 
    amount of numbers in sizes and wich takes the amount of numbers
    in seq corresponded to the number in sizes.

    Args:
        seq (list): Given list with numbers
        sizes (str): Sizes of each sub list

    Returns:
        list: Result with the sub-lists.
    """
    # Chcks size of seq
    assert len(seq) >= 1, "Sequence should have at least one element."

    # Check sizes only has numbers
    for char in sizes:
        assert char.isdigit(), (
            f"Sizes should only contain numbers. {char} is not allowed."
        )

    # Checks that the sum of numbers in sizes correspond to the
    # size of seq.
    sum_sizes = sum(int(n) for n in sizes)
    if not sum_sizes == len(seq):
        return [(None, None)]
    
    result_list = []
    count = 0
    for number in sizes:
        number = int(number)
        # Adds a emmpty list
        if number == 0:
            result_list.append([])
            continue
        
        # Choose right value and goes further.
        sub_list = []
        for _ in range(number):
            sub_list.append(seq[count])
            count += 1
        
        result_list.append(sub_list)
    
    # Returns result with sub-lists.
    return result_list
    

test1 = split_lists([1, 2, 0, 4, 7, 6], "132")
print(test1)

test2 = split_lists([1, 2, 3, "x"], "12")
print(test2)

test3 = split_lists([1, 2, 3], "102")
print(test3)

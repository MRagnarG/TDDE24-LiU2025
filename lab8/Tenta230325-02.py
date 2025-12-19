
def rle_i(seq):
    """
    Perform run-length encoding on a sequence.

    Returns a list of (count, value) tuples representing
    consecutive equal elements in seq.
    """

    if not seq:
        return []
    
    char_count = []
    char_count.append((1, seq[0]))

    for char in seq[1:]:
        last = char_count[-1]

        if char == last[1]:
            count, _ = last
            updated = count + 1, char
            char_count.remove(last)
            char_count.append(updated)
        else:
            char_count.append((1, char))

    return char_count

print(rle_i(["a","a","b","a","c","c"]))
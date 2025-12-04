# DEL 1
from typing import Callable


def traverse(
    tree: list,
    inner_node_fn: Callable,
    leaf_fn: Callable,
    empty_tree_fn: Callable,
) -> list:
    """Function that, given a tree (list) and 3 functions, can work with
    inner lists depending on it's structure and returns a new list with all
    elements in one single layer list.

    Args:
        tree (list): list with elements that can also be lists, empty or not.
        inner_node_fn (Callable): Given function to work with inner nodes from
        the main list (tree).
        leaf_fn (Callable): Given function that will be used to work with inner
        leaf (lists) on the main list, that contains a single element.
        empty_tree_fn (Callable): Givne fucntion that will be used to work with
        empty inner lists on the main list.

    Returns:
        list: New list with acceptable values from other three functions.
    """
    # Checks if the tree is empty
    if not tree:
        return empty_tree_fn()

    ny_träd = []

    for element in tree:
        # If it's a empty list
        if not element:
            element = empty_tree_fn()
        # If it's a inner list
        elif isinstance(element, list):
            element = inner_node_fn(element)
        # If it's a single value
        else:
            element = leaf_fn(element)

        ny_träd.append(element)

    # Returns a new list with acceptable elements.
    return ny_träd


# DEL 2


def contains_key(searched_key: int, searched_db: list) -> bool:
    """Function that  will return if a given key (value) exists
    on a given database. Uses the function traverse to work with
    inner lists.

    Args:
        searched_key (int): Searched key (value)
        searched_db (list): Database that we want to look through and
        search for desired key.

    Returns:
        bool: True/False dpeending on if the searched key exists on the given database.
    """

    def mty_tree():
        return False

    def leaf(element):
        return True if searched_key == element else False

    def inner_node(lista):
        # Checks for empty list
        if not lista:
            return False

        has_key = False
        for element in lista:
            # Checks for empty lists in list.
            if not element:
                continue
            # Works with inner lists
            if isinstance(element, list):
                has_key = inner_node(element)
            # Works with single values
            else:
                has_key = leaf(element)
            # If already found a key, stop searching.
            if has_key:
                break

        return has_key

    return (
        True
        if (
            True
            in traverse(
                searched_db,
                inner_node_fn=inner_node,
                leaf_fn=leaf,
                empty_tree_fn=mty_tree,
            )
        )
        else False
    )


# print(contains_key(2, [6, 7, [[2, 3, 4], 0, []]]))


# DEL 3


def tree_size(tree: list) -> int:
    """Function that  will return how many elements a given tree (list) has.
    Uses the function traverse to work with inner lists.

    Args:
        tree (list): List with possibly inner lists.

    Returns:
        int: Number of elements of the tree
    """

    def empty_tree():
        return 0

    def leaf(element):
        return 1

    def inner_node(lista):
        # Checks for empty list
        if not lista:
            return empty_tree()

        count = 0
        for element in lista:
            # Checks for empty lists in list.
            if not element:
                continue
            # Works with inner lists
            if isinstance(element, list):
                count += inner_node(element)
            # Works with single values
            else:
                count += leaf(element)

        return count

    # Returns the sums of all counting that was done.
    return sum(
        traverse(
            tree,
            inner_node_fn=inner_node,
            empty_tree_fn=empty_tree,
            leaf_fn=leaf,
        )
    )


# print(tree_size([[1, 2, []], 4, [[], 5, 6]]))

# DEL 4


def tree_depth(tree: list) -> int:
    """Function that given a tree (list) will return the depth of it,
    how many lists there are on the main list, including itself, that
    are not empty. Uses the function traverse to work with inner lists.

    Args:
        tree (list): List with possibly inner lists.

    Returns:
        int: Depth of the tree
    """

    def empty_tree():
        return 1

    def leaf(element):
        return 1

    def inner_node(lista):
        if not lista:
            return empty_tree()

        count = 0
        for element in lista:
            # Checks for empty lists in list.
            if not element:
                continue
            # Works with inner lists
            if isinstance(element, list):
                count += inner_node(element)
            # Works with single values
            else:
                count += leaf(element)

        return count

    antal_element = tree_size(tree)
    # Only one element, only one layer
    if antal_element == 1:
        return 1
    # More than one element, then canculates depth.
    else:
        return int((antal_element + 1) / 2)


print(tree_depth([1, 5, [10, 7, [5, 6, 7]]]))


# --------------------- TEST SEKTIONEN ----------------------
# Tree size tests:
def test_tree_size():

    tests = {
        # tree : size
        [1]: 1,
        [1, 5, 10]: 3,
        [1, 5, [10, 7, 5]]: 5,
        [1, 5, [10, 7, [5, 6, 7]]]: 7,
        [1, 5, [10, 7, [[], 6, 7]]] : 6
    }

    for test in tests:
        expected = test[tests]
        result = tree_depth[test]
        assert result == expected, (
            f"Expected: {expected} size for this tree: {test}, but got : {result} "
        )
        
# Tree depth tests:
def test_tree_depth():
    tests = {
        # tree : depth
        [1]: 1,
        [1, 5, 10]: 2,
        [1, 5, [10, 7, 5]]: 3,
        [1, 5, [10, 7, [5, 6, 7]]]: 4,
        [1, 5, [10, 7, [[], 6, 7]]] : 4
    }
    for test in tests:
        expected = test[tests]
        result = tree_depth[test]
        assert result == expected, (
            f"Expected: {expected} depth for this tree: {test}, but got : {result} "
        )


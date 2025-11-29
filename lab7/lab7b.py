# DEL 1
from typing import Callable


def traverse(
    tree: list,
    inner_node_fn: Callable,
    leaf_fn: Callable,
    empty_tree_fn: Callable,
    )-> list:
    if not tree:
        return empty_tree_fn()

    ny_träd = []

    for element in tree:
        if not element:
            element = empty_tree_fn()
        elif isinstance(element, list):
            element = inner_node_fn(element)
        else:
            element = leaf_fn(element)

        ny_träd.append(element)

    return ny_träd


# DEL 2


def contains_key(searched_key, searched_db):
    def mty_tree():
        return False

    def leaf(element):
        return True if searched_key == element else False

    def inner_node(lista):
        if not lista:
            return False

        has_key = False
        for element in lista:
            if not element:
                continue

            if isinstance(element, list):
                has_key = inner_node(element)
            else:
                has_key = leaf(element)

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

def tree_size(tree):
    def empty_tree():
        return 0
    
    def leaf(element):
        return 1
    
    def inner_node(lista):
        if not lista:
            return empty_tree()

        count = 0
        for element in lista:
            if not element:
                continue

            if isinstance(element, list):
                count += inner_node(element)
            else:
                count += leaf(element)

        return count

    return sum(traverse(tree, inner_node_fn=inner_node, empty_tree_fn=empty_tree, leaf_fn=leaf))

#print(tree_size([[1, 2, []], 4, [[], 5, 6]]))

# DEL 4

def tree_depth(tree):

    def empty_tree():
        return 1
    
    def leaf(element):
        return 1
    
    def inner_node(lista):

        if not lista:
            return empty_tree()
        
        count = 0
        for element in lista:
            if not element:
                continue

            if isinstance(element, list):
                count += inner_node(element)
            else:
                count += leaf(element)

        return count 
    
    antal_element = tree_size(tree)

    if antal_element == 1:
        return 1
    
    else:
        return int((antal_element + 1) / 2)

print(tree_depth([1, 5, [10, 7, [5, 6, 7]]]))

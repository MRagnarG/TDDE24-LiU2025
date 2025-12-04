#tester för lab7b
from lab7b import traverse, contains_key, tree_depth, tree_size

# TESTER FÖR TRAVERSE
def test_traverse_empty_tree():
    """
    Tomt träd ska använda empty_tree_fn.
    Förväntan: resultatet blir värdet från empty_tree_fn.
    """
    
    result = traverse(
        tree=[],
        inner_node_fn=lambda x: "inner",
        leaf_fn=lambda x: "leaf",
        empty_tree_fn=lambda: "empty",
    )

    assert result == "empty"


def test_traverse_leaves_only():
    result = traverse([1, 2, 3],
                      inner_node_fn=lambda x: "inner",
                      leaf_fn=lambda x: "leaf",
                      empty_tree_fn=lambda: "empty")
    assert result == ["leaf", "leaf", "leaf"]


def test_traverse_inner_node():
    result = traverse([[1]],  # en enda inner node som innehåller blad
                      inner_node_fn=lambda x: "inner",
                      leaf_fn=lambda x: "leaf",
                      empty_tree_fn=lambda: "empty")
    assert result == ["inner"]

# Contain_key tests:
def test_countain_key():

    tests = {
        # key, db : result
        [6, [6, 7, 8]] : True,
        [2, [6, 7, [[2, 3, 4], 0, []]]] : True,
        [2, [[], 1, 5]] : False,
        [0, []] : False,
        [1, [2, 3, 4]] : False,
        [1, [[], [], []]] : False
    }

    for test in tests:
        expected = test[tests]
        key = test[0]
        db = test[1]
        result = contains_key(key, db)
        assert result == expected, (
            f"Expected: {expected} for this key: {key} in {db} but got : {result} "
        )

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
        result = tree_size(test)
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
        result = tree_depth(test)
        assert result == expected, (
            f"Expected: {expected} depth for this tree: {test}, but got : {result} "
        )


def test_all():
    test_traverse_empty_tree()
    test_traverse_inner_node()
    test_traverse_leaves_only()
    test_countain_key()
    test_tree_depth()
    test_tree_size()
    print("All tests passed!")

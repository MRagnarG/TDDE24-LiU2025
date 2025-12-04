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



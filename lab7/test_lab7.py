# test_books.py
from lab7 import search, match
import pytest

# Samma databas som i uppgiften
db = [
    [['författare', ['john', 'zelle']],
     ['titel', ['python', 'programming', 'an', 'introduction', 'to', 'computer', 'science']],
     ['år', 2010]],

    [['författare', ['armen', 'asratian']],
     ['titel', ['diskret', 'matematik']],
     ['år', 2012]],

    [['författare', ['j', 'glenn', 'brookshear']],
     ['titel', ['computer', 'science', 'an', 'overview']],
     ['år', 2011]],

    [['författare', ['john', 'zelle']],
     ['titel', ['data', 'structures', 'and', 'algorithms', 'using', 'python', 'and', 'c++']],
     ['år', 2009]],
    
    [['författare', ['anders', 'haraldsson']],
     ['titel', ['programmering', 'i', 'lisp']],
     ['år', 1993]],
]

# ------------------ TESTER FÖR search ------------------ #

def test_search_zelle_python_any_year():
    """
    Mönster:
      - författare: & zelle  (valfritt förnamn, efternamn 'zelle')
      - titel: -- python --  (ordet 'python' någonstans i titeln)
      - år: &                (vilket år som helst)
    Förväntan: båda böckerna av John Zelle där 'python' finns i titeln (index 0 och 3).
    """
    pattern = [
        ['författare', ['&', 'zelle']],
        ['titel', ['--', 'python', '--']],
        ['år', '&']
    ]

    result = search(pattern, db)

    assert len(result) == 2
    assert result[0] == db[0]
    assert result[1] == db[3]


def test_search_any_author_two_word_title_any_year():
    """
    Mönster:
      - första fältet: --       (valfri författare-del)
      - titel: [&, &]           (två ord i titeln – två joker-tecken)
      - sista fältet: --        (valfritt år-fält)
    Förväntan: bara boken 'diskret matematik' (index 1).
    """
    pattern = [
        '--',
        ['titel', ['&', '&']],
        '--'
    ]

    result = search(pattern, db)

    assert len(result) == 1
    assert result[0] == db[1]


def test_search_year_2042_no_match():
    """
    Mönster:
      - författare: -- (ignoreras)
      - år: exakt 2042
      - sista fältet: -- (ignoreras)
    Förväntan: inga träffar.
    """
    pattern = [
        '--',
        ['år', 2042],
        '--'
    ]

    result = search(pattern, db)

    assert result == []


def test_search_empty_pattern_returns_whole_db():
    """
    Enligt din search-implementation:
      om mönsterlistan är tom -> returnera hela databasen.
    """
    pattern = []

    result = search(pattern, db)

    assert result == db


def test_search_empty_database_returns_false():
    """
    Enligt din search-implementation:
      om databasen är tom -> returnera False.
    """
    pattern = [
        ['författare', ['&', 'zelle']],
        ['titel', ['--', 'python', '--']],
        ['år', '&']
    ]

    result = search(pattern, [])

    assert result is False


# ------------------ TESTER FÖR match (enklare fall) ------------------ #

def test_match_exact_list():
    seq = ['python', 'programming']
    pattern = ['python', 'programming']
    assert match(seq, pattern) is True


def test_match_single_wildcard_any_word():
    seq = ['python']
    pattern = ['&']
    assert match(seq, pattern) is True


def test_match_wildcard_prefix():
    """
    & följt av ett ord: ska kunna matcha 'john zelle' mot '& zelle'
    """
    seq = ['john', 'zelle']
    pattern = ['&', 'zelle']
    assert match(seq, pattern) is True


def test_match_subsequence_with_double_dash():
    """
    '--' ska kunna hoppa över okända element:
    ['--', 'python', '--'] ska matcha en lista där 'python' finns någonstans i mitten.
    """
    seq = ['data', 'structures', 'using', 'python', 'and', 'c++']
    pattern = ['--', 'python', '--']
    assert match(seq, pattern) is True


def test_match_not_matching_returns_false():
    seq = ['data', 'structures']
    pattern = ['python']
    assert match(seq, pattern) is False

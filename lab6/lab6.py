from calc import *


def exec_program(p, var_tabel: dict = None):
    """
    Kör ett 'calc'-program.

    Args:
        p (list): Programlista som börjar med 'calc' följt av statements.
        var_tabel (dict) : Variabel tabel som är en valfri argument.

    Raises:
        AssertionError: Om p inte är ett giltigt program.

    Return:
        Nya tabelen som fick från interpretator. Om ingen tabellen fås,
        då returnerar den en tom tabel.
    """
    # Kollar om vi fick någon tabeln, annars använder vi en tom
    if var_tabel is None:
        var_tabel = {}

    # Kollar om det är ett program
    assert is_program(p), f"{p} is not a program."

    # Kollar om det vi har är statements
    if is_statements(program_statements(p)):
        ny_tabel = exec_statements(program_statements(p), var_tabel)

    return ny_tabel if ny_tabel is not None else var_tabel


def exec_statements(states, var_tabel: dict):
    """
    Exekverar statements från vänster till höger och skickar med uppdaterad
      variabeltabell.

    Args:
        states (list): En eller flera statements att exekvera.
        var_tabel (dict) : Variabel tabel som kan vara tom eller inte.

    Returns:
        Modifierat tabelen med nya värden och/eller nya variabler.
    """
    # Tar första element i statement och jobba med den
    ny_tabel = exec_statement(first_statement(states), var_tabel)

    # Om den har fler än ett element, jobbar med den separat.
    if not empty_statements(rest_statements(states)):
        return exec_statements(rest_statements(states), ny_tabel)

    return ny_tabel


def exec_statement(state, var_tabel: dict):
    """
    Kör ett enskilt statement.

    Args:
        state (list): Statement som t.ex. ['print', expr]
          eller ['if', cond, then, else?].
        var_tabel (list) : Variabel tabel som kan vara tom eller inte.

    Returns:
        Modifierat tabelen med nya värden och/eller nya variabler.
    """
    if is_selection(state):  # if
        ny_tabel = exec_selection(state, var_tabel)

    elif is_output(state):  # print
        ny_tabel = exec_output(state, var_tabel)

    elif is_repetition(state):  # while
        ny_tabel = exec_repetition(state, var_tabel)

    elif is_assignment(state):  # set
        ny_tabel = exec_assignment(state, var_tabel)

    elif is_input(state):  # read
        ny_tabel = exec_input(state, var_tabel)

    else:
        raise ValueError(f"Ogiltigt statement: {state}")

    return ny_tabel


def exec_repetition(rep, var_tabel: dict):  # while
    """
    Kör ett repetition(while)-statement tills villkoret blir falskt.
    Args:
        rep (list): ['while', CONDITION, STATEMENTS]
        var_tabel (dict): Variabel tabel som kan vara tom eller inte.

    Returns:
        Modifierat tabelen med nya värden och/eller nya variabler.
    """
    rep_con = repetition_condition(rep)
    rep_states = repetition_statements(rep)

    aktuell = var_tabel
    while eval_condition(rep_con, aktuell):
        aktuell = exec_statements(rep_states, aktuell)

    return aktuell


def exec_assignment(assign, var_tabel: dict):  # set
    """
    Kör ett assignment(set)-statement.

    Args:
        assign (list): ['set', VARIABLE, EXPRESSION]
        var_tabel (dict): Variabel tabel som kan vara tom eller inte.

    Returns:
        Modifierat tabelen med nya värden och/eller nya variabler.
    """

    ass_var = assignment_variable(assign)
    ass_exp = assignment_expression(assign)

    # Kopierar orig_tabelen för att modifiera den
    ny_tabel = var_tabel.copy()
    ny_tabel[ass_var] = eval_expression(ass_exp, var_tabel)

    return ny_tabel


def exec_input(inp, var_tabel: dict):  # read
    """
    Kör ett input(read)-statement.

    Args:
        inp (list): ['read', VARIABLE]
        var_tabel (dict): Variabel tabel som kan vara tom eller inte.

    Returns:
        Modifierat tabelen med nya värden och/eller nya variabler.
    """

    inp_var = input_variable(inp)
    var_val = int(input(f"Enter value for {inp_var}: ").strip())

    # Kopierar orig_tabelen för att modifiera den
    ny_tabel = var_tabel.copy()
    ny_tabel[inp_var] = var_val

    return ny_tabel


def exec_selection(selection, var_tabel: dict):  # if
    """
    Kör ett selection(if)-statement.

    Args:
        selection (list): ['if', cond, true_branch, false_branch?].

    Return:
        returnerar true- eller false-branch beroende på om cond utvärderas
          till True/False.
    """
    cond = selection_condition(selection)
    true_b = selection_true_branch(selection)
    false_b = (
        selection_false_branch(selection)
        if (selection_has_false_branch(selection))
        else None
    )

    """Evaluerar villkoret"""
    if eval_condition(cond, var_tabel):
        return exec_statement(true_b, var_tabel)
    elif false_b is not None:
        return exec_statement(false_b, var_tabel)
    else:
        return var_tabel


def eval_expression(op, var_tabel: dict):
    """Utvärderar expression om det är ett uttryck, elles variabeln,
    annars returneras värdet direkt."""
    if is_binaryexpr(op):
        return eval_binaryexpr(op, var_tabel)
    elif is_constant(op):
        return int(op)
    elif is_variable(op) and op in var_tabel:
        return var_tabel[op]


def eval_condition(cond, var_tabel: dict):
    """
    Utvärdera ett logiskt villkor.

    Args:
        cond (list): [vänster, operator, höger]. Sidor kan vara värden eller
          nästlade uttryck.
                     Operator är en jämförelse (t.ex. '<', '>', '=')
                      enligt calc.py.

    Returns:
        bool: True om villkoret håller, annars False.
    """

    v = condition_left(cond)
    o = condition_operator(cond)
    h = condition_right(cond)

    v = eval_expression(v, var_tabel)
    h = eval_expression(h, var_tabel)

    if o == ">":
        return v > h
    elif o == "<":
        return v < h
    elif o == "=":
        return v == h


def eval_binaryexpr(bin_exp, var_tabel: dict):
    """
    Utvärdera ett binärt aritmetiskt uttryck.

    Args:
        expr (list): [vänster, operator, höger]. Vänster/höger kan vara tal
          eller nästlade uttryck.
                     Tillåtna operatorer: (t.ex. '+', '-', '*', '/')

    Returns:
        int | float: Resultatet av beräkningen.
    """
    v = binaryexpr_left(bin_exp)
    o = binaryexpr_operator(bin_exp)
    h = binaryexpr_right(bin_exp)

    v = eval_expression(v, var_tabel)
    h = eval_expression(h, var_tabel)

    if o == "+":
        return v + h
    elif o == "-":
        return v - h
    elif o == "*":
        return v * h
    elif o == "/":
        return v / h


def exec_output(outp, var_tabel: dict):  # print
    """
    Kör ett output(print)-statement.

    Args:
        outp (list): ['print', EXPRESSION]
        var_tabel (dict): Variabel tabel som kan vara tom eller inte.

    Returns:
        Modifierat tabelen med nya värden och/eller nya variabler.
    """
    out_exp = output_expression(outp)
    val = eval_expression(out_exp, var_tabel)

    if is_variable(out_exp):
        print(f"{out_exp} = {val}")
    else:
        print(val)

    return var_tabel


if __name__ == "__main__":
    # ---------------- UTAN VARIABELN TABELEN ------------
    print("=== Test 1: Flera print-satser ===")
    p1 = ["calc", ["print", 2], ["print", 4]]
    exec_program(p1)
    # Förväntat: 2 4

    print("\n=== Test 2: Enkla uttryck ===")
    p2 = ["calc", ["print", [3, "+", 5]], ["print", [10, "/", 2]]]
    exec_program(p2)
    # Förväntat: 8 5.0

    print("\n=== Test 3: Nästlade uttryck ===")
    p3 = ["calc", ["print", [[3, "+", 2], "*", 4]]]
    exec_program(p3)
    # Förväntat: 20

    print("\n=== Test 4: If med sant villkor ===")
    p4 = ["calc", ["if", [3, ">", 1], ["print", 9], ["print", 0]]]
    exec_program(p4)
    # Förväntat: 9

    print("\n=== Test 5: If med falskt villkor ===")
    p5 = ["calc", ["if", [2, "=", 3], ["print", 111], ["print", 222]]]
    exec_program(p5)
    # Förväntat: 222

    print("\n=== Test 6: If utan else ===")
    p6 = ["calc", ["if", [5, "<", 10], ["print", 77]]]
    exec_program(p6)
    # Förväntat: 77

    print("\n=== Test 7: Felaktig operator (ska ge Exception) ===")
    try:
        p7 = ["calc", ["print", [5, "%", 2]]]
        exec_program(p7)
    except Exception as e:
        print("Fel fångat som väntat:", e)

    # --------------------- MED VARIABEL TABELEN -----------------
    print("=== Test 8: set-satsen ===")
    p8 = ["calc", ["set", "a", 10]]
    new_table = exec_program(p8)
    print(new_table)
    # Förväntat: {'a': 10}

    print("=== Test 9: set-satsen med print-satsen ===")
    p9 = ["calc", ["set", "a", 0], ["print", "a"]]
    exec_program(p9)
    # Förväntat: a = 0

    print("=== Test 10: Fakultet räkning ===")
    p10 = [
        "calc",
        ["read", "n"],
        ["set", "res", 1],
        [
            "while",
            ["n", ">", 1],
            ["set", "res", ["res", "*", "n"]],
            ["set", "n", ["n", "-", 1]],
        ],
        ["print", "res"],
    ]
    exec_program(p10)
    # Förväntat: res = 24

    print("=== Test 11: Fibonnaci ===")
    p11 = [
        "calc",
        ["read", "n"],
        ["set", "a", 0],
        ["set", "b", 1],
        ["set", "t", "n"],
        [
            "while",
            ["t", ">", 0],
            ["set", "temp", "b"],
            ["set", "b", ["a", "+", "b"]],
            ["set", "a", "temp"],
            ["set", "t", ["t", "-", 1]],
        ],
        ["print", "a"],
    ]
    exec_program(p11)
    # Förväntat: res = 21

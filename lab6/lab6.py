from calc import *


def exec_program(p):
    """
    Kör ett 'calc'-program.

    Args:
        p (list): Programlista som börjar med 'calc' följt av statements.

    Raises:
        AssertionError: Om p inte är ett giltigt program.
    """
    # Kollar om det är ett program
    assert is_program(p), f"{p} is not a program."

    # Kollar om det vi har är statements
    if is_statements(program_statements(p)):
        exec_statements(program_statements(p))


def exec_statements(states):
    """
    Kör en sekvens av statements i ordning.

    Args:
        states (list): En eller flera statements att exekvera.
    """
    # Tar första element i statement och jobba med den
    exec_statement(first_statement(states))

    # Om den har fler än ett element, jobbar med den separat.
    if not empty_statements(rest_statements(states)):
        exec_statements(rest_statements(states))


def exec_statement(state):
    """
    Kör ett enskilt statement.

    Args:
        state (list): Statement som t.ex. ['print', expr]
          eller ['if', cond, then, else?].
    """
    if is_selection(state):  # if
        exec_selection(state)

    elif is_output(state):  # print
        exec_output(state)


def exec_selection(selection):  # if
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
    if eval_condition(cond):
        exec_statement(true_b)
    elif false_b is not None:
        exec_statement(false_b)


def eval_operand(op):
    """Utvärderar operand om det är ett uttryck, annars returneras
    värdet direkt."""
    return eval_binaryexpr(op) if isinstance(op, list) else op


def eval_condition(cond):
    """
    Utvärdera ett logiskt villkor.

    Args:
        cond (list): [vänster, operator, höger]. Sidor kan vara värden eller
          nästlade uttryck.
                     Operator är en jämförelse (t.ex. '<', '>', '=')
                      enligt calc.py.

    Returns:
        bool: True om villkoret håller, annars False.

    Raises:
        Exception: Om operatorn är ogiltig för villkor.
    """
    v, o, h = cond

    if is_constant(v) and is_condoper(o) and is_constant(h):
        return evaluate(v, o, h)

    v = eval_operand(v)
    h = eval_operand(h)

    return evaluate(v, o, h)


def eval_binaryexpr(bin_exp):
    """
    Utvärdera ett binärt aritmetiskt uttryck.

    Args:
        expr (list): [vänster, operator, höger]. Vänster/höger kan vara tal
          eller nästlade uttryck.
                     Tillåtna operatorer: (t.ex. '+', '-', '*', '/')

    Returns:
        int | float: Resultatet av beräkningen.
    """
    v, o, h = bin_exp

    if is_constant(v) and is_binaryoper(o) and is_constant(h):
        return evaluate(v, o, h)

    v = eval_operand(v)
    h = eval_operand(h)

    return evaluate(v, o, h)


def evaluate(vänster, op, höger):
    """
    Utför en jämförelse eller aritmetisk operation mellan två värden.

    Args:
        vänster (int | float): Vänstra operandens värde.
        op (str): Operatorn som anger vilken operation som ska utföras.
                  Stöd: '>', '<', '=', '+', '-', '*', '/'.
        höger (int | float): Högra operandens värde.

    Returns:
        int | float | bool: Resultatet av operationen.
    """
    if op == ">":
        return vänster > höger
    if op == "<":
        return vänster < höger
    if op == "=":
        return vänster == höger
    if op == "+":
        return vänster + höger
    if op == "-":
        return vänster - höger
    if op == "*":
        return vänster * höger
    if op == "/":
        return vänster / höger

    else:
        raise Exception(f"Ogiltig operator: {op}")


def eval_expression(expr):
    """Bestämmer vilken typ av uttryck det är och beräknar det."""
    if is_constant(expr):
        return expr
    elif is_binaryexpr(expr):
        return eval_binaryexpr(expr)
    else:
        raise Exception(f"Fel uttryck: {expr}")


def exec_output(outp):
    """
    Kör ett output(print)-statement.

    Args:
        outp (list): ['print', expr] där expr är ett värde eller uttryck.
    """
    out_exp = output_expression(outp)
    val = eval_expression(out_exp)
    print(val)


if __name__ == "__main__":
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

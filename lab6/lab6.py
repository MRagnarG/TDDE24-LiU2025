from calc import *

def exec_program(p):
    # Kolla om det är ett program
    assert is_program(p), f"{p} is not a program."

    #  Kollar om det vi har är statements
    if is_statements(program_statements(p)):
        exec_statements(program_statements(p))


def exec_statements(states):
    # Tar första element i statement och jobba med den
    exec_statement(first_statement(states))

    # Om den har fler än ett element, jobbar med den separat.
    if not empty_statements(rest_statements(states)):
        exec_statements(rest_statements(states))


def exec_statement(state):
    # I den fall har vi en selection 'if', så vi kollar det bara.
    if is_selection(state):
        exec_selection(state)

    elif is_output(state):
        exec_output(state)

# ---------------------------------

def exec_selection(selection):

    cond = selection_condition(selection)
    true_b = selection_true_branch(selection)
    false_b = selection_false_branch(selection) if (
    selection_has_false_branch(selection)
    ) else None

    if is_condition(cond):
        if eval_condition(cond):
            exec_statement(true_b)
        else:
            exec_statement(false_b)

    elif is_binaryexpr(cond):
        if eval_binaryexpr(cond):
            exec_statement(true_b)
        else:
            exec_statement(false_b)

def eval_condition(cond):
    v, o, h = cond
    
    if is_constant(v) and is_condoper(o) and is_constant(h):
        return evaluate(v, o ,h)
    
    if isinstance(v, list):
        v = eval_binaryexpr([v[0], v[1], v[2]])

    if isinstance(h, list):
        h = eval_binaryexpr([h[0], h[1], h[2]])
    
    return evaluate(v, o , h)
    

def eval_binaryexpr(bin_exp):
    v, o, h = bin_exp
    
    if is_constant(v) and is_binaryoper(o) and is_constant(h):
        return evaluate(v, o ,h)
    
    if isinstance(v, list):
        v = eval_binaryexpr([v[0], v[1], v[2]])

    if isinstance(h, list):
        h = eval_binaryexpr([h[0], h[1], h[2]])
    
    return evaluate(v, o , h)

def evaluate(vänster, op, höger):

    if op == '>' : return vänster > höger
    if op == '<' : return vänster < höger
    if op == '=' : return vänster == höger
    if op == '+' : return vänster + höger
    if op == '-' : return vänster - höger
    if op == '*' : return vänster * höger
    if op == '/' : return vänster / höger

    else:
        raise Exception(f"Ogiltig operator: {op}")


# --------------------------------------

def exec_output(outp):
    out_exp = output_expression(outp)
    print(out_exp)

if __name__ == "__main__":
    p1 = ["calc", ["print", 2], ["print", 4]]
    exec_program(p1)

    p2 = ["calc", ["if", [[[3, "-", 1], "+", 5], ">", 5], ["print", 2], ["print", 4]]]
    exec_program(p2)


# %%
## TEST SEKTIONEN --------------------



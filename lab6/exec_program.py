from calc import (
    binaryexpr_left,
    binaryexpr_operator,
    binaryexpr_right,
    condition_left,
    condition_operator,
    condition_right,
    first_statement,
    is_binaryexpr,
    is_condition,
    is_output,
    is_program,
    is_selection,
    is_statements,
    output_expression,
    program_statements,
    rest_statements,
    selection_condition,
    selection_false_branch,
    selection_has_false_branch,
    selection_true_branch,
)


def exec_program(p):
    # Kolla om det är ett program
    if not is_program(p):
        assert True, f"{p} is not a program."

    # Ta bort "calc" och sparar resten i en variabeln
    states = program_statements(p)

    #  Kollar om det vi har är statements
    if is_statements(states):
        exec_statements(states)


def exec_statements(states):
    # Tar första element i statement och jobba med den
    f_statement = first_statement(states)

    exec_statement(f_statement)

    if len(states) > 1:
        r_statement = rest_statements(states)
        exec_statements(r_statement)


def exec_statement(state):
    # I den fall har vi en selection 'if', så vi kollar det bara.
    if is_selection(state):
        #  Dividerar rest i olika variab. för att jobba separat med dem
        cond = selection_condition(state)
        true_b = selection_true_branch(state)
        if selection_has_false_branch(state):
            false_b = selection_false_branch(state)

        if is_condition(cond):
            op = condition_operator(cond)
            c_l = condition_left(cond)
            c_r = condition_right(cond)

            # Checks condition
            if eval(f"{c_l} {op} {c_r}"):
                exec_statement(true_b)

            else:
                exec_statement(false_b)

        elif is_binaryexpr(cond):
            op = binaryexpr_operator(cond)
            b_l = binaryexpr_left(cond)
            b_r = binaryexpr_right(cond)

            if not eval(f"{b_l} {op} {b_r}"):
                exec_statement(false_b)
            else:
                exec_statement(true_b)

    elif is_output(state):
        out_exp = output_expression(state)
        print(out_exp)


if __name__ == "__main__":
    p1 = ["calc", ["print", 2], ["print", 4]]
    exec_program(p1)

    p2 = ["calc", ["if", [3, ">", 5], ["print", 2], ["print", 4]]]
    exec_program(p2)


# %%
## TEST SEKTIONEN --------------------



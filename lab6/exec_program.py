from calc import *


def jobba_med_statement(st):

    if is_output(st):
        print(output_expression(st))
        pass
    
    elif is_selection(st):
        

    

def vet_ej(p):

    assert is_program(p) == 1, (f"{p} is not a program, please, insert a" +   
                                "program")

    state = program_statements(p)

    if not is_statements(state):
        assert True, "Must be statement"

    

















# %%

from calc import *

p = ['calc', ['print', 2], ['print', 4]]


state = program_statements(p) 

if not is_statements(state):
    assert True, "Must be statement"







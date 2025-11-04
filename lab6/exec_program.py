from calc import *

def vet_ej(p):

    assert is_program(p) == 1, (f"{p} is not a program, please, insert a" +   
                                "program")

    state = program_statements(p) if is_statements(state) else 0

# %%
p = ['calc', ['print', 2], ['print', 4]]

is_program(p)

state = program_statements(p) 
state

is_statements(p)





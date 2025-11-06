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
## TEST SEKTIONEN --------------------

from calc import *

p = ['calc', ['if', [3, '>', 5], ['print', 2], ['print', 4]]]


#Kolla om det är ett program
if not is_program(p):
    assert True, f"{p} is not a program."

## Här känner jag att vi egnetligen behöver kolla längden på resten
## av den vi har, innan vi använder program_statements. Men, för detta
## Måste vi också kolla vad vi har in i statements, om det är en enkel
## statement tex. ['print' , 2]. Men vi kör än så länge som det är:    

# Ta bort "calc" och sparar resten i en variabeln
state = program_statements(p)


#  Kollar om det vi har är statements
if is_statements(state):

    #Tar första element i statement och jobba med den
    rest = first_statement(state)
    print(rest)

    #I den fall har vi en selection 'if', så vi kollar det bara.
    if is_selection(rest):
        
        #  Dividerar rest i olika variab. för att jobba separat med dem
        cond = selection_condition(rest) # [3, '>', 5]
        true_b = selection_true_branch(rest) # ['print', 2]
        if selection_has_false_branch(rest):
            false_b = selection_false_branch(rest) # ['print', 4]
        
        if is_condition(cond):
            
            op = condition_operator(cond)
            c_l = condition_left(cond)
            c_r = condition_right(cond)

            # Code-block nedan är inte rätt till vår uppgift, då vi ska inte
            # printa själva, utan göra extra grejer så att datorn gör det.
            # Men skrev så bara för att kolla om koden fungerar som det ska.
            
            #Checks condition
            if eval(f"{c_l} {op} {c_r}"): # if 3 > 5 (False)
                print(true_b)# Return true branch
            
            else:
                print(false_b)# Return false branch




# Huvud funktionen

def exec_program(p):
    """ska tolka helt connstcalc program"""
    if not is_program(p):
        raise Exception("Ej korrekt program")
    statements = program_statements(p)
    exec_statements(statements)


def exec_statements(s):
    """kör en eller flera satser"""
    if is_statements(s):
        exec_statement(first_statement(s))
        exec_statements(rest_statements(s))
    else:
        exec_statement(s)

def exes_statement(s):
    if is_output(s):
        

def exec_output(o):



def exec_selection(sel):


# för B- delen 

def eval_expression(e):



      







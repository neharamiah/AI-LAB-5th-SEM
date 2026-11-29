
from sympy import symbols, Not, And, Or, Implies
from sympy.logic.boolalg import to_cnf

P, Q, R = symbols('P Q R')

expression = Implies(P, Q)

print("Original Expression:")
print(expression)

step1 = expression.replace(
    lambda x: isinstance(x, Implies),
    lambda x: Or(Not(x.args[0]), x.args[1])
)

print("\nAfter eliminating implication:")
print(step1)

cnf = to_cnf(expression, simplify=True)

print("\nConjunctive Normal Form:")
print(cnf)

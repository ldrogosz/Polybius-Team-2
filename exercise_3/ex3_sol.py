import sympy as sp
from sympy import S
from sympy.calculus.util import continuous_domain

x, y = sp.symbols("x y")

equation = (x+3)*sp.exp(y*(x+3))-x-2
solved = sp.solve(equation,y)
print(f"The function f(x) = {solved}")

y_x = sp.ln((x+2)/(x+3))/(x+3)
print(f"The domain of this function is: {continuous_domain(y_x, x, S.Reals)}")


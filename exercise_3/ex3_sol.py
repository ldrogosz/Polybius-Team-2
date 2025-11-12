import sympy as sp

x, y = sp.symbols("x y")

equation = (x+3)*sp.exp(y*(x+3))-x-2
solved = sp.solve(equation,y)
print(f"The function f(x) = {solved}")


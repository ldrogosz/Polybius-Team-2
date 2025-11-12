import sympy as sp

x, y = sp.symbols("x y")
leftdoor_limit = sp.limit(2+((x+2)**100)*(sp.exp((-1)/((x+2)**2))),x,-2)
print(f"The limit of left door is: {leftdoor_limit}")

x, y = sp.symbols("x y")
rightdoor_limit = sp.limit(sp.exp(x+2)/(x+(2*(sp.exp(x+2)))),x,-2)
print(f"The limit of right door is: {rightdoor_limit}")

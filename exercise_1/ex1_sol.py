import sympy as sp

z_exit, k, z_initial, u = sp.symbols("z_exit k z_initial u")

# This part transforms the equation into a function of k=output
equation = z_exit-(u**k)*z_initial
solved = sp.solve(equation,k)
print(f"Expression for the number of moves is k = {solved}")

# Calculate z_initial
alpha=2
z_initial = ((-2)**alpha)*(1j**(4*alpha))*(abs(((sp.sqrt(3)+1j)/((sp.sqrt(3)-1j)**alpha))))
print(f"z_initial = {z_initial}")

# This is based on what the solved outputs but with variables substituted to find a numerical answer
number_of_moves = sp.solve(k-sp.ln(2j/2)/sp.ln((sp.sqrt(3)+1j)/2),k)
print(f"The minimum number of moves is: {number_of_moves}")


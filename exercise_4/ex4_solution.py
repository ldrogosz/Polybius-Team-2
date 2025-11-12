import sympy as sp
from scipy.special import comb
import cmath

alpha = 2
x = sp.symbols("x")

s_sub1 = {comb(alpha,alpha-1)*1j,sp.limit((1-x)/(x**5),x,0)}
s_sub2 = {sp.limit(1/(x-1)+1,x,1),cmath.sqrt(-2)}
s_set = s_sub1.intersection(s_sub2)
q_set = {alpha*sp.exp(sp.ln(1j))}.difference({3})
print(f"ssub1: {s_sub1}\nssub2: {s_sub2}\nsset: {s_set}\nqset: {q_set}")

s_powerset = [{},{comb(alpha,alpha-1)*1j},{sp.limit((1-x)/(x**5),x,0)},{comb(alpha,alpha-1)*1j, sp.limit((1-x)/(x**5),x,0)}]

p_premise = (s_powerset==[{},{2},{"NaN"},{2, "NaN"}])
q_premise = (s_set.intersection(q_set).intersection({"NaN"}) == set())
r_premise = not (not p_premise)

main_premise = ((p_premise<=q_premise)<=p_premise)<=r_premise

print("Premise 𝑝: ℘(S) ≡ {∅, {α}, {∞}, {α, ∞}} is",p_premise)
print("Premise 𝑞: S ∩ Q ∩ {+∞} ≡ {∅} is",q_premise)
print("Premise 𝑟: ¬(¬p) is",r_premise)
print("The premise ((p→q)→p)→r is", main_premise,"so the door to open is:")
if main_premise:
    print("Left") 
else:
    print("Right")


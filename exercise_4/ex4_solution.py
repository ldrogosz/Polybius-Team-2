import math

s_sub1 = {2j, "NaN"}
s_sub2 = {"NaN", 2j}
s_set = s_sub1.intersection(s_sub2)
q_set = {2j}.difference({3})

s_powerset = [{},{2j},{"NaN"},{2j, "NaN"}]
p_premise = (s_powerset==[{},{2},{math.inf},{2, math.inf}])
q_premise = (s_set.intersection(q_set).intersection({"NaN"}) == set())
r_premise = not (not p_premise)
main_premise = ((p_premise<=q_premise)<=p_premise)<=r_premise
print("Premise p is",p_premise)
print("Premise q is",q_premise)
print("Premise r is",r_premise)
print("The premise ((p→q)→p)→r is", main_premise,"so the door to open is:")
if main_premise:
    print("Left") 
else:
    print("Right")


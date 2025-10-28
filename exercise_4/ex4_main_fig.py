import cmath
import matplotlib as mpl
import matplotlib.pyplot as plt

s_sub1 = {2j, "NaN"}
s_sub2 = {"NaN", 2j}
s_set = s_sub1.intersection(s_sub2)
q_set = {2j}.difference({3})

s_powerset = [{},{2j},{"NaN"},{2j, "NaN"}]
p_premise = (s_powerset==[{},{2},{"NaN"},{2, "NaN"}])
q_premise = (s_set.intersection(q_set).intersection({"NaN"}) == set())
r_premise = not (not p_premise)

if (((p_premise<=q_premise)<=p_premise)<=r_premise):
    print("Left")
else:
    print("Right")

import cmath
import matplotlib as mpl
import matplotlib.pyplot as plt

s_sub1 = {2j, cmath.inf}
s_sub2 = {cmath.inf, 2j}
s_set = s_sub1.intersection(s_sub2)
q_set = {2j}.difference({3})

s_powerset = [{},{2j},{cmath.inf},{2j, cmath.inf}]
p_premise = (s_powerset==[{},{2},{cmath.inf},{2, cmath.inf}])
q_premise = (s_set.intersection(q_set).intersection({cmath.inf}) == set())
r_premise = not (not p_premise)

if (((p_premise<=q_premise)<=p_premise)<=r_premise):
    print("Left")
else:
    print("Right")

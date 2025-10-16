# Name:Roshan Yadav
# Roll No: 2311144
# Assgn_12: Gaussian Quadraturefrom

from Func_lib_for_assgn12 import *

print("\n")




#Question 1
print("solving Question 1\n")
n,i=find_opt_n(k=1,a=0,b=1,val=1.089429413,e=10**-9,t=0)
r=gauss_quad_int(k=1,a=-1,b=1,n=n)
print(f" The answer to question 1 is {r}\n")

# Question 2
print("Solving Question 2\n")

n,i,m,j=find_opt_n(k=2,a=0,b=1,val=1.089429413,e=10**-9)
p=gauss_quad_int(k=2,a=0,b=1,n=n)
q=simpson_int(t=2,a=0,b=1,N=m)

print(f"For accuracy up to 9 decimal places\n")
print(f"For Simpson it requires N={m} and result is {q}")
print(f"For Gauss Quadrature it requires N={n} and result is {p}\n")

# Results:
"""
solving Question 1

 The answer to question 1 is 0.48749549439935536

Solving Question 2

For accuracy up to 9 decimal places

For Simpson it requires N=20 and result is 1.089429412781523
For Gauss Quadrature it requires N=8 and result is 1.0894294131091893


"""


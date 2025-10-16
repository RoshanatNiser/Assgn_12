# Name:Roshan Yadav
# Roll No: 2311144
# Func lib for Assgn_12: Gaussian Quadrature

import numpy as np


# Defining Functions
def f(x,k):
    if k==1:
        """For Question 1"""
        return ((x**2)/(1+x**4))
    elif k==2:
        """For Question 2"""
    return np.sqrt(1+x**4)

    

def simpson_int(t=2,a=-1,b=1,N=1000):
    
    '''This does Numerical intergartion of f(x) from a to b
    using Simpson method. 

    Formula used: 
    S_n= summation w(x_n)*f(x_n) from n=0 to n=N
    where w(x_0)=w(x_N)=h/3, w(x_i)=2h/3 for all even i and w(x_j)=4h/3 for odd j given h=(b-a)/N.'''

    #Find h
    h=(b-a)/N

    #Intialising the result
    r=0

    # Summation loop for summation of w(x_n)*f(x_n) from n=0 to N
    for i in range(0,N+1):

        # Finding x_i
        x=a+i*h

        # Finding weight
        if i==0 or i==N:
            w=h/3
        elif i%2==0:
            w=2*h/3
        else:
            w=4*h/3
        
        # Summation step
        r=r+w*f(x,t)

    return r


def gauss_quad_int(k=1,a=-1,b=1,n=13):
    '''This does Numerical intergartion of f(x) from a to b
    using Gauss Quadrature. '''
    x,w=np.polynomial.legendre.leggauss(n)

    s=0
    t=[]
    for i in range(n):
        t=((b-a)/2)*x[i] +(b+a)/2
        s=s+(w[i])*(f(t,k))

    r= ((b-a)/2)*s
    return r

def find_opt_n(k,a=-1,b=1,val=2,e=10**-9,max_iter=1000,t=1):
    """ This function find N for Gauss Quadrature and Simpson"""

    if t==1: # the value of t lets choose wheather to find N for Simpson or not.

        # Finding n for for Simpson method
        m=20
        for j in range(max_iter):
            r=simpson_int(t=k,a=a,b=b,N=m)
            if abs(r-val) > e:
                m=m+20
                continue
            elif abs(r-val) < e:
                break
        
        # Finding n for for Gauss Quadrature
        n=2
        for i in range(max_iter):
            r = gauss_quad_int(k=k,a=a,b=b,n=n)
            if abs(r-val) > e:
                n=n+1
                continue
            elif abs(r-val) < e:
                break
        return n,i,m,j
    
    else:
        # Finding n for for Gauss Quadrature
        n=2
        for i in range(max_iter):
            r = gauss_quad_int(k=k,a=a,b=b,n=n)
            if abs(r-val) > e:
                n=n+1
                continue
            elif abs(r-val) < e:
                break
        return n,i

    






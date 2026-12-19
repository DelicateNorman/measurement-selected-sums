"""Rational verification of the degree-seven signs in the paper."""
from fractions import Fraction as F
from math import comb, factorial


def poly(k,n):
    # coefficients of mu_k,n(1+y) with all powers of 1+y at zero removed
    d=min(k,n)
    return [sum((-1)**i*F(comb(k,i)*factorial(n),n**i*factorial(n-i))*comb(d-i,j)
                for i in range(d-j+1)) for j in range(d+1)]


def shift(p,z):
    return [sum(p[i]*comb(i,j)*z**(i-j) for i in range(j,len(p)))
            for j in range(len(p))]


def bracket(k,n,N):
    q=poly(k,n)
    left,right=0,k*N
    while right>left+1:
        mid=(left+right)//2
        if min(shift(q,F(mid,N)))>0:right=mid
        else:left=mid
    a,b=F(left,N),F(right,N)
    assert shift(q,a)[0]<0 and min(shift(q,b))>0
    return a,b


def check(k,n,report=True):
    a,b=bracket(k,n,10**7)
    if k==5:
        u=F(1,n)
        triple=a+7*u-1
        radius=b-3*u
        assert radius>0
        pair=a**3+10*u*a*a+30*u*u*a-12*u*u-2*u*b-(14*u+b)*radius**2
    else:
        assert (k,n)==(6,4)
        triple=a+F(1,2)
        pair=a**3+F(7,4)*a*a-F(19,8)*b-F(275,32)
    if report:
        # The displayed integer margins are rounded down after multiplication by 10000.
        print(k,n,int(a*10**7),int(b*10**7),triple*10000//1,pair*10000//1)
    return triple,pair


if __name__=="__main__":
    if not __debug__: raise RuntimeError("enable assertions")
    print("k n 10^7*z endpoints 10^4*triple and pair floors")
    values=[check(5,n) for n in range(4,22)]+[check(6,4)]
    assert all(t>F(19,1000) and p>F(1,10) for t,p in values)
    # Failure of this proof condition is not a counterexample.
    lo,hi=bracket(5,22,10**7)
    assert hi+F(7,22)-1<0
    print("22-outcome triple multiplier at y=-1 is negative")

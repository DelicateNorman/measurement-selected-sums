"""Independent matrix tests. Exact small Gaussian-integer input, realification,
and object-valued integer products to avoid any fixed precision overflow."""
import itertools as it
from collections import Counter
from math import comb
from fractions import Fraction as F
from sympy import Matrix, eye, I, kronecker_product as kron
import numpy as np
from counterexample import family, mu, positive
from controls import pack

if not __debug__: raise RuntimeError("enable assertions")
X=Matrix([[0,1],[1,0]])
Y=Matrix([[0,-I],[I,0]])
Z=Matrix.diag(1,-1)
U=eye(2)
H=kron(Matrix([[1,1],[1,-1]]),Matrix([[1,1],[1,-1]]))

def C3():
    base=[4*eye(8)[:,2*i:2*i+2]*eye(8)[2*i:2*i+2,:] for i in range(4)]
    def row(T):
        vs=[Matrix.vstack(*[H[j,i]*T[j] for j in range(4)]) for i in range(4)]
        return [a*a.H for a in vs]
    return [base,row([U]*4),row([U,I*X,-I*Y,I*Z]),row([U,-I*Y,I*Z,I*X])]

def binary():
    return [[eye(4)+A,eye(4)-A] for A in [kron(X,U),kron(Y,U),kron(Z,X),kron(Z,Y),kron(Z,Z)]]

def real(P,D):
    data=dict(measurements=[[pack(A) for A in row] for row in P],
              dimension=P[0][0].rows,denominator=D)
    ms,_=family(data)
    return np.array(ms,dtype=object)

def mixed_eq(sel,D,n):
    k=len(sel)
    for i,A in enumerate(sel):
        T=0
        for p in it.permutations(sel[:i]+sel[i+1:]):
            w=A
            for M in p:
                w=w@M
            T+=w@A
        from math import factorial
        if not np.array_equal(n**(k-1)*T, factorial(k-1)*D**k*A):return False
    return True

def test(P,D,k):
    n=P.shape[1]
    d=P.shape[2]
    E=np.eye(d,dtype=object)
    strings=0
    for ix in it.combinations(range(len(P)),k):
        sums=Counter()
        for sel in it.product(*[list(P[i]) for i in ix]):
            T=sum(sel)
            assert mixed_eq(sel,D,n)
            # Newton sums via the differential recursion in the original variable
            poly=[F(1)]+[F(0)]*n
            for _ in range(k):
                poly=[a-(F(n+1-j,n)*poly[j-1] if j else 0) for j,a in enumerate(poly)]
            powers=[E]
            for j in range(1,2*n+1):
                powers.append(powers[-1]@T)
                v=F(int(powers[-1].trace()),D**j)
                v+=sum(poly[i]*F(int(powers[j-i].trace()),D**(j-i)) for i in range(1,min(j,n+1)))
                if j<=n:v+=j*poly[j]*F(d,n)
                assert not v
            # Compress the fresh-outcome powers, conditional moments at every anchor.
            for i,A in enumerate(sel):
                R=T-A
                w=E
                for j in range(n+1):
                    assert np.array_equal(d*(A@w@A),D*int(w.trace())*A)
                    w=w@R
                    key=i,A.tobytes() if A.dtype!=object else tuple(A.flat),j
                    sums[key]+=powers[j]
            strings+=1
        for (_,flat,_),T in sums.items():
            A=np.array(flat,dtype=object).reshape(E.shape)
            r=d//n
            # T must be alpha A/D + beta (I-A/D).
            x=int((T@A).trace())
            y=D*int(T.trace())-x
            assert np.array_equal(D**2*r*(d-r)*T,(d-r)*x*A+r*y*(D*E-A))
    print("settings tested",k,"n",n,"strings",strings,"compression, moments, spectra, anchored equations OK")

A=real(C3(),4)
test(A,4,2)
test(A,4,3)
counts=Counter()
for c in it.product(*A):
    T=sum(c)
    assert not mixed_eq(c,4,4)
    counts[F(int(np.linalg.matrix_power(T,4).trace()),2*4**4)]+=1
assert counts=={64:192,65:64}
print("C3 order four rejected, fourth moments:",counts)
test(real(binary(),2),2,5)

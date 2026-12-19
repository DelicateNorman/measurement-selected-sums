"""Direct enumeration checks on deliberately nonideal, unequal-rank systems."""
import itertools as it
from fractions import Fraction as F
from math import comb,factorial
from functools import lru_cache
import numpy as np

def ensemble(k,n):
    # Three coordinates, different arities padded with nulls. Rational orthogonal matrices.
    vs=[[1,2,2],[2,-1,2],[2,2,-1],[1,-2,2],[-2,1,2],[2,-2,1]]
    data=[]
    for i,v in enumerate(vs[:k]):
        H=9*np.eye(3,dtype='int64')-2*np.outer(v,v)
        assert np.array_equal(H.T@H,81*np.eye(3))
        row=[np.zeros((3,3),dtype='int64') for _ in range(n)]
        for j,w in enumerate(H):
            row[j if i%2==0 else int(j==2)]+=np.outer(w,w)
        data.append(row)
    return data


def check(k,n):
    rows=ensemble(k,n)
    u=F(1,n)
    @lru_cache(None)
    def delta(ix):
        m=len(ix)
        mat=np.array([sum(t) for t in it.product(*(rows[i] for i in ix))],dtype=object)
        I=np.eye(3,dtype=object)
        mat-=81*I
        power=np.repeat(I[None,:,:],len(mat),axis=0)
        # Coefficients at infinity of the ideal shifted polynomial by binomial expansion.
        c=[sum((-u)**a*comb(m,a)*factorial(n)*comb(n-a,j-a)/factorial(n-a)
               for a in range(min(m,j)+1)) for j in range(n+1)]
        dif=[F(0)]
        moments=[F(n)]
        for j in range(1,8):
            power=power@mat
            t=F(int(np.trace(power,axis1=1,axis2=2).sum()),81**j*3*n**m)
            a=-sum(c[l]*moments[j-l] for l in range(1,min(j,n+1)))
            if j<=n:a-=j*c[j]
            moments.append(a)
            dif.append(t-a/n)
        return dif
    def step(ix,j,a):
        v=delta(ix)
        return sum(comb(a,r)*u**r*factorial(j)/factorial(j-r)*v[j-r] for r in range(min(j,a)+1))
    ix=tuple(range(k))
    for m in range(2,k+1):
        for sub in it.combinations(ix,m):
            res=delta(sub)
            assert res[1:4]==[0]*3 and res[4]>0
            assert res[5]==5*(m-2)*u*res[4]
            for r in (2,3):
                if r>=m:continue
                for j in range(2*r+2):
                    h=sum((-1)**(r-l)*comb(m-l-1,r-l)*step(z,j,m-l)
                          for l in range(2,r+1) for z in it.combinations(sub,l))
                    assert h==res[j]
    print("k,n",k,n,"degree 5 and 7 reductions OK, nonzero fourth excess",delta(ix)[4])

if not __debug__:raise RuntimeError("enable assertions")
for k,n in [(5,3),(4,5),(5,4),(4,7)]:
    check(k,n)

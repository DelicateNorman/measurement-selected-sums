"""Sufficient exact test for a counterexample. Positive output would refute the bound."""
from fractions import Fraction
from itertools import product
from math import comb
from pathlib import Path
import json
import sys


def require(ok,message):
    if not ok:
        raise ValueError(message)


def integer(x):
    require(type(x) is int,"integer expected")
    return x


def mu(k,n,t):
    a=Fraction(1)
    y=Fraction(0)
    for j in range(min(k,n)+1):
        y+=comb(k,j)*a*t**(n-j)
        a*=-Fraction(n-j,n)
    return y


def positive(A):
    """Sylvester with exact fraction-free elimination, real symmetric input."""
    B=[row[:] for row in A]
    prev=1
    for i in range(len(B)):
        pivot=B[i][i]
        if pivot<=0:
            return False
        for j in range(i+1,len(B)):
            for h in range(i+1,len(B)):
                B[j][h],rem=divmod(pivot*B[j][h]-B[j][i]*B[i][h],prev)
                require(rem==0,"nonexact division")
        prev=pivot
    return True


def realify(mat,d):
    require(type(mat) is list and len(mat)==d,"matrix dimension")
    out=[[0]*(2*d) for _ in range(2*d)]
    for i,row in enumerate(mat):
        require(type(row) is list and len(row)==d,"row length")
        for j,v in enumerate(row):
            require(type(v) is list and len(v)==2,"complex integer pair")
            a,b=map(integer,v)
            out[i][j]=out[i+d][j+d]=a
            out[i+d][j]=b
            out[i][j+d]=-b
    return out


def family(data):
    d=integer(data["dimension"])
    den=integer(data["denominator"])
    ms=data["measurements"]
    require(d>=1 and den>0 and type(ms) is list and len(ms)>=2,"invalid parameters")
    require(type(ms[0]) is list and len(ms[0])>=2,"outcomes")
    n=len(ms[0])
    h=range(2*d)
    rows=[]
    for setting in ms:
        require(type(setting) is list and len(setting)==n,"unequal arity")
        row=[realify(M,d) for M in setting]
        for i in h:
            for j in h:
                require(sum(M[i][j] for M in row)==den*(i==j),"incomplete")
                for M in row:
                    require(M[i][j]==M[j][i],"not Hermitian")
                    require(sum(M[i][l]*M[l][j] for l in h)==den*M[i][j],"not idempotent")
        # Projections summing to one are orthogonal: sandwich by any of them.
        rows.append(row)
    return rows,den


def check(data):
    ms,den=family(data)
    k,n=len(ms),len(ms[0])
    w=data["separator"]
    require(type(w) is list and len(w)==2,"rational pair required")
    a,b=map(integer,w)
    require(a>0 and b>0 and mu(k,n,Fraction(a,b))<0,"separator not certified")
    h=range(len(ms[0][0]))
    count=0
    for choices in product(*ms):
        B=[[den*a*(i==j)-b*sum(M[i][j] for M in choices) for j in h] for i in h]
        require(positive(B),"some selected sum reaches the separator")
        count+=1
    require(count==n**k,"enumeration failed")
    return dict(counterexample=True,settings=k,outcomes=n,strings=count)


if __name__=="__main__":
    def unique(pairs):
        require(len(dict(pairs))==len(pairs),"duplicate key")
        return dict(pairs)
    try:
        obj=json.loads(Path(sys.argv[1]).read_text(),object_pairs_hook=unique)
        print(json.dumps(check(obj)))
    except (ValueError,KeyError,TypeError,IndexError) as e:
        print(json.dumps(dict(counterexample=False,reason=str(e))))
        sys.exit(1)

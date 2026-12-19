"""Controls for the strict witness format and direct-sum relabelling."""
from counterexample import positive, check, family, mu
from itertools import product
from copy import deepcopy
from fractions import Fraction as Q
import json
from pathlib import Path
from sympy import Matrix, I

def pack(M):
    return [[[int(z.as_real_imag()[0]),int(z.as_real_imag()[1])] for z in row] for row in M.tolist()]

def fixture():
    Y=Matrix([[1,-I],[I,1]])
    X=Matrix([[1,1],[1,1]])
    obs=[[pack(A),pack(2*Matrix.eye(2)-A)] for A in [X,Y]]
    return dict(dimension=2,denominator=2,measurements=obs,separator=[3,2])

def must_fail(d,expected):
    try:check(d)
    except ValueError as e:
        assert expected in str(e),str(e)
        return
    raise AssertionError("accepted bad data")

if not __debug__:raise RuntimeError("enable assertions")
if __name__=='__main__':
    f=fixture()
    assert f==json.loads(Path("boundary.json").read_text())
    assert mu(2,2,Q(3,2))<0
    must_fail(f,"reaches")
    must_fail(dict(f,separator=[2,1]),"not certified")
    must_fail(dict(f,separator=[1,0]),"not certified")
    must_fail(dict(f,dimension=3),"dimension")
    must_fail(dict(f,denominator=0),"parameters")
    bad=deepcopy(f)
    bad["measurements"][0][1][0][0][0]=0
    must_fail(bad,"incomplete")
    bad=deepcopy(f)
    B=Matrix([[2,2*I],[0,0]])
    bad["measurements"][1]=[pack(B),pack(2*Matrix.eye(2)-B)]
    must_fail(bad,"Hermitian")
    bad=deepcopy(f)
    for s in bad["measurements"][0]:
        s[0][1]=s[1][0]=[0,0]
    must_fail(bad,"idempotent")
    # One genuine PVM fails strict positivity at its largest selected value.
    A=[[pack(Matrix.diag(1,1,0)),pack(Matrix.diag(0,0,1)),pack(Matrix.zeros(3))],
       [pack(Matrix.diag(1,0,0)),pack(Matrix.diag(0,1,0)),pack(Matrix.diag(0,0,1))]]
    rows,d=family(dict(dimension=3,denominator=1,measurements=A))
    # Cycle the three outcome permutations independently and direct-sum all 9 blocks.
    def vec(M): return [M[j][j] for j in range(3)]
    v=[[vec(M) for M in row] for row in rows]
    assert not positive([[2*(i==j)-rows[0][0][i][j]-rows[1][0][i][j] for j in range(6)] for i in range(6)])
    S=[(i,j) for i in range(3) for j in range(3)]
    lift=[[[v[x][(a+i[x])%3][t] for i in S for t in range(3)] for a in range(3)] for x in range(2)]
    def scores(block):return [max(sum(y) for y in zip(*z)) for z in product(*block)]
    assert max(scores(v))==max(scores(lift))==2
    assert {sum(w) for t in lift for w in t}=={9}
    assert not positive([[1,1],[1,1]]) and positive([[2,1],[1,2]])
    assert not positive([[1,2],[2,1]]) and not positive([[0,0],[0,1]])
    # All principal-minor tests here are exact, also for matrices with zero pivots.
    for a,b,c in product(range(-3,4),repeat=3):
        assert positive([[a,b],[b,c]])==(a>0 and a*c>b*b)
    print("8 wrong inputs, 343 boundaries / signs, rank-zero and unequal-rank lift OK")

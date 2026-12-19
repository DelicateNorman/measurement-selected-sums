"""Second calculation via the differential recurrence, exact symbolic division and Sturm counts."""
from sympy import symbols, Rational, Poly, div, diff, expand, simplify
from signs import bracket,poly

y,z,u=symbols("y z u")
def q(j):
    # (1-u d/dx)^j x^(1/u) / x^(1/u-j), x=1+y
    w=1
    for i in range(j):
        w=expand((y+i*u)*w-u*(1+y)*diff(w,y))
    return w
def move(f,a):
    for i in range(a):
        f=expand(f+u*diff(f,y))
    return f

def parts(m,special):
    g=q(m)
    if special:
        g,rem=div(g.subs(u,Rational(1,4)),1+y,y)
        assert rem==0
    h,rem=div(g.subs(y,z)**2-g**2,z-y,y)
    assert rem==0
    t=move(h,m-3)
    p=q(3)
    quotient,low=div(t,p*p,y)
    pair=Poly(move(h,m-2)-(m-2)*move(p*p*quotient,1),y)
    assert Poly(low,y).degree()<=5 and pair.degree()==7
    vec=(quotient,pair.nth(6),pair.nth(4))
    if special:
        vec=tuple(expand(x.subs(u,Rational(1,4))) for x in vec)
    print(m,vec)
    return vec

if not __debug__:raise RuntimeError("enable assertions")
assert parts(4,False)==(y+z+7*u,-z-14*u,z**3+10*u*z**2+30*u**2*z+16*u**2)
assert parts(5,True)==(y+z+Rational(3,2),-2*z-Rational(13,2),z**3+7*z**2/4+5*z/8+Rational(37,32))
for k,n in [(5,l) for l in range(4,23)]+[(6,4)]:
    full=Poly(q(k).subs(u,Rational(1,n)),y)
    f=full.exquo(Poly((1+y)**max(k-n,0),y,domain=full.domain))
    assert list(reversed(f.all_coeffs()))==poly(k,n)
    lo,hi=bracket(k,n,10**7)
    assert f.count_roots(lo,hi)==1 and f.count_roots(hi,k)==0
print("20 independent largest-root Sturm counts; includes cutoff control")

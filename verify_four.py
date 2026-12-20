"""Checks for the Collatz folded-gap argument. We never enumerate Collatz initial values."""
from fractions import Fraction as F
from itertools import product
from log_bounds import lg, ceil
if not __debug__:raise RuntimeError("Assertions required")

def forward_d(i):
    # Exact d from the change in floor(i*log_2(3)).
    return 1 << ((3**(i+1)).bit_length()-(3**i).bit_length())

def initial(C):
    # First step sends 4m,4m+c into the upper part of [4m,8m).
    # Then divide folded values and their multipliers by 2.
    # Triple (positive gap, larger-point multiplier, smaller-point multiplier).
    for c in range(5,C+1,4):
        # First gap after the rescaling is 3(c-1)/4. Larger multiplier 1 or 2.
        v=3*((c-1)//4)
        if v%2:yield (v,1,2)
        elif not v%4:yield (v,2,2)

def successors(state,d):
    g,u,v=state
    n=3*g+u-v
    if n%d: return
    q=n//d
    if q<=0: return
    for a in (1,2):
        if d*a<2*u:continue
        for b in (1,2):
            if d*b<2*v:continue
            if (q-a+b)%2:continue
            if a==b==2 and q%4:continue
            yield (q,a,b)
def gap_check(C=10**6):
    states=set(initial(C))
    sizes=[len(states)]
    for i in range(1,256):
        d=forward_d(i)
        states={z for t in states for z in successors(t,d)}
        sizes.append(len(states))
        if not states:break
    print("Excess limit =",C,"first empty layer =",len(sizes))
    print("State counts at layers 1, 2, ...:",sizes)
    assert not states
    if C == 10**6:
        assert len(sizes) == 112 and sizes[0] == 187499 and sizes[-2] == 2

def boundary_tests():
    def allowed(block):
        return all({x,y}!={1,4} for i,x in enumerate(block)
                   for y in block[i+1:i+3])
    def gcdv(v):
        return 2 if all(x%2==0 for x in v) else 1
    for v in product((1,2,4),repeat=3):
        if not allowed(v):continue
        x,y,z=v
        assert abs(x-2*y+z)<=2*gcdv(v)
        if x-2*y+z==0:assert x==y==z
    for v in product((1,2,4),repeat=4):
        if not allowed(v):continue
        x,y,z,u=v
        assert abs(x-y-z+u)<=2*gcdv(v)
    for x,y,z in product((2,4),repeat=3):
        assert 1<=(8-2*y+x)//2<=4
        assert -5<=(2*z-16+y)//2<=-2
    print("Allowed three- and four-entry blocks, two boundary ranges OK.")
def rotation_tests():
    from math import gcd
    total=0
    for n in range(5,221):
        for b in range(1,n):
            if gcd(b,n)!=1:continue
            t=pow(b,-1,n)
            s=min(t,n-t)
            u=(n-2-(s-1)*b)%n
            assert u==(n-2+(n-s+1)*b)%n
            assert (u+1)%n==(n-2+(t-s+1)*b)%n
            if t<n-t:
                assert t-s+1==1 and (n-s+1)-t==abs(n-2*t)+1
            else:
                assert n-s+1==t+1 and t-s+1==abs(n-2*t)+1
            for i in range(1,s):
                j=(n-2-i*b)%n
                assert 0<=j<=n-4
                assert (j+1)%n==(n-2+(t-i)*b)%n
            total+=1
    print("Inverse-step cyclic index tests:",total)
def differences(words):
    return {(x-z,y-u) for x,y in words for z,u in words}
def counts():
    small={(a,b) for a in (2,4) for b in (2,4) if a<=b}
    large={(a,b) for a in (1,2,4) for b in (2,4) if a<=b}
    assert len(differences(small))==7 and len(differences(large))==17
    assert len([(x,y) for x in (1,2,4) for y in (1,2,4) if x<=y])==6
    assert lg(F(43,40))[1]<F('.105')
    l,u=lg(3)
    assert l>F('1.5849') and u<F('1.585')
    assert lg(7)[1]<F('2.808') and lg(F(17,7))[1]<F('1.281')
    singles=F('.1701'); pairs=F('.4151')
    startup=F('1.10')*(singles*F('1.585')+pairs*F('2.585'))/F('1.5849')
    gaps=F('1.003')*(singles*F('1.585')+pairs*F('2.808')+F('.106')*F('1.281'))/F('1.5849')
    sparse=(singles*F('1.585')+pairs*F('2.808'))/F('1.5849')
    assert startup<F('.932') and gaps<F('.995') and sparse<F('.906')
    core = F('1.10') * sparse
    assert core < F('.997')
    print("Core count exponent below 0.997, upper bound:",ceil(core*10**7),"/ 10^7")
    print("Logarithmic count exponents, upper bounds:",*(ceil(x*10**7) for x in (startup,gaps,sparse)),"/ 10^7")
def reverse_ok(c,h):
    # Reference phases just before the minimum are {-j*log_2(3)}.
    # Reverse reconstruction for checking the sparse-residue rule only.
    carry=c
    letters=[]
    for i in range(1,h+1):
        d=4 if i==1 else forward_d(i-1)
        f=next(x for x in (-2,0,2) if (d*carry-x)%3==0)
        if d==2 and letters and (f,letters[-1]) not in differences({(2,2),(2,4),(4,4)}):
            return False
        carry=(d*carry-f)//3
        letters.append(f)
    return True
def residue_test():
    for h in range(1,10):
        ds=[4]+[forward_d(i) for i in range(1,h)]
        j=ds.count(2)
        assert sum(reverse_ok(x,h) for x in range(3**h))==7**j*3**(h-2*j)
    print("Reversed residue formula independently counted through 3^9.")
if __name__=="__main__":
    counts()
    boundary_tests()
    rotation_tests()
    residue_test()
    gap_check()


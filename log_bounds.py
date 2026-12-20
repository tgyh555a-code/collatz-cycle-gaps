"""Certificates using only exact integers and rational intervals. No Collatz starting values."""
from functools import lru_cache
from fractions import Fraction as F
if not __debug__: raise RuntimeError("Assertions must be on.")
ONE=1<<42
def ceil(r):return -(-r.numerator//r.denominator)
def floor(r):return r.numerator//r.denominator
@lru_cache(None)
def short(x):
    assert 1<=x<=2
    z=(x-1)/(x+1)
    # ln(x) = 2 atanh(z). For the tail replace all denominators by 31.
    lo=2*sum(z**(2*i+1)/(2*i+1) for i in range(15))
    return lo,lo+2*z**31/(31*(1-z*z))
ln2l,ln2u=short(F(2))
def split(x):
    x=F(x);assert x>0
    j=x.numerator.bit_length()-x.denominator.bit_length()
    t=x/F(2)**j
    if t<1: j-=1;t*=2
    assert 1<=t<2
    return j,t
@lru_cache(None)
def lg(x):
    j,t=split(x)
    lo=short(F(floor(ONE*t),ONE))[0]/ln2u
    up=short(F(ceil(ONE*t),ONE))[1]/ln2l
    return j+F(floor(ONE*lo),ONE),j+F(ceil(ONE*up),ONE)

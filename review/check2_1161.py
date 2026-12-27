import sys,re
from math import gcd,factorial
from functools import lru_cache
rows={}
for line in open(sys.argv[1]):
    m=re.match(r'n=(\d+) mode_k=(\d+) ratio_to_\(n-1\)!=([\d.]+) second_k=(\d+) .* orders=(\d+)',line)
    if m: rows[int(m[1])]=(int(m[2]),float(m[3]),int(m[4]),int(m[5]))
# 1) full exact order distribution by recurrence on the cycle containing n, n<=70
P=[{1:1}]
bad=0
for n in range(1,71):
    d={}
    for j in range(1,n+1):
        w=factorial(n-1)//factorial(n-j)
        for L,c in P[n-j].items():
            L2=L*j//gcd(L,j); d[L2]=d.get(L2,0)+w*c
    P.append(d)
    if n>=3:
        k=max(d,key=d.get); top=d[k]; ties=sum(1 for v in d.values() if v==top)
        mk,r,k2,no=rows[n]
        ok = k==mk and ties==1 and len(d)==no and abs(top/factorial(n-1)-r)<1e-9
        if not ok: bad+=1; print('MISMATCH',n,k,mk,len(d),no)
print('exact full distribution n=3..70: mismatches',bad)
# 2) Beker k vs stated mode, 121..250
def lcm_upto(m):
    L=1
    for i in range(1,m+1): L=L*i//gcd(L,i)
    return L
def beker(n):
    k=1
    while k%lcm_upto(n-k): k+=1
    return k
bb=[n for n in range(121,251) if beker(n)!=rows[n][0]]
print('Beker k == stated mode for n=121..250; disagreements:',bb)
exc=[n for n in range(3,121) if beker(n)!=rows[n][0]]
print('exceptions n<=120:',len(exc),exc)
# 3) exact f_k(n) for every k<=n at sample n: stated mode is the max among k<=n
def g(d,n):
    J=[j for j in range(1,n+1) if d%j==0]; c=[1]+[0]*n
    for m in range(1,n+1): c[m]=sum(factorial(m-1)//factorial(m-j)*c[m-j] for j in J if j<=m)
    return c[n]
def primes(k):
    ps=[];p=2
    while p*p<=k:
        if k%p==0:
            ps.append(p)
            while k%p==0:k//=p
        p+=1
    if k>1: ps.append(k)
    return ps
def f(k,n):
    ps=primes(k);s=0
    for mask in range(1<<len(ps)):
        d=1;sg=1
        for i,p in enumerate(ps):
            if mask>>i&1: d*=p;sg=-sg
        s+=sg*g(k//d,n)
    return s
for n in [int(x) for x in sys.argv[2:]]:
    vals={k:f(k,n) for k in range(1,n+1)}
    k=max(vals,key=vals.get); srt=sorted(vals.values())
    print(n,'max over k<=n at',k,'stated',rows[n][0],'OK' if k==rows[n][0] and srt[-1]>srt[-2] else 'MISMATCH', 'ratio %.9f'%(vals[k]*10**12//factorial(n-1)/1e12),'stated %.9f'%rows[n][1])

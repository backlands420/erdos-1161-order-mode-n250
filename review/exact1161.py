import sys,re
from math import factorial
def mu_divs(k):
    # factor k
    ps=[];x=k;p=2
    while p*p<=x:
        if x%p==0:
            ps.append(p)
            while x%p==0:x//=p
        p+=1
    if x>1:ps.append(x)
    res=[]
    for mask in range(1<<len(ps)):
        d=1;s=1
        for i,p in enumerate(ps):
            if mask>>i&1:d*=p;s=-s
        res.append((k//d,s))   # divisor e=k/d with mu(d)=s  -> g_e
    return res
def g(d,n):
    J=[j for j in range(1,n+1) if d%j==0]
    c=[1]+[0]*n
    for m in range(1,n+1):
        t=0
        for j in J:
            if j<=m: t+=factorial(m-1)//factorial(m-j)*c[m-j]
        c[m]=t
    return c[n]
def f(k,n): return sum(s*g(e,n) for e,s in mu_divs(k))
if __name__=='__main__':
    # sanity: sum small n
    assert f(1,5)==1 and sum(f(k,5) for k in range(1,121) if f(k,5))==120
    out=[]
    for line in open(sys.argv[1]):
        m=re.match(r'n=(\d+) mode_k=(\d+) ratio_to_\(n-1\)!=([\d.]+) second_k=(\d+) second_ratio=([\d.]+)',line)
        if not m: continue
        n,k,r,k2,r2=int(m.group(1)),int(m.group(2)),float(m.group(3)),int(m.group(4)),float(m.group(5))
        if n<int(sys.argv[2]) or n>int(sys.argv[3]): continue
        fk=f(k,n); fk2=f(k2,n); rr=fk*1.0/factorial(n-1) if n<150 else float(fk*10**15//factorial(n-1))/1e15
        assert fk>fk2
        assert abs(rr-r)<1e-9,(n,rr,r)
        print(n,k,'max_f digits',len(str(fk)),'ratio %.12f'%rr,'> second',k2,'exact OK')

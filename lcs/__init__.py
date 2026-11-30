def recursive(x: str, y: str) -> str:
    """Recurrencia directa sin memoización."""
    def solve(i,j):
        if i==len(x) or j==len(y): return ''
        if x[i]==y[j]: return x[i]+solve(i+1,j+1)
        # Si no coinciden, probamos a descartar un símbolo de cada cadena.
        a=solve(i+1,j)
        b=solve(i,j+1)
        return a if len(a)>=len(b) else b
    return solve(0,0)

def dynamic(x: str,y: str) -> str:
    """Matriz completa de prefijos y reconstrucción inversa."""
    n,m=len(x),len(y)
    dp=[[0]*(m+1) for _ in range(n+1)]
    for i in range(1,n+1):
        for j in range(1,m+1):
            dp[i][j]=dp[i-1][j-1]+1 if x[i-1]==y[j-1] else max(dp[i-1][j],dp[i][j-1])
    # La tabla contiene longitudes; el recorrido inverso recupera los símbolos.
    out=[]
    i,j=n,m
    while i and j:
        if x[i-1]==y[j-1]:
            out.append(x[i-1]); i-=1; j-=1
        elif dp[i-1][j]>=dp[i][j-1]: i-=1
        else: j-=1
    return ''.join(reversed(out))

def hirschberg(x: str,y: str) -> str:
    """División por índices; filas sobre la cadena más corta."""
    if len(x)<len(y): x,y=y,x
    out=[]
    def row(a,b,c,d,reverse=False):
        width=d-c
        prev=[0]*(width+1)
        for i in (range(b-1,a-1,-1) if reverse else range(a,b)):
            cur=[0]*(width+1)
            for k in range(1,width+1):
                j=d-k if reverse else c+k-1
                cur[k]=prev[k-1]+1 if x[i]==y[j] else max(prev[k],cur[k-1])
            prev=cur
        return prev
    def solve(a,b,c,d):
        if a==b or c==d: return
        if b-a==1:
            if any(x[a]==y[j] for j in range(c,d)): out.append(x[a])
            return
        mid=(a+b)//2
        # Calculamos longitudes a ambos lados del corte de X.
        f=row(a,mid,c,d)
        r=row(mid,b,c,d,True)
        k=max(range(d-c+1),key=lambda j:f[j]+r[d-c-j])
        # Las filas ya no hacen falta: evitamos conservarlas en la pila.
        del f,r
        solve(a,mid,c,c+k)
        solve(mid,b,c+k,d)
    solve(0,len(x),0,len(y))
    return ''.join(out)

ALGORITHMS={'A':recursive,'B':hirschberg,'C':dynamic}
def is_subsequence(s,x):
    it=iter(x)
    return all(any(c==d for d in it) for c in s)

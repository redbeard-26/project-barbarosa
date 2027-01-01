"""Option C's step T^2 - R^2 - S^2 - V(r)(T+R)^2 as a metric. What does option D's node rule say about V = v^2?"""
import sympy as s
t,x,y,z=X=s.symbols('t x y z',real=True);r=s.sqrt(x*x+y*y+z*z);V=s.Function('V')
k=s.Matrix([1,x/r,y/r,z/r]);eta=s.diag(-1,1,1,1);q=s.Symbol('q',positive=True)
g=eta+V(r)*k*k.T;gi=eta-V(r)*(eta*k)*(eta*k).T
Ga=[[[sum(gi[a,d]*(g[d,b].diff(X[c])+g[d,c].diff(X[b])-g[b,c].diff(X[d])) for d in range(4))/2 for c in range(4)] for b in range(4)] for a in range(4)]
pt={y:0,z:0}
def ric(b,c): return sum(Ga[a][b][c].diff(X[a])-Ga[a][b][a].diff(X[c])+sum(Ga[a][a][d]*Ga[d][b][c]-Ga[a][c][d]*Ga[d][b][a] for d in range(4)) for a in range(4))
def at(e): return s.simplify(e.doit().subs(pt).doit().subs(x,q).doit())
Rm=s.Matrix(4,4,lambda b,c:at(ric(b,c)) if b<=c else 0);Rm=s.Matrix(4,4,lambda b,c:Rm[min(b,c),max(b,c)])
gp=g.subs(pt).subs(x,q);gip=gi.subs(pt).subs(x,q);mix=s.simplify(gip*Rm);G=s.simplify(mix-s.eye(4)*mix.trace()/2)
print("mixed G, clock-clock:",s.simplify(G[0,0]));print("equals -(q V)'/q^2:",s.simplify(G[0,0]+s.diff(q*V(q),q)/q**2)==0)
M=s.Symbol('M');print("all components with V = 2M/r:",s.simplify(G.subs(V(q),2*M/q).doit()))

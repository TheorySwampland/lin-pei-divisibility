# Vanishing of a centered secondary BRST scalar

Status: proved; author readback and root's sole independent whole-proof review **PASS**. The note is frozen. The [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern this bounded test. The frozen [quartet construction](background-charge-brst.md) and [product calculation](background-charge-brst-product.md) are reused.

For a current-free VOA, the literal Lian–Zuckerman associator defines a secondary scalar from two centered physical classes and two insertions of the auxiliary class \(\chi=\partial c-cf\). This scalar is well defined and identically zero. The proof supplies a complete set of representatives on which the final scalar vanishes at chain level. It does not assume an extension of the associator to a coherent \(A_\infty\) structure.

## Convention and prescription

Assume \(n\ge2\) and \(V_1=0\), and keep
\[
a=e+(n-1)f,\qquad e^2=f^2=0,\qquad(e,f)=1,
\qquad P=R^1_a\cong V_n.
\tag{1}
\]
Ghost degrees are the actual ghost numbers. All operations below have total conformal weight zero. The frozen result gives
\[
H^1_a=P,\qquad \chi\cdot P=0,\qquad P\cdot P=0,
\qquad H^3_{2a}=\mathbb C[\Theta_{2a}],
\quad \Theta_{2a}=c_{-1}c_0c_1e^{2a}.
\tag{2}
\]
Here \(\chi=-Z_0(0,f)\) is a fixed closed state, not an unspecified representative of its cohomology class.

For every state \(v\), use the standard vertex-algebra indices
\[
Y(v,z)=\sum_{r\in\mathbb Z}v_{(r)}z^{-r-1},
\qquad v\cdot w=v_{(-1)}w.
\tag{3}
\]
The symbols \(b_m,c_m\) retain the physical ghost convention \(\{b_m,c_l\}=\delta_{m+l,0}\); thus the physical \(b_{-1}\) occurring in Lian–Zuckerman is the vertex-algebra zero mode of the weight-two \(b\) state. Heisenberg modes have weight one, so \(f_m=f_{(m)}\).

Let \(N\) be the literal trilinear residue homotopy denoted \(n\) in [Lian–Zuckerman, equations (2.14)–(2.15)](https://arxiv.org/html/hep-th/9211072#S2). Its convention is
\[
\begin{aligned}
QN(A,B,C)+N(QA,B,C)&+(-1)^{|A|}N(A,QB,C)
\\
&+(-1)^{|A|+|B|}N(A,B,QC)
=(A\cdot B)\cdot C-A\cdot(B\cdot C).
\end{aligned}
\tag{4}
\]
For closed ghost-one representatives \(x,y\) of classes in \(P\), choose ghost-one states \(u,v\) with
\[
Qu=\chi\cdot x,\qquad Qv=x\cdot y,
\qquad M(x,y)=u\cdot y+\chi\cdot v-N(\chi,x,y).
\tag{5}
\]
Their momenta are \(a,2a\), respectively. Equations (2) ensure existence, and (4) gives \(QM=0\). Define \(\Phi(x,y)\) by
\[
[\chi\cdot M(x,y)]=\Phi(x,y)[\Theta_{2a}].
\tag{6}
\]

## Independence of choice

Changing \(u,v\) by closed states changes \([M]\) by an element of
\[
H^1_a\cdot y+\chi\cdot H^1_{2a}.
\tag{7}
\]
Multiplication by \(\chi\) annihilates this subspace: use \(\chi\cdot H^1_a=0\), \(\chi^2=0\), and associativity on cohomology. In fact \(\chi^2=0\) already holds on chains, as verified below.

Representative independence follows directly from (4), without an arity-four identity. If \(x\) is replaced by \(x+Q\beta\), with \(|\beta|=0\), choose \(u'=u-\chi\cdot\beta\), \(v'=v+\beta\cdot y\). If \(y\) is replaced by \(y+Q\gamma\), choose \(u'=u\), \(v'=v-x\cdot\gamma\). The corresponding changes are
\[
\begin{aligned}
M(x+Q\beta,y)-M(x,y)&=-QN(\chi,\beta,y),\\
M(x,y+Q\gamma)-M(x,y)&=Q\bigl(N(\chi,x,\gamma)-u\cdot\gamma\bigr).
\end{aligned}
\tag{8}
\]
Thus (6) is independent of representatives and nullhomotopies. Linear choices on the finite complexes, together with this independence, make \(\Phi\) a bilinear scalar on \(P\). This assertion fixes the literal residue operation \(N\); it does not assert independence under replacing \(N\) by another associator homotopy.

## A complete primary gauge

At momentum \(a\), put \(p_m=f_{-m}\) and \(\theta_m=c_{-m}\) for \(m>0\). Inside the relative weight-zero complex, take the subspace
\[
K=\left(V\otimes\mathbb C[p_1,p_2,\ldots]
\otimes\Lambda(\theta_1,\theta_2,\ldots)
\,c_1|0\rangle_{\rm gh}\otimes e^a\right)_{L_0^{\rm tot}=0}.
\tag{9}
\]
An exterior ghost factor is placed to the left of the displayed \(c_1\). Its ghost number is one plus its exterior degree. The level condition is
\[
\operatorname{wt}_V+\sum_{m>0}m\deg_{p_m}
+\sum_{m>0}m\deg_{\theta_m}=n,
\tag{10}
\]
so \(K\) is finite dimensional.

For \(m>0\), the matter Virasoro operator on its polynomial factor is
\[
A_m=L_m^V-m^2\frac{\partial}{\partial p_m}
+\sum_{k>m}k p_{k-m}\frac{\partial}{\partial p_k}.
\tag{11}
\]
Indeed \(f_0=(a,f)=1\), while the background term contributes \(-(m+1)e_m\); their sum is \(-m e_m=-m^2\partial_{p_m}\). The remaining quadratic terms are \(f_{m-k}e_k\) for \(k>m\). Terms containing a positive \(f\) mode annihilate this subspace.

The relative BRST differential restricts to
\[
Q_K=\sum_{m>0}\theta_m A_m
-\frac12\sum_{m,l>0}(m-l)\theta_m\theta_l
\frac{\partial}{\partial\theta_{m+l}}.
\tag{12}
\]
To check preservation, terms with a negative matter-mode index contain a positive \(c\) mode and annihilate states containing only \(c\) ghosts and the occupied \(c_1\). The same observation leaves precisely the displayed positive-index ghost terms. There is no \(c_0\) term at total weight zero, and the relative condition removes \(b_0\).

Give every \(p_m,\theta_m\) polynomial degree one. The degree-zero part of (12) is
\[
Q_{K,0}=-\sum_{m>0}m^2\theta_m\frac{\partial}{\partial p_m}.
\tag{13}
\]
All remaining terms raise polynomial degree by one. This is a bounded filtration by (10). Each polynomial de Rham factor in (13) contracts to its constant; the contraction replaces \(\theta_m\) by \(-p_m/m^2\) and divides by the positive total polynomial degree. It preserves the level. Consequently the first page consists only of \(V_n c_1e^a\), in ghost number one, and the spectral sequence collapses.

This also establishes coverage of the full relative cohomology, not only that of a subcomplex. Use the frozen quartet filtration with the light-cone directions interchanged: assign degree \(+1\) to \(f_m,c_m\), and \(-1\) to \(e_m,b_m\). Its leading differential at \(a\) is \(-\sum_{m\ne0}m c_{-m}e_m\), whose restriction is (13). The inclusion of \(K\) induces the identity on the common first-page transverse factor \(V_n c_1e^a\). Both filtrations are bounded at this fixed level; hence the inclusion induces an isomorphism on cohomology.

It follows that every class in \(P\) has a representative
\[
x=c_1X,\qquad
X\in V\otimes\mathbb C[f_{-1},f_{-2},\ldots]e^a,
\qquad L_0^{\rm mat}X=X,\quad L_m^{\rm mat}X=0\ (m>0).
\tag{14}
\]
The last conditions follow by applying (12) to a ghost-one chain, which has no \(\theta\) factor. In field notation \(x=cX\). No positivity of an inner product is used.

## Strict cancellation

For an \(X\) in (14), the null current commutes with every dressing oscillator, so
\[
f(z)X(0)=\frac{X(0)}{z}+\text{a regular series}.
\tag{15}
\]
Since \(c(z)c(0)=z(\partial c)c(0)+O(z^2)\), the constant terms in \(\partial c(z)c(0)\) and \(z^{-1}c(z)c(0)\) cancel. The regular part in (15), multiplied by \(c(z)c(0)\), starts at order \(z\). Therefore
\[
\chi(z)x(0)=O(z),\qquad
\chi_{(r)}x=0\quad(r\ge-1).
\tag{16}
\]
The same holds for \(y\). In particular \(\chi\cdot x=0\) strictly, so take \(u=0\) in (5).

Because \(b_{-1}\chi=-f\) and \(\chi,x\) are odd, the literal formula in Lian–Zuckerman (2.15) becomes, in the indices (3),
\[
N(\chi,x,y)=-\sum_{k\ge1}\frac1k
\left(f_{(-k)}x_{(k-1)}y
+(b_{-1}x)_{(-k)}\chi_{(k-1)}y\right).
\tag{17}
\]
For clarity, the first residue is
\(\operatorname{Res}_z\operatorname{Res}_w z^{-i-1}w^i(-f(z))x(w)y
=-f_{(-i-1)}x_{(i)}y\); setting \(k=i+1\) gives (17). Thus \(x_{(k-1)}y\) has weight \(-k\), and \(f_{(-k)}\) raises weight by \(k\).

The second term in (17) vanishes by (16). At momentum \(2a\), the matter ground weight is zero and all matter excitations have nonnegative weight. The least possible ghost weight at ghost number two is \(-1\), attained only by \(c_0c_1|0\rangle_{\rm gh}\). Hence \(x_{(k-1)}y=0\) for \(k\ge2\), and for some scalar \(\beta(x,y)\),
\[
x_{(0)}y=\beta(x,y)c_0c_1e^{2a},\qquad
N(\chi,x,y)=-\beta(x,y)c_0c_1 f_{-1}e^{2a}.
\tag{18}
\]
The exact endpoint product in the frozen product note gives
\[
\chi\cdot N(\chi,x,y)
=\beta(x,y)(f,f)\Theta_{2a}=0.
\tag{19}
\]
Finally the self-OPE of \(\chi=\partial c-cf\) is regular: there are no ghost self-contractions, and \(f^2=0\). All its modes supercommute, so the odd operator \(D=\chi_{(-1)}\) satisfies \(D^2=0\). For every allowed choice \(Qv=x\cdot y\), equations (5), (18), and (19) give the chain identity
\[
\chi\cdot M(x,y)
=D^2v-\chi\cdot N(\chi,x,y)=0.
\qquad\boxed{\Phi\equiv0.}
\tag{20}
\]
The complete gauge coverage proves this for every pair of classes. Equations (7)–(8) transfer the result to every representative and nullhomotopy in the fixed prescription.

## Scope and check

This is a bounded statement about the literal Lian–Zuckerman ternary residue operation and the scalar (6). It rules out this proposed secondary bilinear form as a source of nondegeneracy or a new rank divisor. It neither constructs a full coherent higher algebra nor excludes other higher operations. In particular, replacing the chosen associator by an arbitrary closed ternary correction is a different prescription.

The author checked the full saved proof: restricted-complex preservation, positive Virasoro coefficients, finite filtration and comparison, complete primary coverage, the standard-mode shift in (17), endpoint ghost-weight cutoff, both choice-independence signs, and the final strict cancellation: **PASS**.

Root completed the sole independent whole-proof and primary-source review of all twenty displays, including both changes in (8), the exact residue-index conversion, the restricted differential and bounded quartet comparison, and the chain-level cancellation: **PASS**. The explicit standard-mode convention resolves the indexing ambiguity raised during development. No mathematical correction remains. The note is frozen; no further operation is claimed.

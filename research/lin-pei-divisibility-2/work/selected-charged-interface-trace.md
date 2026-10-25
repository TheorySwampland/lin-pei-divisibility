# Selected charged interface trace

## Scope

The actual two-block permutation endpoint contains a high charged primary space naturally isomorphic to \(V_n\otimes V_n\). A physical reflection and interchange of its factors give a crossed contraction whose trace is \(d_n=\dim V_n\), rather than \(d_n^2\). Its charged vertex products therefore recover the original selected coefficient through an actual finite collection of states.

The exact mode-trace comparison across the self-orbifold projection retains a commutator correction. At the critical coefficient, the charged vacuum return is \(m d_n\), and the correction contributes exactly the same \(m d_n\). They cancel. This establishes a finite obstruction to this proposed critical commutator argument, while identifying both the selected state contraction and the higher charged sewing data that remain in the comparison. No integral structure on the full VOA or formal character realization is assumed.

## Critical charged block

Let \(V\) be an eligible holomorphic VOA of central charge \(24n\), and choose a prime

\[
m>\max(2n,3).
\tag{1}
\]

Use the actual odd cyclic-permutation base and labels from [the cyclic interface note](cyclic-permutation-code-interface.md):

\[
U=(V^{\otimes m})^{C_m},\qquad
B=U\otimes U,\qquad
q(a,b)=\frac{ab}{m},\qquad
N=2nm.
\tag{2}
\]

The two-block cyclic endpoint \(W=W_+\) has central charge \(24N\) and simple \(B\)-module support

\[
L_+=\{((a,-a),(b,b)):a,b\in\mathbb Z/m\}.
\tag{3}
\]

In particular, it contains the opposite charged simple modules

\[
\mathcal M=U_{1,0}\otimes U_{-1,0},\qquad
\overline{\mathcal M}=U_{-1,0}\otimes U_{1,0}.
\tag{4}
\]

The bar here denotes the contragredient charge, not complex conjugation.

The permutation-twisted module of an \(m\)-cycle has underlying graded vector space \(V\), with a seed state of weight \(s\) acquiring conformal weight

\[
\rho+\frac{s}{m},\qquad
\rho=n\left(m-\frac1m\right).
\tag{5}
\]

This is the actual twisted-module construction of [Barron–Dong–Mason, Theorem 3.9 and its proof](https://arxiv.org/html/math/9803118). For either twist \(a=1\) or \(a=-1\), the integral-weight eigenspace is precisely the charge-zero module: in the label convention (2), its weights are congruent to \(ab/m\), and \(a\) is a unit modulo \(m\). Equation (5) therefore selects

\[
s\equiv n\pmod m.
\tag{6}
\]

Because \(0<n<m\), each factor \(U_{\pm1,0}\) in (4) has no weight below \(nm\), and its weight-\(nm\) space is a copy of \(V_n\). Consequently

\[
\mathcal M_{<N}=\overline{\mathcal M}_{<N}=0,
\qquad
\mathcal M_N\cong V_n\otimes V_n,
\qquad
\dim\mathcal M_N=d_n^2.
\tag{7}
\]

All vectors in these critical spaces are Virasoro-primary, since every positive Virasoro mode lowers weight within the same simple \(B\)-module. If \(d_n=0\), the constructions below are the zero contraction and all displayed selected identities remain valid.

## Crossed selected contraction

Let \(r_0\) be a reflection of the \(m\) physical tensor positions. Its restriction to \(U\) is an involution and transports \(U_{a,b}\) to \(U_{-a,-b}\). Choose a nonzero \(r_0\)-semilinear module isomorphism

\[
f:U_{1,0}\longrightarrow U_{-1,0},\qquad
fY(u,z)=Y(r_0u,z)f.
\tag{8}
\]

Define on the actual module \(\mathcal M\)

\[
J(v\otimes w)=f^{-1}(w)\otimes f(v).
\tag{9}
\]

This is semilinear for the physical base automorphism
\(s(u\otimes v)=r_0v\otimes r_0u\), and \(J^2=1\). Rescaling \(f\) leaves \(J\) unchanged. On (7), identify the second factor with the first using \(f\); then \(J\) is the usual interchange of two copies of \(V_n\). Thus

\[
\operatorname{Tr}_{\mathcal M_N}(J)=d_n.
\tag{10}
\]

Only this actual module isomorphism is used. No extension of \(J\) to an automorphism of the full VOA is required, so no undetermined global lift phase enters (10).

Choose a basis \(x_1,\ldots,x_{d_n^2}\) of \(\mathcal M_N\) and a basis \(y_1,\ldots,y_{d_n^2}\) of \(\overline{\mathcal M}_N\). The actual top OPE pairing defines an invertible matrix \(\Gamma\):

\[
(x_i)_{2N-1}y_j=\Gamma_{ij}\mathbf1.
\tag{11}
\]

Its nondegeneracy follows from the invariant form between contragredient primary spaces. Define the OPE-dual states by

\[
y^i=\sum_j(\Gamma^{-1})_{ji}y_j,
\qquad
(x_i)_{2N-1}y^j=\delta_{ij}\mathbf1.
\tag{12}
\]

For \(0\leq j\leq2N-1\), form the actual base states

\[
v_j=\sum_i(Jx_i)_j y^i\in B_{2N-j-1}.
\tag{13}
\]

Charge addition places these products in \(B\). The tensor \(\sum_iJx_i\otimes y^i\), hence every \(v_j\), is independent of the chosen dual bases. Its top product is exactly

\[
v_{2N-1}=\operatorname{Tr}_{\mathcal M_N}(J)\mathbf1
=d_n\mathbf1.
\tag{14}
\]

This is a product-level realization of the original selected coefficient. The inverse Gram matrix in (12) is part of its definition and cannot be omitted in an arithmetic application.

## Corrected mode trace

For the even-length self-orbifold projection, take

\[
r=1\otimes r_0\quad\text{on }B,
\qquad
D=m\,rP_B\quad\text{on }W,
\qquad
H=L_0-N.
\tag{15}
\]

Here \(P_B\) is the projection to the vacuum \(B\)-sector. The operator \(D\) commutes with \(L_0\) and satisfies \(D\mathbf1=m\mathbf1\), but it kills every nonzero extension sector. For base states one has

\[
DY(b,z)=Y(rb,z)D,\qquad b\in B.
\tag{16}
\]

There is no corresponding intertwining identity for the charged modes used below.

Set

\[
X_i=(Jx_i)_{2N-1},\qquad
Y_i=(y^i)_{-1}.
\tag{17}
\]

These lower and raise conformal weight by \(N\), respectively. Define graded formal traces

\[
\begin{aligned}
\mathcal F(q)&=\sum_i\operatorname{Tr}_W(DX_iY_iq^H),\\
\mathcal E(q)&=\sum_i\operatorname{Tr}_W([D,X_i]Y_iq^H),\\
Z_D(b,q)&=\operatorname{Tr}_W(Do(b)q^H),\\
\mathcal K(q)&=\sum_{j=0}^{2N-1}
\binom{2N-1}{j}Z_D(v_j,q).
\end{aligned}
\tag{18}
\]

Every coefficient is a finite-dimensional trace. No modularity assertion for these insertions is needed. The VOA mode commutator gives

\[
\mathcal K(q)=\sum_i\operatorname{Tr}_W(D[X_i,Y_i]q^H).
\tag{19}
\]

Let \(\mathcal G(q)=\sum_i\operatorname{Tr}_W(DY_iX_iq^H)\). Graded cyclicity, with \(q^HX_i=q^{-N}X_iq^H\), gives

\[
\mathcal E(q)=\mathcal F(q)-q^{-N}\mathcal G(q),
\qquad
\mathcal K(q)=\mathcal F(q)-\mathcal G(q).
\tag{20}
\]

Eliminating \(\mathcal G\) proves the exact corrected recursion

\[
\boxed{(1-q^N)\mathcal F(q)
=\mathcal K(q)-q^N\mathcal E(q).}
\tag{21}
\]

The correction \(\mathcal E\) measures the charged failure of (16). Moving \(D\) past a charged mode without this term would change the identity.

## Critical cancellation

Creation on the vacuum gives \(Y_i\mathbf1=y^i\), and (14) implies

\[
[q^{-N}]\mathcal F=m d_n.
\tag{22}
\]

On the other ordering, \(DY_i\mathbf1=0\), since \(y^i\) is charged. Hence the same selected scalar occurs in the interface correction:

\[
[q^{-N}]\mathcal E=m d_n.
\tag{23}
\]

At the critical weight \(N\), every \(X_i\) annihilates \(B_N\): its output would have charge \(\mathcal M\) and weight zero, which vanishes by (7). Since \(D\) kills the other diagonal sectors in a trace, this proves

\[
[q^0]\mathcal G=0,\qquad
[q^0]\mathcal K=[q^0]\mathcal F.
\tag{24}
\]

Taking the critical coefficient of (21) is therefore exactly

\[
[q^0]\mathcal F-m d_n
=[q^0]\mathcal K-m d_n.
\tag{25}
\]

The selected term cancels with its actual charged-interface correction. This is stronger than observing that the projection has a kernel: the missing coefficient is identified as the original linear \(d_n\) through (10)–(14), and its precise appearance in both sides of the trace calculation is established.

Because \(m\) is a unit at two and three, deleting the correction would falsely manufacture a relation involving the desired selected residue. Equation (25) supplies no such relation, even if all of its Gram data happened to admit an integral realization. This conclusion concerns the stated commutator comparison, not every possible arithmetic use of the states \(v_j\).

## Retained charged sewing

The common critical value in (24) still involves actual higher charged products. Put

\[
C=\overline{\mathcal M}_{2N},\qquad
C'=\mathcal M_{2N}.
\tag{26}
\]

Then \(Y_i:B_N\to C\), \(X_i:C\to B_N\), and finite-dimensional cyclicity gives

\[
[q^0]\mathcal F
=m\sum_i\operatorname{Tr}_{B_N}(rX_iY_i)
=m\sum_i\operatorname{Tr}_C(Y_i rX_i).
\tag{27}
\]

For bases \(c_\alpha\) of \(C\) and \(c'_\beta\) of \(C'\), write the actual invariant pairing as \(\Delta_{\alpha\beta}=(c_\alpha,c'_\beta)\). It is nondegenerate, and (27) becomes

\[
[q^0]\mathcal F
=m\sum_{i,\alpha,\beta}
(\Delta^{-1})_{\beta\alpha}
\bigl(Y_i rX_i c_\alpha,c'_\beta\bigr).
\tag{28}
\]

Both inverse Gram matrices are retained: \(\Gamma^{-1}\) enters \(Y_i\) through (12), and \(\Delta^{-1}\) enters the higher intermediate trace. The fact that \(m\) is an arithmetic unit does not make these pairings unimodular.

The seed grades in this intermediate space are also explicit. In \(C\), the two seed weights have the form \(n+mt_1\) and \(n+mt_2\), with \(t_1,t_2\geq0\), and weight \(2N\) requires

\[
t_1+t_2=N,
\qquad
(n+mt_1)+(n+mt_2)=2n(m^2+1).
\tag{29}
\]

Thus the critical trace in (28) uses much higher seed data than the selected \(V_n\) block. Formula (28) is a trace of a composition through this charged space, not an ordinary twined character of the charged module.

Indeed, the alternating reflection \(r\) sends every nonzero label of \(L_+\) to \(L_-\), and \(L_+\cap L_-=0\). No nonzero charged simple \(B\)-module in \(W_+\) therefore has an \(r\)-semilinear endomorphism. The actual isomorphism \(I:W_+\to W_-\), with \(I|_B=r\), transports that module to the other extension instead. If \(D_-=m rP_B\) is defined there, then

\[
ID I^{-1}=D_-.
\tag{30}
\]

Transporting the states, their dual pairings and (18) along \(I\) transports all three terms of (21), including \(\mathcal E\). The self-orbifold isomorphism consequently provides the same corrected identity in the other extension; it does not supply a second equation omitting the charged return.

## Record

The new actual data are the critical charged block (7), the reflection-induced crossed contraction with trace \(d_n\), and the finite charged products (13)–(14). The exact recursion (21) shows that the selected vacuum return cancels its interface correction at the critical coefficient. Formula (28) records the remaining higher-product trace with both Gram normalizations. A further arithmetic argument would need new control of this retained data or a different selected comparison. The scoped calculation supplies no new divisibility conclusion.

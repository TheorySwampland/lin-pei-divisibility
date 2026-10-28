# Integral node source and the marked relative cycle

An actual finite integral complex now carries the complete critical trace class, without a perfect pairing or flat Zhu reduction. Its map to the grade-two discriminant complex is given by the full descendant-corrected OPE formula. The cancellation from the unbounded critical Gram conductor to the bounded trace-state denominator is represented by a literal integral relative cycle.

The full derived mode-transition extension of this source retains the holomorphic hypothesis: its generic fiber is acyclic precisely when the other simple-module channels are absent at the retained grade. It does not provide an integral nullhomotopy of the marked class or force its secondary quadratic value to vanish. A comparison with geometric derived nodal or elliptic coinvariants over the original arithmetic ring remains necessary.

## Integral coefficient

Use the [character-preserving arithmetic representative](arithmetic-finite-presentation.md) and [global conformal seed](conformal-dvr-seed.md). Localize at a prime over two or three, obtaining a DVR \(R\), fraction field \(K\), uniformizer \(\pi\), and a conformal seed \(S\) with finite free grades. It contains \(\mathbf1,\omega\), is closed under all modes and divided \(L_{\pm1}\), and has integral normalized invariant form \(B\).

The [full coordinate-action construction](integral-coordinate-action.md) additionally makes the seed stable under the formal coordinate group over \(R\). This supplies an integral state sheaf on a smooth relative curve. It does not assert an integral geometric sewing trivialization, good reduction, or perfectness.

Put
\[
P=S_n,\qquad D=\operatorname{rank}_R P,\qquad
E=\operatorname{End}_R(P),\qquad M=S_2.
\]
Assume \(D>0\); the original target is automatic when \(D=0\). Write
\[
\beta:M\longrightarrow M^*,\qquad \beta(a)=B(a,-).
\]
The generic pairing is nondegenerate, so \(\beta\) is injective. Under \(M^*\simeq S_2^\#\), its cokernel is the original discriminant module \(\mathfrak D_2=S_2^\#/S_2\).

## A finite complex of actual mode paths

Consider the homological two-term complex
\[
F_n=\left[P\otimes_RP\xrightarrow{\ \mu\ }E\right],
\]
in degrees one and zero, where
\[
\mu(u\otimes v)(x)=uB(v,x).
\tag{1}
\]
This is actual vacuum factorization: creation by \(u_{-1}\), followed by the corrected adjoint annihilation for \(v\), gives (1). The full mode formula is recorded in [mode-morita-trace.md](mode-morita-trace.md#the-actual-vacuum-path).

If \(G_n\) is the Gram matrix of \(P\), then
\[
\operatorname{im}\mu=\operatorname{Mat}_D(R)G_n=:\mathcal J_n.
\]
Thus \(\mu\) is injective, and
\[
H_1(F_n)=0,\qquad
H_0(F_n)=E/\mathcal J_n
\simeq P\otimes_R\bigl(P^*/B(P,-)\bigr).
\tag{2}
\]
The complex is finite perfect and generically acyclic. Its marked class is
\[
\iota_n=[I_P]\in H_0(F_n).
\]
Its exact order exponent is the original critical conductor
\[
\delta_n=\min\{s\ge0:\pi^sG_n^{-1}\in\operatorname{Mat}_D(R)\}.
\tag{3}
\]
Every relation in (3) has an actual vacuum-path witness with coefficient matrix \(\pi^sG_n^{-1}\).

The target discriminant complex is
\[
F_2=\left[M\xrightarrow{\ \beta\ }M^*\right]
\tag{4}
\]
in the same degrees.

## The complete OPE chain map

Define the degree-zero map
\[
f_0:E\longrightarrow M^*,\qquad
f_0(X)(a)=\operatorname{Tr}_P(Xa_1).
\tag{5}
\]
It is integral: \(a\in M\) has \(a_1P\subset P\), and the trace of an \(R\)-endomorphism belongs to \(R\).

In degree one, use the actual state operation
\[
f_1(u\otimes v)
=(-1)^n\sum_{j,k\ge0}(-1)^j
\bigl(L_1^{[k]}u\bigr)_{2n-j-k-3}
L_1^{[j]}v.
\tag{6}
\]
All inputs lie in the original seed. Mode closure and divided-\(L_1\) stability therefore put every summand in \(M\). Skew symmetry and invariant adjunction give
\[
B(f_1(u\otimes v),a)=B(a_1u,v)
=\operatorname{Tr}_P\bigl(\mu(u\otimes v)a_1\bigr).
\]
Consequently,
\[
\boxed{\beta f_1=f_0\mu.}
\tag{7}
\]
Equations (5) and (6) form a literal integral chain map
\[
f:F_n\longrightarrow F_2.
\]

Over \(K\), write \(\Phi(X)=\beta_K^{-1}f_0(X)\). The complete critical trace identity is
\[
\Phi(I_P)=\tau_n=\frac D{12}\omega.
\tag{8}
\]
Thus the chain map sends the marked identity to exactly
\[
f_* \iota_n=t_n=[\tau_n]\in\mathfrak D_2.
\tag{9}
\]
No individual coevaluation has been declared integral, and no descendant term has been removed.

## A literal relative cycle for the conductor cancellation

The [conformal saturation argument](discriminant-trace.md#exact-cancellation-on-the-distinguished-cyclic-source) proves
\[
S_2\cap K\omega=R\omega.
\]
Hence
\[
\operatorname{Ann}_R(t_n)
=\{a\in R:aD/12\in R\}
=\pi^rR,
\qquad
r=\max\{0,v_\pi(12)-v_\pi(D)\}.
\tag{10}
\]
In particular \(r\le\delta_n\). Set \(m=\pi^r\), so \(m\tau_n\in M\).

Form the homological mapping cone
\[
C(f)=\operatorname{Cone}(f).
\]
Its relevant terms and differentials are
\[
C(f)_2=P\otimes_RP,\qquad
C(f)_1=M\oplus E,\qquad
C(f)_0=M^*,
\]
\[
d_2(z)=\bigl(f_1(z),-\mu(z)\bigr),\qquad
d_1(y,X)=\beta(y)+f_0(X).
\tag{11}
\]
Equation (7) verifies \(d_1d_2=0\).

There is an explicit integral cycle
\[
\boxed{z_m=(-m\tau_n,mI_P)\in C(f)_1.}
\tag{12}
\]
Indeed,
\[
d_1z_m=-\beta(m\tau_n)+mf_0(I_P)=0.
\]
Since both source and target have zero first homology, the cone exact sequence identifies
\[
H_1(C(f))
\simeq\ker\bigl(H_0(F_n)\to H_0(F_2)\bigr).
\tag{13}
\]
Under this identification, \(z_m\) maps to \(m\iota_n\). Therefore its exact order on the marked cyclic submodule is
\[
\boxed{\operatorname{Ann}_R([z_m])=\pi^{\delta_n-r}R.}
\tag{14}
\]
When \(\delta_n=r\), this says that \(z_m\) is already a boundary.

More explicitly, if \(\pi^sI_P=\mu(w_s)\) for an actual integral path sum \(w_s\), equation (7) and injectivity of \(\beta\) give
\[
f_1(w_s)=\pi^s\tau_n.
\]
Thus
\[
d_2(-w_s)=(-\pi^s\tau_n,\pi^sI_P)
=\pi^{s-r}z_m.
\tag{15}
\]
The least such \(s\) is \(\delta_n\).

This realizes the known cancellation of the critical discriminant down to the bounded trace-state class as a finite integral derived cycle. It does not produce \(nt_n=0\): the cycle \(z_m\) witnesses the already established scalar \(m\), whose valuation is fixed by (10).

## Secondary pairing on the marked source

The target complex (4) has the standard discriminant linking pairing
\[
\ell_2(\bar a,\bar b)=B(a,b)\bmod R,
\qquad a,b\in M^\#.
\]
Pulling it back along the actual chain map gives
\[
\ell_n([X],[Y])
=B(\Phi(X),\Phi(Y))\bmod R.
\tag{16}
\]
This is well defined on \(E/\mathcal J_n\): changing \(X\) by \(\mu(z)\) changes \(\Phi(X)\) by the integral state \(f_1(z)\), which pairs integrally with \(\Phi(Y)\in M^\#\).

If
\[
\mathcal G_n(X)=o(\Phi(X))|_{V_n},
\]
then the trace-state definition rewrites (16) as the complete finite mode expression
\[
\ell_n([X],[Y])
=\operatorname{Tr}_{V_n}\bigl(X\mathcal G_n(Y)\bigr)\bmod R.
\tag{17}
\]
For the marked identity,
\[
\ell_n(\iota_n,\iota_n)
=B(\tau_n,\tau_n)
=\frac{nD^2}{12}\bmod R.
\tag{18}
\]

Use the even conformal shrink from [discriminant-quadratic.md](discriminant-quadratic.md) when a quadratic refinement is desired. This preserves the vacuum and conformal vector. It also preserves the full coordinate action: the Virasoro subspace is coordinate-stable, so a shrink of the form \((S\cap\operatorname{Vir}_K)+2S\) remains coordinate-stable. The quadratic linking form then pulls back to
\[
q_n([X])=\frac12B(\Phi(X),\Phi(X))\bmod R,
\]
and
\[
\boxed{
nq_n(\iota_n)=\frac{n^2D^2}{24}\bmod R.
}
\tag{19}
\]
At the primes over two and three, vanishing of (19) is exactly the local Lin–Pei target. At two, if \(a=v_2(n)\), \(b=v_2(D)\), the condition is \(2(a+b)\ge3\), equivalently \(a+b\ge2\). At three it is \(2(a+b)\ge1\), equivalently \(a+b\ge1\).

Equations (16)–(19) are actual secondary evaluations of the finite source; they are not ordinary Euler traces. The complexes in (11) are generically acyclic, so every integral endomorphism has ordinary supertrace zero. This does not force their discriminant linking or quadratic values to vanish.

## An inserted state and its complete trace

The same carrier applies to a supplied actual weight-two state \(b\in M^\#\), even when \(b\notin M\). Define
\[
\chi_b:H_0(F_n)\longrightarrow K/R,\qquad
\chi_b([X])=\operatorname{Tr}_{V_n}(Xb_1)\bmod R.
\tag{20}
\]
This is well defined. If \(X=\mu(z)\), the complete trace formula gives
\[
\operatorname{Tr}(Xb_1)=B(f_1(z),b)\in R.
\]
The marked evaluation is exactly
\[
\boxed{
\chi_b(\iota_n)=B(\tau_n,b)\bmod R
=\ell_2(t_n,[b]).
}
\tag{21}
\]
In particular, the denominator of this complete trace residue is annihilated by \(\pi^r\), with \(r\) from (10), regardless of the original critical conductor \(\delta_n\).

This gives a direct interface for an actual fused state in a permutation construction or a geometric tail. Its membership in \(M^\#\) must be established with the original normalization. Once that is done, trace integrality is the orthogonality condition \(\ell_2(t_n,[b])=0\); state integrality \(b\in M\) is sufficient but not necessary. The mode source provides this exact criterion, not the missing orthogonality.

For a general actual \(b\in M_K\), one must retain the failure of closedness. Evaluation defines a degree-zero cochain
\[
e_b:M^*\longrightarrow K/R,\qquad e_b(\varphi)=\varphi_K(b)\bmod R,
\]
whose coboundary on \(F_2\) is
\[
\psi_b(a)=B(a,b)\bmod R,\qquad a\in M.
\tag{21a}
\]
It descends to \(H_0(F_2)\) exactly when \(b\in M^\#\). On the smaller actual mode source, however, the exact condition is weaker:
\[
\boxed{
e_bf_0\text{ descends to }H_0(F_n)
\quad\Longleftrightarrow\quad
\psi_bf_1=0
\quad\Longleftrightarrow\quad
B(b_1P,P)\subset R
\quad\Longleftrightarrow\quad
b_1P\subset P^\#.
}
\tag{21b}
\]
Indeed, its boundary on \(u\otimes v\) is \(B(b_1u,v)\bmod R\). Thus the finite condition in (21b) can provide a mode-level evaluation even when the state itself has no closed evaluation on the full grade-two discriminant complex. Neither condition forces the evaluation of the marked identity to vanish.

The distinction is necessary in the [actual ternary Jacobi source](ternary-jacobi-source.md). For \(W=V^{\otimes3}\), with the original \(V\) of central charge \(24n\), use the carrier \(F_{3n}(W)\). Its arithmetically normalized fused state \(\widehat v_2\) has
\[
B_W(\omega_i,\widehat v_2)=\frac{8na}{3}
\quad(i=1,2,3),\qquad a=P_V(0).
\tag{21c}
\]
Its coboundary on the three stress vectors is therefore the diagonal triple of residues \(8na/3\bmod R\). The sum pairs integrally with \(\omega_1+\omega_2+\omega_3\), but each separate residue can remain nonzero. Requiring full dual-state membership here would already impose \(3\mid na\). The cochain (21a), or a separately proved mode-level condition (21b), retains this contact instead of assuming it away.

## The full derived node and the holomorphic input

The finite complex \(F_n\) is the physical image of vacuum paths. By itself it is generically acyclic even for nonholomorphic rational VOAs. To retain the absence of other modules, one must keep the full transition bimodules
\[
A=A_0(S),\qquad
U_n=A_{n,0}(S),\qquad
Q_n=A_{0,n}(S).
\]
The [derived node construction](derived-node-bar.md) uses a genuine semifree resolution, rather than a naive bar tensor over a possibly nonflat \(R\)-algebra, and defines
\[
\mathcal D_n
=\operatorname{Cone}
\left(U_n\otimes_A^{\mathbf L}Q_n\longrightarrow E[0]\right).
\tag{22}
\]
Its zeroth homology is still \(E/\mathcal J_n\), and its marked identity still maps to \(t_n\) through the chain map (5)–(7). Higher \(\operatorname{Tor}\) and the kernel of full mode composition remain present.

After scalar extension to characteristic zero, the rational full transition decomposition includes
\[
\bigoplus_{M\in\operatorname{Irr}(V)}\operatorname{End}(M_n).
\]
Physical composition selects the vacuum-module block. Holomorphicity makes this the only block and gives \(A(V_K)=K\), so \((\mathcal D_n)_K\) is acyclic. For a nonholomorphic rational VOA, other nonzero \(M_n\) remain in the first homology of the cone. Thus the full construction uses holomorphicity at an identifiable point; the physical finite complex alone does not.

The companion note also gives the actual conformal bar boundary
\[
d\bigl(u[\omega]q\bigr)
=(\omega_nu)\otimes q-u\otimes(q\omega_n).
\tag{23}
\]
The two energy shifts \(n\) cancel. After physical composition this becomes a commutator with \(L_0\), not multiplication by \(n\) on the marked class. Consequently the obvious conformal bar homotopy does not prove the vanishing in (19).

## A finite holomorphic circle relation on the same carrier

The [holomorphic source construction](holomorphic-trace-source.md) supplies a further actual relation, using \(A_0(V_K)=K\) before any passage to the generic physical image. It gives a finite original-state witness
\[
\alpha\omega=\sum_i u_i\circ v_i,\qquad
0\ne\alpha\in R,\qquad u_i,v_i\in S.
\]
For a homogeneous \(u_i\), write \(U_{i,s}=(u_i)_{\operatorname{wt}(u_i)-1-s}\), so \(U_{i,s}\) raises energy by \(s\); define \(V_{i,s}\) similarly. The source constructs integral chain maps \(g_{i,s}:F_{m-s}\to F_m\), with
\[
g_{i,s}^0(X)=U_{i,s}XV_{i,-s}-V_{i,s}XU_{i,-s}.
\]
Their degree-one maps retain the complete invariant adjoints. The resulting relation is
\[
\alpha m\,\iota_m
=\sum_i\sum_{s=1}^m s\,(g_{i,s})_*\iota_{m-s}.
\tag{23a}
\]
It uses only the original grades through \(m\), together with the finitely many actual fields of the chosen primitive.

After applying the trace-state chain map at the critical grade, the lower-grade transport has an additional integral chain map \(\Delta_{i,s}\). If \(r=n-s\), its degree-zero part is
\[
\Delta_{i,s}^0(X)(a)
=\operatorname{Tr}_{P_r}X
\left(
V_{i,-s}[a_1,U_{i,s}]
-U_{i,-s}[a_1,V_{i,s}]
\right).
\tag{23b}
\]
With \(K_{i,s}=V_{i,-s}U_{i,s}-U_{i,-s}V_{i,s}\), and \(h_{i,s}^0(X)=XK_{i,s}\), the complete marked relation is
\[
\alpha n\,t_n
=\sum_{i,s}s\left(
(f_{n-s}h_{i,s})_*\iota_{n-s}
+(\Delta_{i,s})_*\iota_{n-s}
\right).
\tag{23c}
\]
The degree-one component of \(\Delta\) is the full difference of the actual OPE maps (6), as written in the source note. In particular, the Ward correction restores the shift from lower energy \(n-s\) to the original energy \(n\); dropping it would change the selected observation.

This is a finite integral holomorphic source relation available to a geometric comparison. The possibly nonunit scalar \(\alpha\), all the original coevaluations, and (23b) must remain. Its existence does not authorize cancellation of \(\alpha\) in the torsion class \(t_n\). Evaluating (23c) against a nonclosed cochain from (21a) also requires its displayed coboundary, rather than an unproved linking functional.

## Geometric comparison and the arithmetic boundary

The full coordinate action now removes a genuine obstacle to defining integral state data on curves. It does not by itself identify (22) with geometric derived nodal coinvariants. [Nafcha, arXiv:2606.13986v1, Theorem 1.1 and §1.1](https://arxiv.org/html/2606.13986v1) identifies zeroth homology of its characteristic-zero derived chiral Zhu objects with ordinary Zhu and mode-transition objects. It neither proves formality of the full derived chiral Zhu algebra nor constructs mixed-characteristic gluing for this \(R\)-model. [Griffin, arXiv:2609.38376v1, §9.2](https://arxiv.org/html/2609.38376v1) retains strong transition identities in its smoothing hypotheses; those cannot be inserted here because their physical integral identity already has the conductor obstruction.

In particular, a torsionfree rank-one image of actual coinvariants under a generic sewing functional need not be a free integral line. If an actual finite-jet presentation yields such an image
\[
I\subset K[q]/(q^{N+1}),
\]
its coefficient filtration is
\[
L_r=\{[q^r]f:f\in I\cap q^rK[q]/(q^{N+1})\}\subset K.
\tag{24}
\]
These are fractional \(R\)-ideals, with \(L_r\subseteq L_{r+1}\) because \(qI\subseteq I\). An integral logarithmic connection with integral regular part acts on the \(r\)-th associated graded by \(r\) plus its residue. This scalar action preserves every fractional ideal \(L_r\), so it supplies no bound on its denominator by itself. No ordinary or Hasse derivative in the smoothing parameter is being assumed.

This branch has constructed the actual finite source (1)–(15), not the missing global coinvariant ideal in (24). A useful next comparison must send this original marked cycle to the geometric nodal or elliptic source and retain the quadratic functional (19), or the inserted pairing (21). To prove Lin–Pei it must then produce an integral holomorphic relation making the selected value zero. Generic acyclicity, a logarithmic connection, or an ordinary Euler trace alone does not furnish that relation.

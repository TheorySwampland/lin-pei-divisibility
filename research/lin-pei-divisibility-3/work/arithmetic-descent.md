# Arithmetic descent and unavoidable Zhu torsion

The selected genus-three moment does not presently follow from arithmetic descent. There is, however, a concrete obstruction to the most natural good-reduction replacement: **some actual target VOAs have no potentially graded-simple reduction with integral divided coordinate action at either relevant prime. Their integral Zhu algebra necessarily has arbitrarily deep torsion in the conformal-vector class.** This is stronger than the previously recorded obstruction to a perfect critical pairing.

The companion [arithmetic specialization note](arithmetic-finite-presentation.md) develops a positive characteristic-zero reduction: finite OPE data and finite \(C_2\) and Zhu witnesses allow replacement by a number-field-defined eligible VOA with the same entire character. That reduction does not produce a model at two or three. The theorem below explains a specific obstruction to extending its Zhu normalization to those primes.

These are new author derivations, not an independent audit of the existing [critical-order result](critical-order.md). That result's actual permutation-orbifold family and its current-level calculation are used as established input.

## Integral coordinate model

Let \(R\) be a characteristic-zero DVR with fraction field \(K\), uniformizer \(\pi\), and residue characteristic \(p\). Let \(V_K\) have a strongly rational holomorphic complex extension. An integral coordinate model means a graded vertex subalgebra

\[
S=\bigoplus_{r\geq0}S_r\subset V_K,
\qquad S_0=R\mathbf1,
\qquad S\otimes_R K=V_K,
\]

whose grades are finite free, which contains \(\omega\), and which is stable under \(L_{-1}^{[a]}=L_{-1}^a/a!\) and \(L_1^{[a]}=L_1^a/a!\). This retains the explicit coordinate premise in the critical-order theorem. No perfectness is assumed.

Let \(B\) be the normalized invariant form, \(B(\mathbf1,\mathbf1)=1\). Its integrality is automatic under these premises. For \(u,v\in S_r\), invariance and the vacuum property give

\[
B(u,v)\mathbf1
=(-1)^r\sum_{j\geq0}(L_1^{[j]}u)_{2r-j-1}v.
\tag{1}
\]

Every term on the right belongs to \(S_0\). Distinct grades are orthogonal over \(K\), hence also over \(R\). The adjoint identity likewise has integral coefficients:

\[
B(u_m v,w)
=(-1)^r\sum_{j\geq0}
B\!\left(v,(L_1^{[j]}u)_{2r-j-m-2}w\right),
\qquad u\in S_r.
\tag{2}
\]

For every \(d\geq1\), put

\[
\mathscr R_d
=\operatorname{rad}\!\left(B:S/\pi^dS\times S/\pi^dS\longrightarrow R/\pi^dR\right).
\tag{3}
\]

Equation (2), together with divided-translation adjunction, makes \(\mathscr R_d\) a homogeneous vertex ideal. Its degree zero is zero, because the vacuum pairing is a unit.

**Simple-reduction consequence.** If \(S/\pi S\) is graded-simple, then \(\mathscr R_1=0\), so every grade pairing is perfect over \(R\). Thus graded-simple good reduction is already stronger than the perfect critical order that the actual current-level family excludes. Passing to a finite ramified extension does not change this implication.

## A primitive radical of rank 744

Use the eligible family from the [critical-order construction](critical-order.md#an-actual-construction-with-arbitrarily-deep-obstruction):

\[
W=V_{E_8}^{\otimes3},\qquad
V^{(m)}=B_m\otimes W,\qquad n=m+1,
\]

where \(B_m\) is the type-zero cyclic permutation orbifold of \(W^{\otimes m}\). Its current Lie algebra is

\[
V^{(m)}_1\cong (E_8)_m^{\oplus3}\oplus(E_8)_1^{\oplus3}.
\tag{4}
\]

Take \(m=p^a\), \(p\in\{2,3\}\), and write \(e=v_\pi(p)\). Suppose

\[
d=e\bigl(a-v_p(60)\bigr)>0.
\tag{5}
\]

Let \(J=S_1\), and set \(\kappa=-B|_{V_1}\). The current Lie bracket preserves \(J\), so its Killing form \(H\) is integral. The intrinsic operator \(\kappa^{-1}H\) has eigenvalue \(60/m\) on a \(744\)-dimensional \(K\)-subspace \(E\subset V_1\). This eigenspace is defined over \(K\), without requiring the chosen lattice to split into simple ideals. Set

\[
M=J\cap E.
\]

The module \(M\) is saturated in \(J\) and has rank \(744\). For \(x\in M\), \(y\in J\),

\[
H(x,y)=\frac{60}{m}\kappa(x,y)\in R,
\qquad
B(M,J)\subseteq\pi^dR.
\tag{6}
\]

Consequently \(M/\pi^dM\) injects into \((\mathscr R_d)_1\). In particular,

\[
\boxed{\dim_{R/\pi R}(\mathscr R_1)_1\geq744.}
\tag{7}
\]

This also transfers to the critical grade. The integral maps

\[
E_n=L_{-1}^{[n-1]}:J\longrightarrow S_n,
\qquad
F_n=L_1^{[n-1]}:S_n\longrightarrow J
\]

satisfy \(F_nE_n=nI\), \(E_n^\dagger=F_n\). Since \(p\nmid n=m+1\), the image \(E_nM\) is a saturated rank-\(744\) submodule of \(S_n\), and

\[
B(E_nM,S_n)\subseteq\pi^dR.
\tag{8}
\]

Choosing a basis of \(S_n\) beginning with one of \(E_nM\), the first \(744\) rows of its Gram matrix are divisible by \(\pi^d\). Hence

\[
\boxed{
\dim_{R/\pi R}(\mathscr R_1)_n\geq744,
\qquad
v_\pi(\det B|_{S_n})\geq744d.
}
\tag{9}
\]

The determinant valuation is independent of the chosen \(R\)-basis. This proves an unbounded discriminant obstruction and a definite residual ideal, rather than only an unbounded largest inverse-Gram denominator.

The argument only uses \(d=-v_\pi(60/m)>0\) and \(p\nmid m+1\). Thus \(m=2^a3^b\), \(a>2\), \(b>1\), gives the obstruction at both primes for a single eligible VOA.

## Integral top-space identity

The following elementary identity is useful because it works at two as well as at three. Define the ordinary Zhu relation module by the integral formulas

\[
O(S)=\operatorname{span}_R\{u\circ v\},\qquad
u\circ v=\sum_{i=0}^{r}\binom ri u_{i-2}v,
\qquad u\in S_r.
\tag{10}
\]

For a homogeneous state \(a\), write \(o(a)=a_{\operatorname{wt}(a)-1}\), extended linearly to inhomogeneous states. If \(N\) is any lower-bounded graded \(S\)-module and \(N_h\) is its lowest nonzero grade, then

\[
o(O(S))N_h=0.
\tag{11}
\]

Here \(N\) may be a module over \(R/\pi^dR\); no division by a residue characteristic is involved. To check (11), let \(u,v\) have weights \(r,s\), and apply the iterate identity to

\[
\sum_{i=0}^{r}\binom ri(u_{i-2}v)_{r+s-i}x,
\qquad x\in N_h.
\]

The terms with a rightmost \(v_{r+s-i+j}\) vanish because they lower the grade. In the remaining terms, the rightmost \(u_j\) vanishes for \(j\geq r\). For \(0\leq j<r\), the coefficient is, up to a sign independent of \(i\),

\[
\sum_{i=0}^{r}(-1)^i\binom ri\binom{i-2}{j}=0.
\tag{12}
\]

This is the \(r\)-th finite difference of a polynomial of degree \(j<r\), an identity over the integers. The case \(r=0\) is the vacuum relation and is immediate. Thus the top-space annihilation statement survives reduction at both primes even if one does not invoke a general characteristic-two Zhu theory.

## Unbounded conformal Zhu torsion

Let \(A_R=S/O(S)\), using the usual Zhu product when desired. Base change to \(K\) commutes with the defining relation module. Holomorphicity gives

\[
A_R\otimes_RK=A(V_K)=K,
\qquad [\omega]\otimes1=0.
\tag{13}
\]

Therefore \([\omega]\) is an \(R\)-torsion class. For the family above, its annihilator is constrained in the opposite direction:

\[
\boxed{
t[\omega]=0\text{ in }A_R
\quad\Longrightarrow\quad
t\in\pi^dR.
}
\tag{14}
\]

Indeed, \(\mathscr R_d\) from (3) is a module whose degree-zero part vanishes. Its degree-one part contains the free rank-\(744\) module \(M/\pi^dM\), and every negative-degree mode kills that part. Equation (11) shows that \(o(O(S))\) acts as zero there. Meanwhile

\[
o(\omega)=L_0=I\quad\text{on }(\mathscr R_d)_1.
\]

If \(t\omega\in O(S)\), then \(t\) annihilates \(M/\pi^dM\). Since this is a nonzero free \(R/\pi^dR\)-module, \(t\in\pi^dR\). This proves (14).

Thus \(A_R\) is not flat over \(R\), and the cyclic submodule generated by \([\omega]\) has torsion exponent at least \(d\). The obstruction is intrinsic to every integral coordinate model of these VOAs, persists under finite ramified extension with the displayed factor \(e\), and is unbounded in \(a\).

The same input family satisfies \(24\mid\dim V^{(m)}_{m+1}\), because its character has a factor \(j\). Consequently this Zhu torsion cannot itself be identified with a Lin–Pei defect. A universal argument requiring flat Zhu reduction or \([\omega]=0\) integrally would reject actual VOAs whose selected genus-three moment is integral.

## Rigidity and descent boundary

Effective descent is available once a model and genuine descent datum have been constructed. Carnahan's [final 2019 paper, Proposition 2.23 and Theorem 2.8](https://sigma-journal.com/2019/030/sigma19-030.pdf) proves faithfully flat descent for VOAs and for nonsingular bilinear forms. Mader–Gannon–Pianzola's [arXiv:2511.02251v1, Theorem 4.1](https://arxiv.org/html/2511.02251v1#S4.SS3) classifies forms of an already specified vertex algebra by faithfully flat cohomology. Neither statement supplies good integral reduction at a prescribed prime.

General strongly rational deformation rigidity is still presented as a conjecture in Linshaw–Qi's [arXiv:2601.12017v1, Introduction](https://arxiv.org/html/2601.12017v1#S1). Their Theorem 4.1 proves infinitesimal rigidity for simple affine VOAs at positive integral level. Even that proved rigidity cannot force the good reduction considered here: the same current/Killing argument for \(L_{p^a}(E_8)\) gives a primitive rank-\(248\) residual radical when \(a>v_p(60)\). This affine observation concerns rigidity versus reduction, not a new family test of Lin–Pei.

Ramified Galois invariance also must not be confused with a descent datum. For instance, with \(R=\mathbb Z_2\), \(R'=R[\sqrt2]\), the lattice \(\sqrt2R'\subset\mathbb Q_2(\sqrt2)\) is stable under the field Galois group, but its intersection with \(\mathbb Q_2\) is \(2R\), whose scalar extension is \(2R'\ne\sqrt2R'\). The ramified ring extension is not a Galois torsor. Genuine faithfully flat descent requires compatibility over \(R'\otimes_RR'\), not just the field automorphisms.

## Consequence for the selected moment

The existing geometric identity is

\[
\mathcal I_n(V)=\frac{n^2\mathcal B_V^3}{144},
\qquad \mathcal B_V\in\mathbb Z.
\]

Therefore arithmetic rationality already holds, and every prime other than two and three is irrelevant. The characteristic-zero specialization theorem can eliminate transcendental field-of-definition issues without improving the remaining valuations. At the necessary primes, equations (7), (9), and (14) show why ordinary simple or flat-Zhu reduction is unavailable as a universal shortcut.

A successful arithmetic argument must tolerate the nonzero residual ideal and conformal Zhu torsion while controlling the complete selected scalar. The results here provide exact unavoidable torsion data for such a comparison; they do not establish its cancellation in the genus-three moment.

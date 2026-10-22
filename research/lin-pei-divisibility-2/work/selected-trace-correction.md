# The selected Ward correction

Status: an explicit integral Ward deformation now cancels the lift variation of the ordinary circle presentation. Its divided trace cancels the desired critical value as well, so it does not prove Lin–Pei. A heat-equation refinement retains unbounded off-critical Euler torsion; the local Tate kernels and fixed lower Fourier data leave a scalar ambiguity with the full target denominator. The construction identifies the remaining requirement as an additional integral cochain or scalar normalization attached to the actual OPE presentation. Finite energy compression and a saturated finite operator tower supply no such additional class.

The [entry](../ENTRY.md) was reread in full. The preceding [balanced-mode identity](selected-kdv-cycle.md) and [secondary-trace ambiguity](zhu-secondary-trace.md) are accepted inputs. This note derives the new Ward correction directly from actual singular OPE products. It uses graded mode-closed DVR models with finite free grades, and does not assume unitarity, a perfect invariant pairing, or cofinite reduction.

## A finite lower-grade Ward identity

Let \(A\) be the coefficient DVR, with fraction field \(F\), and let \(M=\bigoplus_{r\geq0}M_r\) be an allowed integral model. For a state \(v\), put

\[
t_r(v)=\operatorname{Tr}_{M_r}o(v).
\tag{1}
\]

The zero mode of an inhomogeneous state means the sum of the zero modes of its homogeneous components. Take homogeneous \(a,b\), of weights \(h,k\), and write

\[
A_s=a_{h-1-s},\qquad B_s=b_{k-1-s}.
\tag{2}
\]

The index \(s\) denotes the energy shift, so \(A_s\) and \(B_s\) raise the grading by \(s\). Define the finite OPE state

\[
C_s(a,b)=
\sum_{j\geq0}
\left[
\binom{h-1-s}{j}+\binom{h-1+s}{j}
\right]a_jb.
\tag{3}
\]

Negative upper entries use the usual integer-valued binomial coefficient. Every \(C_s(a,b)\) belongs to \(M\). The commutator formula gives

\[
o(C_s(a,b))
=[A_s,B_{-s}]+[A_{-s},B_s].
\tag{4}
\]

**Ward identity.** For every \(m\geq0\),

\[
\boxed{
t_m(a\circ b)=
-\sum_{s=1}^{m}s
\sum_{r=1}^{\lfloor m/s\rfloor}
t_{m-rs}(C_s(a,b)).
}
\tag{5}
\]

This is a finite, integral identity using only grades strictly below \(m\). The states in (3) are the actual singular products, including the non-Virasoro products when \(a,b\) are non-Virasoro fields.

**Proof.** Set

\[
x_m=\operatorname{Tr}_{M_m}(A_sB_{-s}),\qquad
y_m=\operatorname{Tr}_{M_m}(B_sA_{-s}),
\]

with both traces zero for \(m<s\). Cyclicity for maps between the two finite free grades gives

\[
\begin{aligned}
\operatorname{Tr}_{M_\ell}[A_s,B_{-s}]
&=x_\ell-x_{\ell+s},\\
\operatorname{Tr}_{M_\ell}[A_{-s},B_s]
&=y_{\ell+s}-y_\ell.
\end{aligned}
\]

Telescoping from the lower grading bound yields

\[
x_m-y_m
=-\sum_{r=1}^{\lfloor m/s\rfloor}
t_{m-rs}(C_s(a,b)).
\]

The established circle identity is

\[
o(a\circ b)=
\sum_{s\geq1}s(A_sB_{-s}-B_sA_{-s}).
\]

Taking its grade-\(m\) trace proves (5). ∎

## An integral Tate kernel

Let \(C_1\) be the ordinary circle presentation module, with

\[
d(a\otimes b)=a\circ b.
\tag{6}
\]

No identification of this presentation with the complete native integral Zhu algebra is assumed. Define \(A\)-linear maps

\[
c_\ell(a,b)=\sum_{s\mid\ell}sC_s(a,b)
\quad(\ell\geq1)
\tag{7}
\]

and the formal deformation

\[
\boxed{
d_q=d+\sum_{\ell\geq1}q^\ell c_\ell:
C_1\longrightarrow M[[q]].
}
\tag{8}
\]

Each coefficient is an integral state, and each requested coefficient uses finitely many singular products. Define the unshifted graded trace

\[
\mathcal T(v)=\sum_{m\geq0}t_m(v)q^m.
\]

Extend it \(A[[q]]\)-linearly to \(M[[q]]\). Equation (5) says exactly

\[
\boxed{\mathcal T(d_qc)=0\qquad(c\in C_1).}
\tag{9}
\]

The same construction has a geometric kernel. Put

\[
\mathcal P(x,q)=
\frac{x}{(x-1)^2}
+\sum_{s\geq1}\frac{s q^s}{1-q^s}(x^s+x^{-s}).
\tag{10}
\]

Then

\[
d_q(a,b)=
\operatorname{Res}_{z}
(1+z)^{h-1}\mathcal P(1+z,q)Y(a,z)b\,dz.
\tag{11}
\]

The \(q^0\) term in (11) is the usual circle product. Expanding \((1+z)^{\pm s}\) gives (3), (7), and (8), so the integral assertion needs no analytic convergence or coordinate-change theorem.

The kernel is the multiplicative Tate expansion of the shifted Weierstrass function; its normalization agrees with [van Ekeren–Heluani, §4, equations (4.3) and (4.9)](https://arxiv.org/html/1804.00020v1#S4). Over the complex numbers it can also be written as

\[
\mathcal P(x,q)=
\sum_{j\in\mathbb Z}\frac{q^j x}{(1-q^j x)^2},
\]

on its domain of convergence. Reindexing shows its \(q\)-periodicity in \(x\). This identifies the correction as an elliptic Ward correction, rather than an arbitrarily chosen trace subtraction.

The distinction between the two coordinate systems is arithmetically visible. With \(x=e^u\),

\[
\begin{aligned}
\mathcal P(e^u,q)
&=u^{-2}-\frac{E_2(q)}{12}+O(u^2),\\
-\frac{E_2(q)}{12}
&=-\frac1{12}+2\sum_{\ell\geq1}\sigma_1(\ell)q^\ell.
\end{aligned}
\tag{12}
\]

The first identity follows by expanding \(e^u/(e^u-1)^2=u^{-2}-1/12+O(u^2)\) and taking the constant term of the positive-\(q\) part of (10). Thus the positive-\(q\) correction is integral in the multiplicative coordinate, while the additive constant retains the denominator twelve. The coordinate substitution \(x=e^u\) itself is not an integral change of formal coordinate at two or three; an integral operator conclusion cannot be inferred merely by rewriting (11) in additive coordinates.

## The correction of a divided boundary

For a selected grade \(m\), the Ward cochain is

\[
W_m(c)=
\sum_{\ell=1}^{m}t_{m-\ell}(c_\ell(c))
\in A.
\tag{13}
\]

It is explicitly a finite sum of lower-grade singular-OPE traces. Equation (9) gives the exact identity

\[
\boxed{W_m=-t_m\circ d.}
\tag{14}
\]

Suppose \(dc=Dv\), with \(D\in A\) nonzero. The Ward-corrected expression

\[
\Psi_{D,m}(c)=
\frac{t_m(v)}{12}
+\frac{W_m(c)}{12D}
\pmod A
\tag{15}
\]

is unchanged when the same reduced chain is lifted as \(c+Db\). Indeed, its two changes are \(t_m(db)/12\) and \(-t_m(db)/12\). This constructs a correction of the lift variation in the preceding [Bockstein calculation](zhu-secondary-trace.md#the-bockstein-ambiguity).

But (14) also proves

\[
\boxed{\Psi_{D,m}(c)=0}
\tag{16}
\]

as an equality before reduction modulo \(A\). If \(v=\omega\) and \(m=n\), its second term is exactly

\[
\frac{W_n(c)}{12D}
=-\frac{n\dim V_n}{12}.
\tag{17}
\]

Therefore the corrected phase does not retain the phase we need to prove zero. Recovering the original phase from (15) would require the separate integrality of its Ward counterterm, and (17) makes that requirement precisely the target assertion. The integral coefficient statement in (8) does not supply the divisibility by \(12D\).

Holomorphy is used here exactly where it is available: after passing to \(F\), it supplies a finite primitive of \(\omega\), up to relations whose physical zero modes vanish. Clearing that primitive gives a nonzero \(D\). Neither generic holomorphy nor (9) makes the cleared primitive or its Ward cochain divisible by the additional factor twelve.

There is a useful classification of linear corrections. If an \(A\)-linear cochain \(\kappa:C_1\to F\) is to make

\[
\frac{t_m(v)}{12}+\frac{\kappa(c)}{D}\pmod A
\tag{18}
\]

invariant under every change \(c\mapsto c+Db\), it must satisfy

\[
\kappa(b)+\frac{t_m(db)}{12}\in A
\quad\text{for every }b.
\]

Hence every such correction is uniquely of the form

\[
\boxed{\kappa=\frac{W_m}{12}+f,\qquad
f:C_1\longrightarrow A.}
\tag{19}
\]

Its corrected value is \(f(c)/D\pmod A\). Independence under a change of primitive by an actual cycle additionally requires

\[
f(\ker d)\subseteq DA.
\tag{20}
\]

Thus any nontrivial corrected linking construction must supply the extra integral cochain \(f\). The explicit Ward part has now been constructed, and contributes zero to the corrected value. Formula (19) does not construct \(f\), or identify its value with the original critical trace.

## The native divided-translation relation

The complete native integral Zhu presentation can contain relations beyond ordinary circles. In particular, if divided translations are part of the integral model, put

\[
r_k(a)=T^{(k)}a-\binom{-h}{k}a,
\qquad T^{(k)}=\frac{T^k}{k!}.
\tag{21}
\]

Their physical zero modes vanish identically:

\[
o(T^{(k)}a)
=(-1)^k\binom{h+k-1}{k}o(a)
=\binom{-h}{k}o(a).
\tag{22}
\]

Consequently adjoining these generators leaves the boundary-trace ideal \(t_m(dC_1)\) unchanged. The Ward deformation extends by assigning no positive-\(q\) correction to them. The arguments (14)–(20) therefore survive this enlargement.

This observation does not identify the torsion of the ordinary circle quotient with that of the native integral Zhu algebra. Additional zero-mode-zero relations can change the quotient's torsion even though they do not change its physical boundary traces. That distinction matters for an attempted integral linking construction.

## The heat identity retains extra arithmetic data

The elliptic kernel also has an integral first primitive,

\[
\mathcal Z(x,q)=
\frac{x}{x-1}
-\sum_{s\geq1}\frac{q^s}{1-q^s}(x^s-x^{-s}),
\qquad
D_x=x\partial_x,\quad D_q=q\partial_q,
\tag{23}
\]

with \(D_x\mathcal Z=-\mathcal P\). Its exact heat identity is

\[
\boxed{
D_q\mathcal Z+\mathcal Z\mathcal P
=\frac{\mathcal P-D_x\mathcal P}{2}.
}
\tag{24}
\]

For example, the difference of the two sides is elliptic in \(x\): the changes in \(D_q\mathcal Z\) and \(\mathcal Z\mathcal P\) cancel under \(x\mapsto qx\). Their Laurent principal parts at \(x=1\) agree. The resulting elliptic constant is zero, as one sees from the constant term after \(x=e^u\), namely \(-E_2/24\) on each side. This proves (24). It refines the ellipticity statement in [van Ekeren–Heluani, Lemma 4.6](https://arxiv.org/html/1804.00020v1#S4).

Identity (24) is compatible with integral multiplicative coordinates. In particular,

\[
\frac{D_x^2-D_x}{2}(x^j)=\binom j2x^j
\]

is integral for every integer \(j\). Thus the visible division by two in the linear heat operator does not require inverting two on Laurent coefficients.

This makes a higher cyclic construction using the \(q\)-derivative a reasonable next possibility. Critical extraction has the formal property

\[
[q^n](D_q-n)F=0.
\tag{25}
\]

But it is not an integral homological reduction to the critical coefficient. As a map of \(A\)-modules,

\[
\boxed{
\operatorname{coker}(D_q-n:A[[q]]\longrightarrow A[[q]])
\cong
Aq^n\times
\prod_{\substack{m\geq0\\m\ne n}}
\bigl(A/(m-n)A\bigr)q^m.
}
\tag{26}
\]

Indeed, the operator acts coefficientwise by multiplication by \(m-n\). Its kernel is \(Aq^n\). If \(p\) is the residue characteristic, the class \(q^{n+p^r}\) has additive order exactly \(p^r\) in (26), although its critical coefficient is zero. These classes have unbounded order. Even truncation through degree \(n\) retains the class \(q^{n-p^r}\) of order \(p^r\) whenever \(p^r\leq n\). The analogous complex over \(F\) has only its critical kernel and cokernel, because every nonzero \(m-n\) becomes invertible.

Consequently an integral homotopy contracting all off-critical \(q\)-modes cannot be inferred from (25). An argument using a heat or associator boundary must retain this additional torsion, or explicitly show how the actual OPE complex removes it. This is an obstruction to that contraction step, not a claim that the additional torsion survives in the full chiral complex.

There is a separate scalar ambiguity even before that homological question. A formal theta potential exists integrally: one may start with

\[
\Theta_0(x,q)=(1-x)
\prod_{r\geq1}(1-q^rx)(1-q^rx^{-1}).
\]

Logarithmic differentiation verifies \(D_x\log\Theta_0=\mathcal Z\). More generally, choose a potential \(\Theta\) with

\[
D_x\log\Theta=\mathcal Z.
\]

Put

\[
\kappa_\Theta=
\frac{D_q\Theta-\frac12(D_x^2-D_x)\Theta}{\Theta}
=D_q\log\Theta
-\frac{D_x\mathcal Z+\mathcal Z^2-\mathcal Z}{2}.
\tag{27}
\]

Differentiation and (24) show \(D_x\kappa_\Theta=0\), so the heat defect is a scalar series in \(q\). The kernels determine \(\Theta\) only up to multiplication by a scalar unit \(u(q)\). Under this change,

\[
\boxed{
\mathcal Z\ \text{and}\ \mathcal P\ \text{are unchanged},
\qquad
\kappa_{u\Theta}=\kappa_\Theta+D_q\log u.
}
\tag{28}
\]

The ambiguity can retain the entire target denominator while preserving integral coefficients and every lower coefficient. For any integer \(a\), take

\[
u(q)=(1-q^n)^{-a}\in1+q^n\mathbb Z[[q]].
\]

Then

\[
[q^n](\kappa_{u\Theta}-\kappa_\Theta)=an.
\tag{29}
\]

Thus a selected scalar heat transgression divided by twelve has ambiguity generated by

\[
\boxed{\frac n{12}\pmod{\mathbb Z},}
\tag{30}
\]

of exact order \(12/\gcd(12,n)\). At a DVR this statement retains the corresponding primary component. Additional \(x\)-derivatives cannot remove the ambiguity, because they annihilate \(u(q)\).

This is an ambiguity of the local Tate kernels, their logarithmic heat identity, and the fixed lower Fourier data. The scalar units used above need not preserve full modular or Jacobi transformation laws, or a prescribed global divisor normalization. Those additional global conditions can select a theta potential uniquely.

A specified theta potential satisfying the full linear heat equation can likewise fix its own scalar defect. Such a normalization still needs to be compared with the scalar of the actual VOA-derived determinant or associator and with the required divided trace. The local kernel identity does not perform that comparison. Equations (26) and (30) isolate two precise comparison steps that a selected higher cyclic construction would still need to perform.

## Finite compression gives an exact cyclic cochain

There is a complementary obstruction to obtaining \(f\) merely from finite mode compression. Let \(P\) be a finite-rank grade projection, including the projection onto the critical grade, and let \(\mathcal B\) be an algebra of actual mode operators on the graded module. Compression has defect

\[
PABP-(PAP)(PBP)=PA(1-P)BP.
\tag{31}
\]

Thus it is not an algebra homomorphism when nonzero energy shifts are present. The antisymmetrized boundary trace is

\[
\begin{aligned}
\gamma_P(A,B)
&=\operatorname{Tr}\bigl(
PA(1-P)BP-PB(1-P)AP
\bigr)\\
&=\operatorname{Tr}(P[A,B]P).
\end{aligned}
\tag{32}
\]

The second equality uses the zero trace of the finite internal commutator. With

\[
\tau_P(A)=\operatorname{Tr}(PAP),
\]

one therefore has

\[
\boxed{\gamma_P=b\tau_P.}
\tag{33}
\]

This is an exact cyclic cochain, and an exact Lie algebra cocycle, already over \(A\) when the operators preserve the lattice. A finite-cutoff Toeplitz or Schwinger boundary trace consequently does not add a new cyclic class: its primitive is the ordinary selected trace. Dividing it by twelve can reintroduce an arithmetic defect, but cannot establish that this defect vanishes.

## A split finite operator tower

For completeness, a finite degree-preserving operator transition has an equally explicit splitting after a particular integral enlargement. Let \(\mathcal O\) contain \(H=L_0\), act degreewise, and preserve every \(M_m\). Adjoin

\[
\binom Hk=
\frac{H(H-1)\cdots(H-k+1)}{k!}.
\tag{34}
\]

These operators preserve every graded lattice, since on grade \(m\) they act by the integer scalar \(\binom mk\). Let \(\mathcal O_N^{\mathrm{bin}}\) be the image of the enlarged algebra on grades at most \(N\), and let \(B_N\) be its grade-\(N\) image. Then

\[
e_N=\binom HN
\]

is a central idempotent in \(\mathcal O_N^{\mathrm{bin}}\), zero below grade \(N\) and the identity on grade \(N\). It follows that

\[
\boxed{\mathcal O_N^{\mathrm{bin}}
\cong\mathcal O_{N-1}^{\mathrm{bin}}\times B_N.}
\tag{35}
\]

The nonunital ring section of the truncation map is \(x\mapsto(1-e_N)\widetilde x\); it is independent of the chosen lift. Relative cyclic homology and \(K\)-theory are those of the new block, and the connecting maps from the lower truncation vanish.

When \(d_N>0\), further enlargement of \(B_N\) to \(\operatorname{End}_A(M_N)\) gives the Hattori–Stallings relation

\[
[I_{d_N}]=d_N[E_{11}]
\quad\text{in }HH_0(\operatorname{Mat}_{d_N}(A)),
\qquad d_N=\operatorname{rank}_A M_N.
\tag{36}
\]

The corresponding regular projective module has \(K_0\)-class \(d_N\) under Morita equivalence; a column module has class one. If \(d_N=0\), the block is zero and there is no nonzero class to consider. The statement that the critical regular class multiplied by \(n\) is divisible by twelve is therefore exactly \(12\mid n d_n\), with no additional relation supplied by the splitting.

Equation (35) concerns the operator image after explicitly adjoining divided energy polynomials. It does not prove that the native integral higher-Zhu algebra, its unsaturated image, or its torsion kernel splits. The enlargement preserves physical graded integrality but can change integral presentation homology. A construction using the latter must retain precisely the information discarded by this enlargement.

## The surviving requirement

The ordinary elliptic Ward correction is available integrally and is finite at every selected grade. Its normalized Bockstein contribution equals the negative of the original selected phase. The heat refinement still requires control of off-critical Euler torsion and a scalar normalization whose ambiguity has the full target order. Finite compression gives an exact cyclic cochain, and the binomially enlarged operator tower has split transitions. None produces the additional \(f\) in (19) with the required critical comparison.

The remaining alternatives must use information beyond these constructions: an integral class of the unsaturated OPE presentation, a higher cyclic operation with a specified arithmetic normalization, nondegenerate sewing, or an infinite polarization whose index is not already the finite selected trace. The original Lin–Pei proposition remains unresolved.

The subsequent [higher Ward descent](higher-ward-descent.md) fixes the actual global genus-one frame through the holomorphic covacua theorem: its unit \(P^{24n}\) is a twelfth power, so its divided logarithmic correction is integral. The cusp monomial retains \(n/12\), and the actual insertion section is not determined by horizontality of the conformal-block functional. The same note locates a genuine derived nodal sewing object and the first prospective negative-cyclic obstruction; it does not construct the additional integral cochain \(f\).

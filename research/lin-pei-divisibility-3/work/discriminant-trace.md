# Discriminant trace of the complete critical source

The full descendant trace map already cancels every unbounded critical Gram conductor down to a distinguished, intrinsically bounded trace class. For a conformal integral seed, that class has exact annihilator

\[
\operatorname{Ann}_R(t_n)=\{a\in R:aD/12\in R\},
\qquad D=\dim V_n.
\]

The target is the stronger statement that the particular scalar \(n\) annihilates this class. Ordinary Euler traces of the discriminant complex cannot provide that statement: their torsion contribution is exactly zero. An ordinary perfect-complex lift of the actual critical operator is equivalent to the original integrality assertion, rather than a weaker replacement for it.

The companion [quadratic construction](discriminant-quadratic.md) supplies a finite quadratic linking refinement after an explicit mode-closed shrink of the seed. The [global conformal model theorem](conformal-dvr-seed.md#global-model-over-a-number-field), combined with [same-character arithmetic specialization](arithmetic-finite-presentation.md#statement), now supplies such a seed for an arithmetic representative of every original target character. The finite quadratic realization is therefore unconditional at the character level. It reduces the remaining obstruction, once the genus-two scalar is integral, to the marked value \(nq(t_n)\). No actual OPE relation forcing this value to vanish has been found. The universal proposition remains unresolved. The deductions below are author derivations, without an independent-review claim.

## Scope and source

For an original strongly rational holomorphic complex VOA \(V\), the [arithmetic specialization theorem](arithmetic-finite-presentation.md#statement) supplies an eligible number-field VOA \(W_K\) with the same central charge and entire character. Its complexification need not be isomorphic to \(V\). The [global seed theorem, equation (27)](conformal-dvr-seed.md#global-model-over-a-number-field) supplies a conformal \(\mathcal O_K\)-seed with finite projective full grades, all modes, divided \(L_{\pm1}\), and integral normalized invariant form. It requires no field extension or inversion of a prime.

Choose a prime \(\mathfrak p\) over two or three, and put \(R=(\mathcal O_K)_{\mathfrak p}\), with uniformizer \(\pi\). Localizing that global seed gives the mode-closed seed \(S\) used below, with finite free grades, \(\mathbf1,\omega\in S\), and stability under \(L_{-1}^{[j]}\) and \(L_1^{[j]}\). Its normalized invariant form \(B\) is integral. In the formulas below, \(V=W\) and \(V_K=W_K\) denote this arithmetic representative; \(n,D,\mathcal T_2,\mathcal T_3\), and the selected geometric scalar are unchanged from the original character. Seed existence is consequently no additional hypothesis for the character-level target. Perfectness, simple special fiber, and flat integral Zhu algebra are not asserted.

Put

\[
S_h^\#=\{v\in V_h:B(v,S_h)\subseteq R\},\qquad
\mathfrak D_h=S_h^\#/S_h,\qquad P=S_n.
\tag{1}
\]

The divided adjoint identity makes \(S^\#\) an actual \(S\)-module. Stability under divided \(L_1\) on \(S^\#\) follows by transposing divided \(L_{-1}\) on \(S\). This is the same dual-module mechanism as [McRae, arXiv:1401.2505v2, Proposition 6.1 and Section 6](https://arxiv.org/html/1401.2505v2#S6); it does not assert mode closure of \(S^\#\).

Define the actual bilinear map

\[
\Phi_n(u,v)=(-1)^n\sum_{j,k\ge0}(-1)^j
\bigl(L_1^{[k]}u\bigr)_{2n-j-k-3}L_1^{[j]}v.
\tag{2}
\]

All sums are finite. Every summand has weight two. The first input and its descendants lie in \(S\), while the second input and its descendants lie in the dual module. Therefore

\[
\Phi_n:P\otimes_RP^\#\longrightarrow S_2^\#,
\qquad
\Phi_n(P\otimes_RP)\subseteq S_2.
\tag{3}
\]

In particular, this is an integral map on the original mixed primal-dual source, even when its two factors cannot both be made primal. It induces an actual finite quotient map

\[
\overline\Phi_n:P\otimes_R\mathfrak D_n\longrightarrow\mathfrak D_2.
\tag{4}
\]

For a basis \(e_i\) of \(P\) and its \(B\)-dual basis \(e^i\), retain the canonical tensors

\[
\mathsf c_n=\sum_i e_i\otimes e^i\in P\otimes_RP^\#,
\qquad
\overline{\mathsf c}_n=\sum_i e_i\otimes(e^i+P).
\tag{5}
\]

The accepted [complete trace-Casimir identity](../../lin-pei-divisibility/work/full-grade-trace-casimir.md), including every term of (2), is

\[
\Phi_n(\mathsf c_n)=\tau_n,\qquad
B(\tau_n,a)=\operatorname{Tr}_{V_n}o(a),\qquad
\tau_n=\frac D{12}\omega.
\tag{6}
\]

Thus the distinguished discriminant source is

\[
\boxed{t_n=[\tau_n]=\overline\Phi_n(\overline{\mathsf c}_n).}
\tag{7}
\]

This construction uses the literal complete source. It neither replaces the higher-Zhu pairing by a Frobenius pairing nor drops the divided descendant terms.

## Exact cancellation on the distinguished cyclic source

First, the conformal line is saturated in every such seed:

\[
S_2\cap K\omega=R\omega.
\tag{8}
\]

Indeed, if \(s\omega\in S_2\), mode closure implies that \(sL_0\) preserves every \(S_h\). Both \(V_2\) and \(V_3\) are nonzero: \(\omega\ne0\), and \(L_1L_{-1}\omega=4\omega\) shows \(L_{-1}\omega\ne0\). A scalar preserving a nonzero finite free lattice belongs to \(R\). Hence \(2s,3s\in R\), and their difference gives \(s\in R\). The reverse inclusion in (8) uses \(\omega\in S\).

Combining (6) and (8) proves

\[
\boxed{
\operatorname{Ann}_R(t_n)
=I_D:=\{a\in R:aD/12\in R\}.
}
\tag{9}
\]

For \(D>0\), write

\[
r=\max\{0,v_\pi(12)-v_\pi(D)\}.
\]

Then \(Rt_n\simeq R/\pi^rR\). For \(D=0\), the source and class are zero. In particular, \(12t_n=0\) universally, regardless of the size of \(\mathfrak D_n\).

The original coevaluation has the full critical conductor. If

\[
\delta_n=\min\{d\ge0:\pi^dP^\#\subseteq P\},
\]

then

\[
\operatorname{Ann}_R(\overline{\mathsf c}_n)=\pi^{\delta_n}R.
\tag{10}
\]

For example, identify \(P\otimes\mathfrak D_n\) with \(\operatorname{Hom}(P^*,\mathfrak D_n)\). Under this identification, \(\overline{\mathsf c}_n\) is the quotient map \(P^*\simeq P^\#\to\mathfrak D_n\), which is surjective. Its annihilator is consequently the exponent ideal of \(\mathfrak D_n\).

Equations (7), (9), and (10) give the exact quotient of the marked source:

\[
\boxed{
R\overline{\mathsf c}_n\big/
\ker\bigl(\overline\Phi_n|_{R\overline{\mathsf c}_n}\bigr)
\simeq R/I_D.
}
\tag{11}
\]

Equivalently, after identifying \(R\overline{\mathsf c}_n\simeq R/\pi^{\delta_n}R\), the kernel is \(I_D/\pi^{\delta_n}R\). In particular,

\[
\delta_n\ge\max\{0,v_\pi(12)-v_\pi(D)\}.
\tag{12}
\]

This last lower bound still holds if \(\omega\) was not required to belong to the seed: \(\pi^{\delta_n}\tau_n\in S_2\) and the weights two and three argument still force \(\pi^{\delta_n}D/12\in R\). The exact equality (9) and quotient (11) use the conformal-seed premise.

Thus the unbounded conductors in [the actual current obstruction](critical-order.md) are not an unbounded obstruction in the trace-state image. Their cancellation to (11) is already an actual VOA identity. What has not been proved is the final annihilation

\[
\boxed{
nt_n=0
\quad\Longleftrightarrow\quad
\frac{nD}{12}\in R.
}
\tag{13}
\]

One must distinguish (13) from killing \(t_n\). The latter forces \(D/12\in R\), a strictly stronger assertion. In the actual central-charge-72 example retained in [the genus-three note](genus-three-arithmetic.md), \(n=3\) and \(D=200\). At three the class \(t_n\) has exact order three, while \(nt_n=0\). No mode-closed seed can contain \(\tau_n\): its zero mode acts on \(V_2\) by \(100/3\). This excludes a universal repair that adjoins the trace state to a mode-closed discriminant overlattice, even though the selected cubic is integral in that example.

## The complete scalar and its finite trace residue

Let

\[
A_n=o(\tau_n)|_{V_n}=\lambda I,
\qquad \lambda=\frac{nD}{12}.
\]

The complete triple-coevaluation scalar remains

\[
\mathcal T_3
=\sum_i B\bigl(e^i,(\tau_n)_1(\tau_n)_1e_i\bigr)
=\operatorname{Tr}_{V_n}(A_n^2)
=\frac{n^2D^3}{144}.
\tag{14}
\]

Substituting (2) into both copies of \(\tau_n\) retains the three original grade-\(n\) coevaluations. Once their actual contractions have been performed, (6) says that the remaining operator lies in a fixed denominator range:

\[
12A_n=nD\,I\in\operatorname{End}_R(P),\qquad
A_n^2\in\frac1{144}\operatorname{End}_R(P).
\tag{15}
\]

There is a precise finite trace quotient for this actual operator. Write \(E=\operatorname{End}_R(P)\), and assume \(D>0\). Ordinary trace induces the isomorphism

\[
\boxed{
\frac{\frac1{144}E}{E+[E,\frac1{144}E]}
\xrightarrow{\ \operatorname{Tr}\ }
\frac{\frac1{144}R}{R}.
}
\tag{16}
\]

Here the denominator is an additive submodule. To verify the kernel, choose matrix units only for the calculation: every off-diagonal entry is a commutator, and every diagonal difference is a commutator \([E_{i1},aE_{1i}]\). A matrix therefore has the same class as its trace times \(E_{11}\). If its trace is integral, the latter matrix belongs to \(E\). Trace itself shows that no further relation can kill a nonzero scalar residue.

The class of the actual full OPE operator in (16) is exactly

\[
\frac{n^2D^3}{144}\bmod R.
\tag{17}
\]

This calculation supplies a finite obstruction carrier, not an estimate on an arbitrary Gram matrix. It also shows what an ordinary commutator argument would need to prove: an actual VOA relation putting \(A_n^2\) in \(E+[E,\frac1{144}E]\). The existence of the trace quotient does not furnish that relation.

At two and three the elementary valuation calculation in [critical-order.md](critical-order.md#a-scalar-substitute-with-the-exact-arithmetic-strength) gives

\[
\mathcal T_3\in R\quad\Longleftrightarrow\quad\lambda\in R.
\tag{18}
\]

Thus the bounded scalar residue is still exactly the target; it has not become automatically integral by passage from (11) to (16).

## The ordinary derived trace cannot supply a torsion correction

The natural discriminant complex in grade \(n\) is

\[
C_n=[P\longrightarrow P^\#],
\tag{19}
\]

with the inclusion in degrees zero and one. It is a perfect \(R\)-complex, its only cohomology is \(\mathfrak D_n\) in degree one, and its generic fiber is acyclic. The original form supplies the usual shifted duality of this discriminant complex and its linking pairing. None of these statements needs a perfect pairing on \(P\).

For every integral endomorphism \(f\) of any perfect \(R\)-complex with torsion cohomology,

\[
\boxed{\operatorname{str}_R(f)=0.}
\tag{20}
\]

Indeed its generic complex is acyclic, so the alternating sum of traces of its chain maps is zero over \(K\). The same sum lies in \(R\), which injects into \(K\). For (19) this is visible directly: a chain endomorphism has equal characteristic-zero traces on \(P\) and \(P^\#\), so they cancel. An integral replacement, mapping cone, or finite extension of such torsion complexes has the same property. These elementary statements are compatible with the general additivity theorem of [May, *The additivity of traces in triangulated categories*, Theorem 0.1 and Section 8](https://www.math.uchicago.edu/~may/PAPERS/AddJan01.pdf) and with the perfect-derived Hattori–Stallings character of [Han, arXiv:1302.7095v1](https://arxiv.org/abs/1302.7095v1).

Consequently an ordinary torsion Euler trace cannot contribute the fractional negative of (17). A secondary linking evaluation can take values in \(K/R\), but that is different data and requires its own chain-level comparison. An unbounded resolution or a regularized alternating sum is not an ordinary perfect-complex trace; introducing it would require additional convergence and normalization input.

There is a second exact boundary. Suppose a perfect \(R\)-complex \(Q\) and an endomorphism \(f\) satisfy

\[
Q\otimes_RK\simeq V_n[0],\qquad
H^0(f\otimes K)=A_n^2=\lambda^2I.
\tag{21}
\]

The free part \(H^0(Q)/\operatorname{tors}\) is a full lattice in \(V_n\), and \(f\) preserves it. Therefore \(\lambda^2\in R\). Since \(R\) is integrally closed and \(\lambda\in K\), it follows that \(\lambda\in R\). Conversely, when \(\lambda\in R\), the complex \(P[0]\) and its integral endomorphism \(\lambda^2I\) satisfy (21). Hence

\[
\boxed{
\text{An ordinary perfect lift of the actual operator in (21) exists}
\quad\Longleftrightarrow\quad\lambda\in R.
}
\tag{22}
\]

Constructing such a lift through genuine VOA geometry would be a proof. Derived self-duality or addition of discriminant torsion does not construct it automatically. A different perfect complex whose index merely has the same scalar trace could also be useful, but its comparison with the complete source would be a new theorem, not a consequence of (19).

## The quadratic refinement that remains available

The companion [quadratic note](discriminant-quadratic.md) proves that no evenness assumption on the original grade-two lattice is needed. Let \(\mathcal U=S\cap\operatorname{Vir}(\omega)_K\), and replace the seed by

\[
S^{\mathrm{ev}}=\mathcal U+2S.
\tag{23}
\]

This is still a full mode-closed seed stable under the two divided Möbius families. By (8),

\[
S^{\mathrm{ev}}_2=R\omega+2S_2,
\qquad
B(S^{\mathrm{ev}}_2,S^{\mathrm{ev}}_2)
\text{ has even diagonal}.
\tag{24}
\]

The last assertion follows from \(B(\omega,\omega)=12n\); all other diagonal contributions after (23) have a factor four. Thus the finite grade-two discriminant has the quadratic linking function

\[
q(x+S^{\mathrm{ev}}_2)=\frac12B(x,x)\bmod R.
\tag{25}
\]

Its distinguished trace value is

\[
\boxed{
nq(t_n)=\frac{n^2D^2}{24}\bmod R.
}
\tag{26}
\]

For the chosen DVR above \(p\in\{2,3\}\), vanishing of (26) is equivalent to \(nD/12\in R\). Vanishing at both primes is exactly \(12\mid nD\). This follows from \(v_2(n^2D^2)\ge3\iff v_2(nD)\ge2\) and \(v_3(n^2D^2)\ge1\iff v_3(nD)\ge1\); ramification multiplies both sides by the same factor. Equation (26) is an actual discriminant quadratic evaluation, but the equivalence is not a vanishing theorem.

The weighting is \(nq(t_n)\), not \(q(nt_n)=n^2q(t_n)\). A literal quadratic representative of the former is the diagonal marked element in the orthogonal sum of \(n\) copies of the finite quadratic module.

Under the weaker scalar premise

\[
\mathcal T_2=B(\tau_n,\tau_n)=\frac{nD^2}{12}\in\mathbb Z,
\tag{27}
\]

the complete cubic has precisely the same fractional part:

\[
\mathcal T_3\equiv nq(t_n)\pmod{\mathbb Z}.
\tag{28}
\]

The comparison is also prime-local: \(\mathcal T_2\in R\) implies \(\mathcal T_3-n^2D^2/24\in R\). At three that premise already makes both terms integral; at two the companion parity calculation proves the difference integral. The companion note proves (28) and handles the possible characteristic correction if one keeps an odd seed instead of (23). The target not resolved by (27) is the dyadic half-class. Neither (27) nor its quadratic vanishing is assumed to hold universally here.

## Global arithmetic realization

The preceding construction can be kept over \(\mathcal O=\mathcal O_K\) without first choosing a prime. Let \(\mathcal S\) be the global seed, and put

\[
\mathcal S^{\mathrm{ev}}
=(\mathcal S\cap\operatorname{Vir}(\omega)_K)+2\mathcal S,
\qquad
\mathcal M=\mathcal S^{\mathrm{ev}}_2.
\tag{29}
\]

Every grade remains finite torsion-free, hence projective over the Dedekind domain \(\mathcal O\), and has the original generic rank. The mode and divided-coordinate closure argument of (23) is valid over this ring. The conformal line is saturated by the same weights-two-and-three argument, so \(\mathcal M=\mathcal O\omega+2\mathcal S_2\) has even diagonal.

The finite projective critical grade has its ordinary canonical coevaluation; one may use dual frames locally and glue them. The map (2) is therefore global, and gives the actual class

\[
\mathcal A=\mathcal M^\#/\mathcal M,
\qquad
t=\tau_n+\mathcal M,
\qquad
q:\mathcal A\longrightarrow K/\mathcal O,
\quad q(\bar x)=B(x,x)/2\bmod\mathcal O.
\tag{30}
\]

Here \(\mathcal A\) is a finite torsion \(\mathcal O\)-module with its nonsingular linking form. The trace of an endomorphism of the finite projective critical grade lies in \(\mathcal O\), so \(\tau_n\in\mathcal M^\#\) globally. For \(D>0\), set \(b=12/\gcd(12,D)\). Then

\[
\boxed{
\mathcal O t\simeq\mathcal O/b\mathcal O,
\qquad
nq(t)=\frac{n^2D^2}{24}\bmod\mathcal O.
}
\tag{31}
\]

The annihilator follows from (9): writing \(D/12=a/b\) in lowest terms, the integers \(a,b\) are coprime, so \(ar\in b\mathcal O\) is equivalent to \(r\in b\mathcal O\). Thus the marked trace torsion is supported only at primes over two and three even if the full discriminant has other support. If \(D=0\), the marked class is zero.

Since \(\mathbb Q\cap\mathcal O_K=\mathbb Z\), equation (31) gives the global equivalence

\[
\boxed{nq(t)=0\text{ in }K/\mathcal O_K
\quad\Longleftrightarrow\quad 12\mid nD.}
\tag{32}
\]

Localization recovers exactly the two prime-local tests above. One must retain this marked value rather than first taking its field trace to \(\mathbb Q\), since multiplication by \([K:\mathbb Q]\) could erase a two- or three-primary obstruction.

Equations (29)–(32) realize the obstruction by actual modes and a finite global quadratic module for every character in the specified complex class. The source is built from the eligible arithmetic representative, and equality of characters transfers its selected scalar back to the original VOA. This removes the arithmetic model-existence gap; it does not establish the required isotropy.

## Comparison with the inherited marked OPE defect

The earlier unit already constructs more than an abstract discriminant module. Its [discriminant sewing invariant](../../lin-pei-divisibility-2/work/discriminant-sewing-invariant.md) has an actual midpoint module \(L=L^\#\), a state overorder \(A\), and a dual lattice \(U=A^\#\), with

\[
A\subseteq L\subseteq U,
\qquad H=L/A,\qquad K=U/L.
\]

Actual mode products give \(\mu:H\otimes H\to K\), and their linking evaluation is a genuine cubic tensor. The discriminant bilinear Witt class is already metabolic, even when this marked OPE defect is nonzero. Therefore proving unmarked metabolicity again would not control the selected trace.

The [marked defect characteristic](../../lin-pei-divisibility-2/work/marked-defect-characteristic.md) constructs a relative Hochschild chain from these actual products. Its selected linking value \(\nu D\bmod R\) is obtained only under the exact third-leg condition \(\nu A_n\subseteq L_n\). The physical polarization and that integrality premise must be retained.

There is a further source distinction for the present question. With a midpoint coevaluation, one copy of the trace-state formula (2) uses two \(L\)-inputs. The literal cubic of three trace states therefore uses six \(L\)-inputs before its cancellations. The previous three-input defect and its conditional fractional leg are not a termwise presentation of this complete source. Equations (6), (14), and (28) give scalar comparisons; a derived or cyclic proof still needs a compatible transport of the original source and its normalization.

The finite source in (4) makes the missing relation particularly explicit. One would need an actual relation implying

\[
n\overline{\mathsf c}_n\in\ker\overline\Phi_n,
\tag{33}
\]

or a secondary quadratic null-homotopy whose evaluation gives (26), without adjoining \(\tau_n\), discarding a physical dual leg, or replacing the marked OPE defect by its zero unmarked Witt class. Merely applying the Euler operator to a local residue presentation does not do this: the complete local trace-state source has output conformal degree two, as established in [the full trace-state note](../../lin-pei-divisibility/work/full-grade-trace-casimir.md#euler-degree-and-global-scope).

The useful progress is therefore an exact cancellation theorem for the large conductor, an intrinsic bounded trace torsion class, an available quadratic linking carrier, and a precise exclusion of automatic ordinary derived-Euler cancellation. The remaining mathematical input is a holomorphic VOA relation for that distinguished class. No such relation, or counterexample to the original universal proposition, is supplied here.

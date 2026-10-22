# Arithmetic of the bracket-vacuum character

Status: a canonical actual zero-mode polynomial \(K\) has integral matrices on every conformal grade, ordinary graded traces divisible by 20, and bracket-vacuum value \(\beta(K)=-n/12\). Its powers prove that no nonzero finite multiple of \(\beta\) is integral on the entire integral operator ring when \(12\nmid n\). The same element excludes every finite higher Zhu realization of \(\beta\), and separates two cyclic traces in the critical central fiber. These are new structural and arithmetic restrictions, not a proof of Lin–Pei. No independent review was commissioned.

The [entry](../ENTRY.md) was reread in full. The accepted [bracket-vacuum character](finite-trace-support.md#the-bracket-vacuum-character) is used without repeating its proof. The complete nonunitary target class is retained. The integral lattices used below are only Virasoro-stable lattices; an integral form or unitary structure for the full VOA is not assumed.

## An actual integral operator

Put

\[
H=L(0),\qquad
Q_2=o(L(-2)^2\mathbf1),\qquad
S_m=L(-m)L(m),
\]

and define

\[
\boxed{K=5\bigl(Q_2-H(H+2)\bigr)
=10\sum_{m\geq1}S_m.}
\tag{1}
\]

The normal-order identity \(Q_2=H(H+2)+2\sum_{m\geq1}S_m\) is the quadratic calculation in the inherited [divided Virasoro trace](../../lin-pei-divisibility/work/divided-virasoro-trace.md#quadratic-comparison). The sum is finite on each grade. More importantly, the first expression in (1) is a fixed finite polynomial in actual ordinary zero modes, so \(K\in\mathcal Z(V)\). It is not a newly introduced completed projector.

The inherited [Virasoro lattice theorem](../../lin-pei-divisibility/work/virasoro-arithmetic.md#a-global-virasoro-lattice) gives a graded free abelian lattice \(\Lambda\subset V\), spanning every grade over \(\mathbb C\), stable under all Virasoro modes and all integral vacuum PBW state modes. Therefore

\[
K\Lambda_s\subseteq\Lambda_s,
\qquad
\det(x-K|_{V_s})\in\mathbb Z[x]
\quad(s\geq0).
\tag{2}
\]

In particular, the finitely generated commutative operator ring

\[
\mathcal O=\mathbb Z[K]\subset\mathcal Z(V)
\tag{3}
\]

has integral matrices on every \(\Lambda_s\). “Operator ring” here does not mean a finite-rank order over \(\mathbb Z\). Grade-by-grade matrix integrality does not make its elements algebraic integers in the abstract ring.

Rectangular trace cyclicity and the Virasoro commutator give, with \(d_s=\dim V_s\),

\[
\operatorname{Tr}_{V_s}S_m
=2\sum_{j=1}^{\lfloor s/m\rfloor}
\bigl(m(s-jm)+n(m^3-m)\bigr)d_{s-jm}.
\tag{4}
\]

For example, the first recurrence is obtained by moving \(L(m)\) past \(L(-m)\) on \(V_{s-m}\); iteration gives (4). Every term is even. Consequently

\[
\boxed{\operatorname{Tr}_{V_s}K\in20\mathbb Z
\qquad(s\geq0).}
\tag{5}
\]

All powers \(K^r\) also have integral graded matrices and traces, although the factor 20 in (5) is only asserted for \(K\).

## Exact bracket-vacuum value

Let \(Z=Z_V\), \(D=q\,d/dq\), and use the normalized Eisenstein series. Summing (4) gives

\[
\operatorname{Tr}_V S_m q^{H-n}
=\frac{q^m}{1-q^m}
\bigl(2m(D+n)+2n(m^3-m)\bigr)Z.
\tag{6}
\]

The Lambert identities

\[
\sum_{m\geq1}\frac{m q^m}{1-q^m}=\frac{1-E_2}{24},
\qquad
\sum_{m\geq1}\frac{m^3q^m}{1-q^m}=\frac{E_4-1}{240}
\]

therefore yield the exact trace formula

\[
\boxed{F_K
=\frac56(1-E_2)DZ+\frac n{12}(E_4-1)Z.}
\tag{7}
\]

Its homogeneous modular weights are respectively

\[
\begin{array}{c|c}
0&-\dfrac n{12}Z\\[2mm]
2&\dfrac56 DZ\\[2mm]
4&-\dfrac56E_2DZ+\dfrac n{12}E_4Z.
\end{array}
\tag{8}
\]

The weight-zero extraction theorem gives

\[
\boxed{\beta(K)=-\frac n{12},
\qquad \chi_0(K)=0.}
\tag{9}
\]

Thus one fixed actual integral operator detects exactly the target denominator. If

\[
\delta_n=\frac{12}{\gcd(12,n)},
\]

then the original proposition is equivalent to

\[
\boxed{d_n\beta(K)\in\mathbb Z
\quad\Longleftrightarrow\quad
\delta_n\mid d_n.}
\tag{10}
\]

Equation (7) is not a proof of (10). Its complete Fourier coefficients are already integral multiples of 20 by (5), while its separated weight-zero component can have denominator 12. The other weights cancel that denominator in the full trace. One cannot infer integrality of a homogeneous modular-weight component from integrality of the original trace.

## Unbounded denominators in an integral operator ring

The algebra character is multiplicative, so

\[
\beta(K^r)=\left(-\frac n{12}\right)^r.
\tag{11}
\]

Write \(n/12=a/\delta_n\) in lowest terms. Bézout's identity shows that the image of the small ring (3) is already

\[
\boxed{\beta(\mathbb Z[K])=\mathbb Z[1/\delta_n].}
\tag{12}
\]

Indeed, it contains \(a/\delta_n\); coprimality of \(a\) and \(\delta_n\) produces \(1/\delta_n\), and the converse inclusion is immediate.

For a prime \(p\mid\delta_n\), let

\[
e=v_p(12)-v_p(n)>0.
\]

Then \(v_p\beta(K^r)=-re\). It follows that:

* \(\beta\) has no \(\mathbb Z_{(p)}\)-valued specialization on this actual integral operator ring.
* For every positive integer \(N\), some \(K^r\) satisfies \(N\beta(K^r)\notin\mathbb Z_{(p)}\).
* In fact \(\beta(\mathbb Z_{(p)}[K])=\mathbb Q\). The character point inverts \(p\), despite the integral physical actions of the ring.

For the last claim, its image contains a unit times \(p^{-e}\), hence \(p^{-1}\); \(\mathbb Z_{(p)}\) already contains the inverses of all other primes. These statements concern precisely the primes where Lin–Pei is nontrivial: \(e=2-v_2(n)\) at 2 and \(e=1-v_3(n)\) at 3 when those expressions are positive.

In particular, even if \(d_n\beta(K)\) is integral, no positive finite multiple of \(\beta\) is integral on all powers of \(K\). A proposal to prove Lin–Pei by making \(d_n\beta\) an integral character or integral cyclic trace on the whole operator ring is therefore too strong and is false whenever \(12\nmid n\) and \(d_n>0\). A possible successful construction must single out an additive class or an appropriately bounded filtration; it cannot demand integral values for every moment.

## A determinant calculation

Let \(s\) be any grade with \(d_s>0\), and set

\[
P_s(x)=\det(x-K|_{V_s})\in\mathbb Z[x].
\tag{13}
\]

For \(p\mid\delta_n\), its leading term uniquely has the lowest valuation when evaluated at \(\beta(K)\). Hence

\[
\boxed{v_p P_s\!\left(-\frac n{12}\right)=-e d_s.}
\tag{14}
\]

Equivalently, \(\delta_n^{d_s}P_s(-a/\delta_n)\) is an integer prime to every prime dividing \(\delta_n\). This is an exact denominator statement for the characteristic polynomial, with no assumption on its other coefficients.

Thus \(P_s(K)\) annihilates the physical grade \(V_s\), but \(\beta(P_s(K))\ne0\). Integral finite-grade characteristic-polynomial relations do not become relations for \(\beta\). Their denominator exponent records \(d_s\) and imposes no congruence on it. This identifies the failure of trying to transfer a finite matrix relation to the bracket-vacuum character.

## Failure of a highest-weight or finite Zhu realization

The quadratic operator relation also identifies an exact VOA reason why rationality cannot be applied to \(\beta\) as though it were an admissible top-level module. On any Virasoro highest-weight vector of weight \(h\),

\[
Q_2=h(h+2),\qquad K=0.
\tag{15}
\]

This is the universal Zhu-top relation \([L(-2)^2\mathbf1]=[\omega]^2+2[\omega]\). It follows directly from (1), since every \(L(m)\), \(m>0\), kills such a vector. But \(\beta(K)=-n/12\ne0\). Hence the bracket-vacuum character does not extend as the top space of an admissible VOA module. In particular, it does not respect the extra top-level relations that rationality classifies.

One can strengthen the previous necessary condition for factoring through a finite higher Zhu algebra: factorization is impossible for every target and every finite cutoff, including the possible one-dimensional critical-grade case.

The [Virasoro positivity theorem](unitarity-reduction.md#virasoro-positivity) supplies a positive Hermitian form for the Virasoro representation of every target, without supplying a unitary structure for its other vertex operators. On each grade,

\[
\langle x,Kx\rangle
=10\sum_{m\geq1}\|L(m)x\|^2\geq0.
\tag{16}
\]

Every eigenvalue of \(K\) on every physical grade is consequently nonnegative. A character of

\[
A_N(V)\cong\bigoplus_{s\leq N}\operatorname{End}(V_s)
\]

must come from a one-dimensional matrix block and must evaluate \(K\) at one of those nonnegative eigenvalues. Equation (9) is strictly negative. Therefore

\[
\boxed{\beta\text{ does not factor through any }A_N(V).}
\tag{17}
\]

This uses only already established Virasoro positivity, so it preserves the nonunitary scope of the problem.

## The selected cyclic class

Every ordinary trace and every algebra character vanishes on commutators. Thus \(K\) supplies a degree-zero Hochschild class

\[
[K]\in HH_0(\mathcal Z(V))
=\mathcal Z(V)/[\mathcal Z(V),\mathcal Z(V)].
\tag{18}
\]

It is not zero: \(\beta([K])=-n/12\). Its integral version is not torsion either, because this rational value cannot be annihilated by a nonzero integer. The denominator \(\delta_n\) arises only after reducing the value modulo \(\mathbb Z\); it is not the order of \([K]\) itself in ordinary Hochschild homology.

At the critical grade define the cyclic functional

\[
\Theta_n(A)=\operatorname{Tr}_{V_n}A-d_n\beta(A).
\tag{19}
\]

For \(A=K\), equations (5) and (9) give the canonical fractional value

\[
\boxed{\Theta_n(K)\equiv\frac{n d_n}{12}\pmod{\mathbb Z}.}
\tag{20}
\]

The selected additive class is therefore explicit. What remains unproved is its integral or geometric vanishing. Extending that demand to the whole ring is impossible by (11), so this construction does not produce a universal integral cyclic functional.

There is also no uniqueness-of-trace argument in the critical central fiber. Suppose \(d_n>0\), and put

\[
\mathcal B_n=\mathcal Z(V)/(H-n)\mathcal Z(V).
\]

Both \(\beta\) and the physical grade representation factor through \(\mathcal B_n\). Their simple quotients are \(\mathbb C\) and \(\operatorname{Mat}_{d_n}(\mathbb C)\). Their kernels are distinct, including when \(d_n=1\), by the opposite signs of their \(K\)-values. Distinct maximal two-sided ideals are comaximal, so the Chinese remainder theorem yields

\[
\boxed{\mathcal B_n\twoheadrightarrow
\mathbb C\times\operatorname{Mat}_{d_n}(\mathbb C),
\qquad
HH_0(\mathcal B_n)\twoheadrightarrow\mathbb C^2.}
\tag{21}
\]

Thus \(\beta\) and the physical trace are independent cyclic traces even after fixing central energy \(n\). Their arithmetic comparison needs information beyond the complex associative-algebra trace property.

For the same reason, the full actual zero-mode algebra cannot be treated as an algebra finite over a central commutative ring. Its image on \(V_s\) is \(\operatorname{Mat}_{d_s}(\mathbb C)\), and the \(d_s\) are unbounded already in the vacuum Virasoro module. If it had \(r\) generators as a module over a central ring, each such matrix image would be spanned by at most \(r\) complex vectors, because that central ring acts by scalars. This would give \(d_s^2\leq r\) for all \(s\), a contradiction. A finite-order arithmetic argument must construct a new finite object rather than assume one for the whole algebra.

## The natural KdV normalization

The standard first nontrivial cylinder KdV charge is

\[
I_3=2\sum_{m\geq1}S_m+H^2-\frac{c+2}{12}H
+\frac{c(5c+22)}{2880}I.
\tag{22}
\]

This normalization is given, for example, in [Downing–Karimi, *Modular properties of generalised Gibbs ensembles*, equation (4)](https://www.scipost.org/SciPostPhys.18.3.085/pdf). Substituting \(c=24n\) and (1) gives

\[
5I_3=K+5(H-n)^2-\frac56(H-n)+\frac n{12}I.
\tag{23}
\]

Hence

\[
\beta(5I_3)=0,
\qquad
5I_3|_{V_n}=K|_{V_n}+\frac n{12}I,
\qquad
\operatorname{Tr}_{V_n}(5I_3)=\Theta_n(K).
\tag{24}
\]

This is a natural operator representative of the selected first-moment question. It gives the same required integrality as (20), with no unproved assertion that the trace is integral.

In fact, integral matrix normalization of this critical KdV operator is impossible when \(\delta_n>1\) and \(d_n>0\). At any prime \(p\mid\delta_n\), the eigenvalues of \(K|_{V_n}\) are integral over \(\mathbb Z_{(p)}\), while \(n/12\) has negative valuation. Every eigenvalue of \(K+n/12\) therefore has that negative valuation. It cannot preserve a full \(\mathbb Z_{(p)}\)-lattice. Trace integrality can still hold by multiplicity, exactly as Lin–Pei asks. Replacing that trace condition by integral characteristic polynomials would wrongly impose a strictly stronger and impossible requirement.

## Remaining construction

The arithmetic question is now attached to a canonical actual operator and a specific cyclic class. The established limits are equally concrete: \(\beta\) is not a finite Zhu character, its values on an integral operator ring have unbounded denominators, the critical central fiber has more than one cyclic trace, and the natural normalized KdV operator is not lattice-integral at the relevant primes.

A forward argument must explain why the particular value \(\Theta_n(K)\), or an equivalent selected relative class, is integral without demanding these false stronger properties. No such integral pairing or boundary cancellation is supplied here. The operator calculation is universal and introduces no new family verification.

The subsequent [Zhu-primitive calculation](selected-kdv-cycle.md) supplies actual non-Virasoro OPE input: a field-level primitive for \(\omega\) and its exact balanced-mode transgression. Its coefficientwise arithmetic certificate is sufficient where it holds, but the [secondary-trace analysis](zhu-secondary-trace.md) excludes its universal existence. The [ordinary-circle defect](integral-zhu-defect.md) also excludes an integral presentation of \(\omega\) using only those circle products at two. This is not a conclusion about every native integral Zhu algebra, whose additional divided-translation relations change the quotient. The [selected Ward correction](selected-trace-correction.md) now constructs an integral elliptic deformation of the circle presentation; its normalized counterterm cancels the desired value as well. An additional selected arithmetic cochain remains missing.

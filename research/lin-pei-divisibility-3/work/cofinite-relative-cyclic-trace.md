# A cofinite relative cyclic source for the original trace

The full residual mode-transition category has a genuine categorical trace retaining the selected value \(nD\bmod pR\). A Rees version of its Hochschild mixed complex also retains the original truncated character and its logarithmic derivative, with no inversion of \(q\). The literal holomorphic circle witness gives an explicit finite one-chain in this source.

Its boundary contains both directions of every return. The reversed loops lie at lower objects but acquire exactly the powers of \(q\) that return their evaluation to the selected coefficient. Passing to a relative quotient that deletes those objects makes the holomorphic multiple a boundary while deleting the trace comparison needed to use that boundary. The obstruction is therefore a specified noncentral return trace, not a failure to construct a cyclic source.

This eleventh-batch note records author derivations awaiting independent review. It uses the [finite universal higher-Zhu algebra](cofinite-zhu-trace.md), the [residual weight-block distinction](residual-zhu-weight-block.md), and the original mode-path factorization in [residual-trace-realization.md](residual-trace-realization.md#every-low-closed-word-is-an-actual-quotient-operator). It does not rerun the inner Euler argument of [euler-marked-source.md](euler-marked-source.md), assume residual holomorphicity, or replace the physical state source by an abstract Morita algebra.

## The full finite-object mode category

Put \(A=R/pR\), choose \(N\geq n\), and choose the actual cofinite quotient \(B=B_M\) with \(2pM>N\). Its protected grades are

\[
W_m=S_m/pS_m=B_m,\qquad 0\leq m\leq N.
\tag{1}
\]

They are finite free \(A\)-modules with their original mode actions. Retain the universal \(A\)-linear category \(\mathcal C_N\) with objects \(0,\ldots,N\) and

\[
\mathcal C_N(s,r)=\mathsf A_{r,s}(B).
\tag{2}
\]

Composition is actual universal mode multiplication. In particular,

\[
\mathcal C_N(m,m)=A_m(B).
\]

The arbitrary-ring envelope definition and composition maps are given in [Griffin, arXiv:2607.05584v1, §4.3](https://arxiv.org/html/2607.05584v1#S4.SS3). The full universal transition objects are used here. No identification with a physical matrix image, strong vacuum unit, or state-quotient presentation of every off-diagonal bimodule is assumed.

The original action is an \(A\)-linear functor

\[
\rho:\mathcal C_N\longrightarrow\operatorname{Proj}(A),
\qquad m\longmapsto W_m.
\tag{3}
\]

Every arrow acts by the complete original mode word. Intermediate energies of such a word are not projected to the interval \(0,\ldots,N\). The quotient comparison concerns its endpoints, as in the cited source.

The category keeps every residual module channel. The functor (3) observes the particular original graded representation; its kernel is not discarded.

## The categorical trace and its finite presentation

The degree-zero and degree-one Hochschild terms are

\[
C_0(\mathcal C_N)=\bigoplus_{m=0}^{N}A_m(B),
\]

\[
C_1(\mathcal C_N)
=\bigoplus_{r,s=0}^{N}
\mathcal C_N(s,r)\otimes_A\mathcal C_N(r,s).
\tag{4}
\]

For \(u:s\to r\) and \(v:r\to s\), the boundary is

\[
b(u\otimes v)=(uv)_r-(vu)_s.
\tag{5}
\]

The categorical trace space is

\[
\operatorname{Tr}(\mathcal C_N)
=C_0(\mathcal C_N)/bC_1(\mathcal C_N).
\tag{6}
\]

This is the ordinary degree-zero Hochschild trace space. The standard category convention is [Keller, *Hochschild (co)homology and derived categories*, §2, equation (2.0.2)](https://webusers.imj-prg.fr/~bernhard.keller/publ/HochschildCohomologyAndDerivedCategories.pdf). All ring-level statements here follow directly from (4)–(5); no flatness-based identification of an uncorrected bar complex with higher absolute derived Hochschild homology is used.

The original categorical trace is

\[
\operatorname{tr}_{\Sigma}((a_m)_m)
=\sum_{m=0}^{N}\operatorname{Tr}_{W_m}\rho_m(a_m).
\tag{7}
\]

Rectangular matrix trace gives

\[
\operatorname{Tr}_{W_r}\rho(uv)
=\operatorname{Tr}_{W_s}\rho(vu),
\]

over the possibly nonreduced ring \(A\). Therefore (7) kills (5) and descends to (6).

Let \(x_n\) denote \([\omega]\) in the \(n\)-th diagonal corner, with zero in the other corners. Then

\[
\boxed{\operatorname{tr}_{\Sigma}([x_n])=nD\bmod pR.}
\tag{8}
\]

A cyclic trace can therefore retain the selected mark. The mark is placed in its original corner; the trace itself need not be artificially restricted to that corner.

The source is finite in exactly the degree relevant to this trace. Each diagonal algebra \(A_m(B)\) is finite over \(A\). Hence \(C_0\) is finite, and its submodule \(bC_1\) is finitely generated because \(A\) is Noetherian. Choose finitely many actual one-chains whose boundaries generate that whole image. They give a finite two-term presentation

\[
K^{\mathrm{fin}}
=\left[A^a\longrightarrow C_0(\mathcal C_N)\right]
\quad\text{with}\quad
H_0(K^{\mathrm{fin}})=\operatorname{Tr}(\mathcal C_N).
\tag{9}
\]

This preserves the complete boundary image and all diagonal module channels. It does not assert equality of higher homology or finite generation of every off-diagonal transition module. The full Hochschild complex remains the source for any higher question.

There is also a direct Hattori–Stallings interpretation. Let
\(\Gamma_N=\bigoplus_{r,s}\mathcal C_N(s,r)\), the finite-object category algebra, and let \(e_n\) be its object idempotent. The representable right module \(e_n\Gamma_N\) is finitely generated projective over \(\Gamma_N\), regardless of its projectivity over \(A\). Left multiplication by \(x_n\) has universal trace \([x_n]\in\Gamma_N/[\Gamma_N,\Gamma_N]\), identified with (6). Composing this universal trace with (7) gives (8). No projectivity of the original \(W_n\) as an \(A_n(B)\)-module is required.

## A Rees cyclic complex retaining the original powers of q

The character requires separate physical grades. Put \(\mathscr A=A[[q]]\). For a cyclic Hochschild chain whose successive objects are \(m_0,\ldots,m_\ell\), assign the weight

\[
w(m_0,\ldots,m_\ell)=\max\{m_0,\ldots,m_\ell\}.
\tag{10}
\]

A Hochschild face composes two adjacent arrows and deletes one object. Its resulting weight cannot increase. Define the Rees face by multiplying that ordinary face by

\[
q^{\,w(\text{chain})-w(\text{face})}.
\tag{11}
\]

All exponents are nonnegative. Cyclic rotation preserves \(w\), and a degeneracy inserts an identity at an already present object, also preserving \(w\). Thus the Hochschild and cyclic identities remain valid: for every composite of faces the exponents telescope to the same difference of endpoint weights. This defines an actual mixed complex over \(\mathscr A\), denoted \(C_\bullet^{q}(\mathcal C_N)\).

No Laurent coefficient or inverse of \(q\) occurs. In degree one, for \(r\geq s\),

\[
\boxed{
b_q(u\otimes v)=(uv)_r-q^{r-s}(vu)_s,
\qquad u:s\to r,\ v:r\to s.
}
\tag{12}
\]

For \(r<s\), the formula is \(q^{s-r}(uv)_r-(vu)_s\).

Its degree-zero evaluation is

\[
\operatorname{tr}_q((a_m)_m)
=\sum_{m=0}^{N}q^m\operatorname{Tr}_{W_m}\rho_m(a_m).
\tag{13}
\]

For (12), the two evaluated terms are both \(q^r\operatorname{Tr}_{W_r}\rho(uv)\). Hence (13) is a map of mixed complexes to \(\mathscr A\) in degree zero. In particular,

\[
\boxed{
\operatorname{tr}_q\!\left(\sum_m1_m\right)
=P(q)\bmod q^{N+1},
\qquad
\operatorname{tr}_q\!\left(\sum_mx_m\right)
=\Theta P(q)\bmod q^{N+1},
}
\tag{14}
\]

with coefficients in \(A\), and

\[
[q^n]\operatorname{tr}_q(x_n)=nD\bmod pR.
\tag{15}
\]

As before, \(C_0^q\) is finite over the Noetherian ring \(\mathscr A\), so the complete image of \(b_q:C_1^q\to C_0^q\) has finitely many generators. The degree-zero Rees trace space has a finite presentation with actual return-boundary columns. This conclusion does not require a new finiteness theorem for the off-diagonal Hom modules.

The \(q\)-weights in (12) are essential. They preserve the ordinary physical integer grading, even where distinct grades have equal \(L_0\)-eigenvalues modulo \(p\).

## The literal holomorphic witness is an actual cyclic boundary relation

Retain a literal original-state witness

\[
\alpha\omega=\sum_i u_i\circ_0v_i,
\qquad 0\ne\alpha\in R.
\tag{16}
\]

Write \(\bar\alpha\) for its image in \(A\). For \(r=n-s\), define the actual mode-transition arrows

\[
U_{i,s}:r\longrightarrow n,\quad
U_{i,-s}:n\longrightarrow r,
\]

and similarly \(V_{i,\pm s}\), using the energy-indexed modes of the original witness fields. They are the full universal transition classes, not merely their physical matrix images.

The balanced-circle mode identity gives the equality in the \(n\)-th universal corner

\[
\bar\alpha x_n
=\sum_i\sum_{s=1}^{n}
s\left(U_{i,s}V_{i,-s}-V_{i,s}U_{i,-s}\right).
\tag{17}
\]

This identity is valid on every admissible module in relative grade \(n\), hence in the universal higher-Zhu corner. It retains both return directions. Define the finite actual one-chain

\[
\mathsf c_\alpha
=\sum_i\sum_{s=1}^{n}
s\left(
U_{i,s}\otimes V_{i,-s}
-
V_{i,s}\otimes U_{i,-s}
\right),
\tag{18}
\]

and the reversed lower loop

\[
K_{i,s}
=V_{i,-s}U_{i,s}-U_{i,-s}V_{i,s}
\in A_{n-s}(B).
\]

Then (5) and (12) give

\[
\boxed{
b\mathsf c_\alpha
=\bar\alpha x_n-\sum_{i,s}s(K_{i,s})_{n-s},
}
\tag{19}
\]

\[
\boxed{
b_q\mathsf c_\alpha
=\bar\alpha x_n-\sum_{i,s}s q^s(K_{i,s})_{n-s}.
}
\tag{20}
\]

Applying the genuine cyclic trace to (20) yields exactly

\[
q^n\bar\alpha nD
=q^n\sum_{i,s}
s\,\operatorname{Tr}_{W_{n-s}}\rho(K_{i,s}).
\tag{21}
\]

Every lower-grade term therefore contributes at the selected power \(q^n\). The Rees construction retains the original coefficient; it supplies no cancellation of the reversed-loop sum or of a nonunit \(\bar\alpha\).

## The relative quotient and its exact trace obstruction

Let \(\mathcal D\) be the full subcategory on objects \(0,\ldots,n-1\), and first take \(N=n\). The inclusion of its Hochschild mixed complex is split on each chain module by the object indices. The relative cone consequently has degree-zero homology

\[
\operatorname{Tr}(\mathcal C_n,\mathcal D)
=
\frac{C_0(\mathcal C_n)}
{bC_1(\mathcal C_n)+C_0(\mathcal D)}.
\tag{22}
\]

The same formula holds for the Rees complex with \(b_q\). These quotients are finite presented by the argument after (9). No assertion about excision or higher absolute Hochschild homology is needed.

Equation (20) becomes a relative boundary for \(\bar\alpha x_n\). But the original cyclic trace does not descend to this relative quotient: already \(\operatorname{tr}_q(1_0)=1\). Quotienting its coefficient target by the image of the deleted subcategory would give the zero module. In particular, this relative boundary cannot be evaluated by the original nonzero scalar trace.

Trying instead to retain only the critical trace has an exact noncentral condition. For \(r,s\), define the original return-trace ideal

\[
I_{rs}
=
\left\langle
\operatorname{Tr}_{W_r}\rho(uv):
u:s\to r,\ v:r\to s
\right\rangle_A.
\tag{23}
\]

Rectangular trace cyclicity gives \(I_{rs}=I_{sr}\). Each ideal is finitely generated, since \(A\) is Noetherian; its generators are actual retained return traces.

For weights \(w_0,\ldots,w_N\in A\), define

\[
\ell_w((a_m)_m)=\sum_m w_m\operatorname{Tr}_{W_m}\rho_m(a_m).
\]

Its exact boundary is

\[
\ell_w b(u\otimes v)
=(w_r-w_s)\operatorname{Tr}_{W_r}\rho(uv).
\]

Therefore

\[
\boxed{
\ell_w\text{ is categorical cyclic}
\quad\Longleftrightarrow\quad
(w_r-w_s)I_{rs}=0\text{ for every }r,s.
}
\tag{24}
\]

The same criterion holds for Rees-weighted functionals
\(\sum_m w_mq^m\operatorname{Tr}_{W_m}\), after scalar extension: their boundary acquires only the common factor \(q^{\max(r,s)}\), which cannot annihilate a nonzero coefficient.

For \(N=n\), the isolated critical row has \(w_n=1\), \(w_m=0\) for \(m<n\). Thus its relative cyclic descent requires

\[
\boxed{I_{nr}=0\qquad(0\leq r<n).}
\tag{25}
\]

Equivalently, the ordinary relative trace space (22) is

\[
\frac{A_n(B)}
{[A_n(B),A_n(B)]
+\sum_{r<n}\mathsf A_{n,r}(B)\mathsf A_{r,n}(B)},
\tag{26}
\]

and the original critical trace descends exactly when it annihilates every displayed return ideal. Equation (25) is stronger than cancellation of the particular weighted sum in (21).

This also explains why extracting a \(q^n\) coefficient does not repair the relative argument. The genuine functional \([q^n]\operatorname{tr}_q\) sees the lower component \(q^sK_{i,s}\) in (20), since \(s+(n-s)=n\). Deleting that component removes its exact selected contribution.

## An actual return excludes blanket relative descent

There is a uniform original mode calculation for the return through grade \(m-1\). Put

\[
T_m=\operatorname{Tr}_{S_m}(L_{-1}L_1).
\]

Rectangular trace and \([L_1,L_{-1}]=2L_0\) give

\[
T_m=T_{m-1}+2(m-1)\dim V_{m-1},
\]

hence

\[
\boxed{T_m=2\sum_{j=0}^{m-1}j\,\dim V_j.}
\tag{27}
\]

This uses the complete original matrices; no pairing or projection of intermediate modes is inserted.

The already accepted eligible central-charge-forty-eight example has \(\dim V_1=248\), as recorded in [the original boundary calculation](cofinite-selected-evaluation.md#one-actual-boundary-against-a-stronger-conclusion). At its critical grade \(n=2\),

\[
T_2=496\equiv1\pmod3.
\tag{28}
\]

Thus the actual ideal \(I_{2,1}\) contains a unit after reduction at three. The isolated critical trace cannot descend through a relative quotient deleting grade one. In the Rees source the corresponding boundary is

\[
(L_{-1}L_1)_2-q(L_1L_{-1})_1.
\]

Its genuine trace is zero, while its two summands each contribute \(496q^2\). This accepted example is used only to exclude the stronger trace-descent premise; no family divisibility scan or new audit is performed.

## The selected relation still needed

The positive construction is the finite degree-zero cyclic source (6)–(9), its actual Hattori–Stallings mark (8), and the Rees mixed complex (10)–(15). They retain all residual channels and the original character coefficients without inverting \(q\).

The finite holomorphic chain (18) supplies the exact relation (20), including every reversed return. An arithmetic advance would need an additional actual source relation whose remainder has zero original trace on the selected coefficient, with primitive coefficient on the mark. Deleting all lower returns is unavailable by (28), and the existing relation retains the possibly nonunit coefficient \(\bar\alpha\).

No ordinary inner Euler homotopy, abstract Morita trace, or quotient character is substituted for this requirement. The construction makes the noncentral trace comparison finite and explicit; it does not prove that the selected value vanishes.

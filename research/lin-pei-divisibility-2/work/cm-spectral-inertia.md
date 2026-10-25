# CM spectral inertia

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full for this task. This note identifies what the actual congruence representation and CM reciprocity control, states the missing spectral inertia datum needed by [selected spectral trace](selected-spectral-trace.md), and proves a local comparison between the spectral fibers at \(i\) and \(\rho\). The CM theorem controls the matrix-entry field and its conjugation action. It does not force the local spectral trace ideal to contain four or three. The comparison theorem shows that, below an explicit collision threshold, changing between these two CM points does not change individual spectral root fields or their inertia.

## Actual congruence and CM datum

Retain an actual strongly rational CFT-type conformal base \(U\), embedded in an eligible holomorphic host, with

\[
\operatorname{Rep}(U)\simeq
\mathcal C\boxtimes\mathcal C^{\mathrm{rev}},
\qquad c(U)=24n.
\tag{1}
\]

The paired matrix \(X(\tau)\) consists of the actual ordinary module characters, in the dual labeling on the second factor. Choose a linear modular normalization \(R_\gamma\) of the factor representation; its scalar normalization cancels in the paired action

\[
X(\gamma\tau)=R_\gamma X(\tau)R_\gamma^{-1}.
\tag{2}
\]

The earlier [spectral theorem](paired-character-spectral-integrality.md) gives

\[
F_U(T,j)=\det(T-X(\tau))\in\mathbb Z[j,T].
\tag{3}
\]

The actual pairing endpoints over \(U^{\otimes k}\) and their eligibility remain those of that note. Their existence is used when a selected trace is interpreted as a combination of critical graded dimensions; the present local-field argument does not construct a base or a new endpoint.

The congruence theorem supplies a level \(N\) for the ordinary characters and cyclotomic modular matrices. Enlarge \(N\) to a common level for the factor representation and to a multiple of six if needed. Each entry of \(X\) belongs to the modular function field \(\mathcal F_N\) of level \(N\), with Fourier coefficients in \(\mathbb Q(\zeta_N)\); here those coefficients are actually integers. These uses are within [Dong–Lin–Ng, arXiv:1201.6644v7, Theorems I and II](https://arxiv.org/pdf/1201.6644v7#page=2).

For

\[
z=i\quad\text{or}\quad
z=\rho=(-1+\sqrt{-3})/2,
\qquad K_z=\mathbb Q(z),
\tag{4}
\]

let \(K_z(N)\) be the ray class field of modulus \(N\mathcal O_{K_z}\). The entries have no pole at \(z\). CM theory therefore gives

\[
\boxed{X(z)\in M_s(K_z(N)).}
\tag{5}
\]

We use the modular-function field action and CM-value statement in [Gee–Stevenhagen, *Generating class fields using Shimura reciprocity*, Theorem 2 and §3](https://pure.uva.nl/ws/files/3264826/16630_UBA002000333_05.pdf#page=6). Both fields \(K_z\) have class number one, so the ray-class action can be represented by multiplication matrices from \((\mathcal O_{K_z}/N\mathcal O_{K_z})^\times\), modulo units.

## The actual CM orbit is a conjugation orbit

There is a useful strengthening of (5). Use the standard right action of \(\operatorname{GL}_2(\mathbb Z/N)\) on \(\mathcal F_N\). For

\[
\delta_a=\begin{pmatrix}1&0\\0&a\end{pmatrix},
\tag{6}
\]

its action applies \(\zeta_N\mapsto\zeta_N^a\) to Fourier coefficients and leaves the formal parameter \(q^{1/N}\) fixed. Thus the actual rational Fourier coefficients give

\[
X^{\delta_a}=X
\tag{7}
\]

entrywise as modular functions.

Let \(\sigma\in\operatorname{Gal}(K_z(N)/K_z)\). Shimura reciprocity expresses its action on the values by a matrix \(g_\sigma\in\operatorname{GL}_2(\mathbb Z/N)\), with inversion of \(g_\sigma\) depending on the Artin convention. Fix either convention consistently and write

\[
g_\sigma=\delta_{\det g_\sigma}\,h_\sigma,
\qquad h_\sigma\in\operatorname{SL}_2(\mathbb Z/N).
\tag{8}
\]

Lift \(h_\sigma\) to the modular group. The right-action rule, (7), and the actual paired covariance (2) give

\[
\boxed{
X(z)^\sigma
=R_{h_\sigma}X(z)R_{h_\sigma}^{-1}.
}
\tag{9}
\]

Scalar ambiguity in the factor matrix cancels. Its cyclotomic entries lie in \(K_z(N)\), since constant functions in \(\mathcal F_N\) also have their CM values there. No assertion that \(\sigma\mapsto R_{h_\sigma}\) is an ordinary linear representation is needed.

Equation (9) is a statement about actual character values, using their rational Fourier coefficients. It is stronger than merely knowing that the entries are algebraic. It identifies the entire ray-class orbit of the matrix up to modular conjugation.

It still gives an unordered spectral set. A root of the characteristic polynomial need not lie in the matrix-entry field, and a root that does lie there can belong to a proper subfield with much smaller inertia. Similarity of the matrices in (9) does not label the individual eigenvalues.

The categorical Galois symmetry has a different domain. In the notation of [Dong–Lin–Ng, Theorem II(iii)](https://arxiv.org/pdf/1201.6644v7#page=3), the signed permutation \(G_\sigma\) on simple-object labels satisfies

\[
\sigma^2(R_\gamma)=G_\sigma R_\gamma G_\sigma^{-1}.
\tag{10}
\]

The simple-object permutation in (10) is not, without an additional argument, the local Galois permutation on the roots of \(F_U(T,j(z))\). Equations (9) and (10) do not supply that identification.

## The inertia datum required by the trace criterion

Here is an exact formulation of the missing arithmetic information. Let \(\theta\) be a nonzero product eigenvalue contributing to a selected tensor-permutation trace, with the integer coefficient \(B_\theta\) defined in [selected spectral trace](selected-spectral-trace.md#orbit-multiplicity). Fix \(p=2\) or \(3\). Let \(L/\mathbb Q_p\) be a finite Galois extension containing the CM matrix-entry field under the chosen embedding and all spectral roots. Set

\[
G=\operatorname{Gal}(L/\mathbb Q_p),\qquad
H_\theta=\operatorname{Stab}_G(\theta),\qquad
n_\theta=[G:H_\theta].
\tag{11}
\]

Let \(G_r\), \(r\ge0\), be its lower ramification groups, so \(G_0\) is inertia. Let \(o_r(\theta)\) be the number of \(G_r\)-orbits on \(G/H_\theta\). Define the conductor of this spectral permutation representation by

\[
a_\theta=
\sum_{r\ge0}
\frac{|G_r|}{|G_0|}
\bigl(n_\theta-o_r(\theta)\bigr).
\tag{12}
\]

The sum is finite. If \(e_\theta,f_\theta,d_\theta\) are respectively the ramification index, residue degree, and different exponent of \(\mathbb Q_p(\theta)/\mathbb Q_p\), the conductor–discriminant identity gives

\[
\boxed{
a_\theta=f_\theta d_\theta,
\qquad
\frac{a_\theta}{n_\theta}
=\frac{d_\theta}{e_\theta}.
}
\tag{13}
\]

The permutation formulation is recorded in [Kedlaya, *Mass formulas for local Galois representations*, Lemmas 3.3–3.4](https://arxiv.org/pdf/math/0511135v4#page=5). In (12), the fixed-space dimension of a permutation representation is its number of orbits. This makes the formula directly about spectral-root stabilizers rather than a matrix discriminant.

For completeness, (13) also follows by subtracting the Hilbert different sums for \(L/\mathbb Q_p\) and \(L/\mathbb Q_p(\theta)\), and using transitivity of the different. The latter groups are \(G_r\cap H_\theta\). Since \(G_r\) is normal in \(G\),

\[
o_r(\theta)
=n_\theta\frac{|G_r\cap H_\theta|}{|G_r|}.
\tag{14}
\]

Substituting (14) in (12) gives exactly the difference of those two different sums after multiplication by the residue degree.

Write \(b_\theta=v_p(B_\theta)\) and \(r_\theta=v_{\mathbb Q_p(\theta)}(\theta)\), with the latter valuation normalized to be one on a uniformizer. The trace-ideal bound from the previous note becomes

\[
v_p\!\left(
B_\theta\operatorname{Tr}_{\mathbb Q_p(\theta)/\mathbb Q_p}(\theta)
\right)
\ge
b_\theta+
\left\lfloor
\frac{r_\theta}{e_\theta}
+\frac{a_\theta}{n_\theta}
\right\rfloor.
\tag{15}
\]

For a unit spectral product and a \(p\)-unit coefficient, automatic divisibility of its entire integral field trace by \(p^s\) is equivalent to

\[
\boxed{a_\theta\ge s\,n_\theta.}
\tag{16}
\]

Thus the unit-root factor-four route requires \(a_\theta\ge2n_\theta\); the corresponding factor-three route requires \(a_\theta\ge n_\theta\). Merely having nontrivial inertia is insufficient. If the spectral field is tame, all terms with \(r\ge1\) vanish and

\[
a_\theta=n_\theta-o_0(\theta)<n_\theta.
\tag{17}
\]

Consequently a tame unit spectral block gives no automatic prime divisibility through its full trace ideal. A particular trace can still vanish by coefficient or residue cancellation; (16) concerns the whole integral trace ideal, not a necessary condition for one value.

CM reciprocity computes a quotient action on the matrix-entry field. Formula (12) requires the permutation \(G/H_\theta\): its kernel over that field may still permute spectral roots, and its stabilizer may absorb inertia already present in the CM field. The actual additional datum needed for the positive criterion is therefore a bound on these spectral inertia orbits, or a cancellation of the corresponding coefficients \(B_\theta\). The categorical label action alone does not give either.

## Quantitative comparison of the two CM fibers

The integral spectral polynomial gives a second, constructive result. Put

\[
f(T)=F_U(T,0),\qquad
g(T)=F_U(T,1728).
\tag{18}
\]

Their coefficients satisfy

\[
g-f\in1728\,\mathbb Z[T].
\tag{19}
\]

This coefficient congruence can compare individual local root fields, not just the total endpoint character values.

**Root-field comparison theorem.** Let \(p\) be a prime, let \(M>0\), and let \(f,g\in\mathbb Z_p[T]\) be monic of the same degree with \(g\equiv f\pmod{p^M}\). Suppose \(f\) is squarefree, and set

\[
D_p(f)=\max_{f(\alpha)=0}v_p(f'(\alpha)),
\tag{20}
\]

using the extension of \(v_p(p)=1\) to an algebraic closure. If

\[
M>2D_p(f),
\tag{21}
\]

there is a Galois-equivariant bijection between roots \(\alpha\) of \(f\) and roots \(\beta\) of \(g\) such that

\[
v_p(\beta-\alpha)\ge M-v_p(f'(\alpha)),
\qquad
\boxed{\mathbb Q_p(\beta)=\mathbb Q_p(\alpha).}
\tag{22}
\]

In particular, the two splitting fields are equal inside the chosen algebraic closure, and their root permutation representations, inertia actions, and individual field differents coincide.

To prove it, work first in \(\mathbb Q_p(\alpha)\). All roots of \(f\) are integral, so

\[
v_p(g(\alpha))\ge M,\qquad
v_p(g'(\alpha))=v_p(f'(\alpha)).
\tag{23}
\]

The strong Hensel inequality in (21) supplies a root \(\beta\) in that same field with the estimate in (22). The linear-polynomial case is immediate. In higher degree,

\[
v_p(f'(\alpha))
=\sum_{\alpha'\ne\alpha}v_p(\alpha-\alpha')
\ge
\max_{\alpha'\ne\alpha}v_p(\alpha-\alpha'),
\tag{24}
\]

so \(\beta\) is closer to \(\alpha\) than any other conjugate root is. If an embedding of \(\mathbb Q_p(\alpha)\) fixes \(\beta\) but moves \(\alpha\), applying it to \(\beta-\alpha\) and using the ultrametric inequality contradicts (24). Hence \(\mathbb Q_p(\alpha)=\mathbb Q_p(\beta)\). The Hensel neighborhoods for distinct roots are disjoint, and their definitions are Galois-invariant; this proves the bijection and all assertions following (22).

Apply the theorem to (18). Since \(v_2(1728)=6\) and \(v_3(1728)=3\), it gives

\[
\boxed{
\begin{array}{c|c}
p&\text{sufficient condition for identical local root fields at }i,\rho\\
\hline
2&D_2(F_U(T,0))<3\\
3&D_3(F_U(T,0))<3/2
\end{array}}
\tag{25}
\]

with squarefreeness retained. A simpler, somewhat stronger sufficient check is

\[
v_2(\operatorname{disc}f)<6
\quad\text{or}\quad
v_3(\operatorname{disc}f)<3,
\tag{26}
\]

respectively. Indeed, all root differences are integral, and \(2D_p(f)\le v_p(\operatorname{disc}f)\).

This comparison is bidirectional once the root bijection is constructed. In particular, outside a sufficiently deep spectral collision, the two CM points cannot introduce different individual spectral ramification. The fact that the CM fields \(\mathbb Q(i)\) and \(\mathbb Q(\rho)\) are different does not alter (25): the spectral root fields are over \(\mathbb Q_p\), and can be proper subfields of either matrix-entry extension.

For a tensor selection, the root matching also identifies the Galois action on color multiplicities and hence the color-orbit fields \(E^{\operatorname{Stab}(\mu)}\) used in the uncompressed formula (11) of [selected spectral trace](selected-spectral-trace.md#orbit-multiplicity). Their trace ideals are therefore preserved. Accidental equalities between different products of roots can change, so this does not assert that every smallest product field \(\mathbb Q_p(\theta_\mu)\) is preserved. Keeping the color-orbit field retains the correct trace multiplicity and avoids that extra claim.

The total selected character congruence between \(j=0\) and \(j=1728\) was already supplied by its integral polynomial in \(j\). The new information in (25) is the identification of local spectral fields and inertia; no stronger scalar congruence is being inferred from it.

## Exact boundary of the CM route

The [actual literal reverse-partner construction](perron-spectral-norm-obstruction.md#literal-reverse-partner) already gives a decisive obstruction to forcing spectral ramification from the modular category alone. Its character matrix has rank one, with sole nonzero eigenvalue

\[
P_W(j).
\tag{27}
\]

At either CM point this spectral value is a rational integer, regardless of the level or ray-class complexity of the individual module characters. This is an actual structural construction, not a formal counterexample to Lin–Pei. It shows why large matrix-entry fields or nontrivial categorical Galois permutations cannot be promoted to a universal lower bound in (16).

The [positive spectral deformation](positive-spectral-deformation.md) supplies a complementary formal obstruction to using polynomial-discriminant growth as a substitute for field ramification. Its affine modification preserves the actual modular representation and the conjugation property (9), while its local root fields can stay unchanged as the polynomial discriminant grows. Failure of (25) therefore permits a change of ramification but does not force one.

What remains is now explicit. A useful CM argument must identify the spectral-root stabilizers or their higher-inertia orbit counts strongly enough to establish (16), or prove a selected coefficient/residue cancellation in (15). The available categorical Galois theorem controls a different permutation set. The actual CM matrix conjugacy (9) and the fiber comparison (25) sharpen the arithmetic setting without supplying the missing universal bound.

No family scan, independent proof audit, new lattice-existence argument, status/result edit, or commit was performed.

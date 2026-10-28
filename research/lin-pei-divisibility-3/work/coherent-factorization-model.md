# What two all-genus sewing shadows forget

Updated 2026-10-28. This leaf exploration establishes two precise limitations on proposed all-genus arithmetic arguments. First, the entire coinvariant CohFT of a holomorphic VOA at fixed central charge is independent of its character. Second, a fully coherent positive two-dimensional TQFT can have a normalized integral algebra order and integral genus-one and genus-two amplitudes while its genus-three amplitude is a half-integer. Neither result constructs a VOA counterexample or extends a violating character to a system of holomorphic Teichmüller sections. The algebraic construction and its application below are author derivations awaiting independent review.

## The actual holomorphic CohFT is character-blind

Write \(r\) for the number of marked points, to distinguish it from the central-charge parameter \(n\). Let \(\Lambda_{g,r}=\det\mathbb E_{g,r}\) be the Hodge line bundle and \(\lambda=c_1(\Lambda_{g,r})\).

Damiolini–Gibney–Tarasca, [*Vertex algebras of CohFT-type*, arXiv:1910.01658v3, 22 February 2022](https://arxiv.org/html/1910.01658v3), §2.1, Theorem 1, Corollary 2, and §5.1 apply to the specified strongly rational class. Their vacuum coinvariant bundles have rank one in the holomorphic case and first Chern class \((c/2)\lambda\). Consequently, for \(c=24n\),

\[
\boxed{
\operatorname{ch}\mathbb V_{g,r}(V;V,\ldots,V)
=\exp(12n\lambda)
\quad\text{on }\overline{\mathcal M}_{g,r}.
}
\]

This conclusion concerns the bundles and their Chern characters; a vacuum partition section contains additional data. To see the collapse directly in their stable-graph expression, the only module label is \(V\), its lowest conformal weight is zero, every vertex rank is one, and each graph with an edge has the zero edge factor

\[
\frac{1-\exp(0\cdot(\psi_++\psi_-))}{\psi_++\psi_-}=0.
\]

Only the graph without edges survives. Thus neither positive-degree graded dimensions nor OPE coefficients remain in this CohFT.

The following is the exact scope of the obstruction. Any invariant formed exclusively from these Chern characters, tautological classes, their products, clutching or forgetful pullbacks and pushforwards, and intersection numbers depends on \(n\), but not on \(D=\dim V_n\). Consequently, it cannot distinguish two proposed characters of the same central charge by their residue of \(D\). This excludes deriving the target from that cohomological shadow alone. It does not exclude a calculation retaining a partition section, its jets, an actual state insertion, or a state-dependent K-theory class.

## A direct rank-one model in every genus

The same limitation can be established without any VOA reconstruction theorem. Fix \(\alpha\in\mathbb C\), take the one-dimensional state space \(H=\mathbb C\mathbf1\) with \(\eta(\mathbf1,\mathbf1)=1\), and put

\[
\Omega^{(\alpha)}_{g,r}(\mathbf1^{\otimes r})
=\exp(\alpha\lambda)
\in H^{\mathrm{even}}(\overline{\mathcal M}_{g,r};\mathbb C).
\]

The exponential is finite in each cohomology ring. This is a unital semisimple CohFT for every \(\alpha\).

* For a separating clutching map, the pulled-back Hodge bundle is the direct sum of the two Hodge bundles. Therefore \(\lambda\) pulls back to \(\lambda_1+\lambda_2\), and the exponential factors.
* For a nonseparating clutching map, the pulled-back Hodge bundle is an extension of the lower-genus Hodge bundle by a trivial line. Its first Chern class is therefore the lower-genus \(\lambda\), exactly as required by contraction with the one-dimensional inverse metric.
* Forgetting a marking pulls back the Hodge bundle, and \(\mathbb E_{0,r}=0\), giving the unit and genus-zero normalization axioms.

Taking \(\alpha=12n\) gives the actual holomorphic VOA CohFT above. Taking other complex values still gives a coherent theory, so the cohomological sewing axioms themselves do not impose arithmetic conditions on the coefficient \(\alpha\). For example, \(\int_{\overline{\mathcal M}_{1,1}}\lambda=1/24\) follows by taking the \(t^2\) coefficient of [Faber–Pandharipande, *Hodge integrals, partition matrices, and the \(\lambda_g\) conjecture*, equation (4)](https://annals.math.princeton.edu/wp-content/uploads/annals-v157-n1-p03.pdf). It gives

\[
\int_{\overline{\mathcal M}_{1,1}}
\bigl[\Omega^{(\alpha)}_{1,1}\bigr]_{2}
=\frac{\alpha}{24}.
\]

This is a cohomological intersection, not the Euler characteristic of an integral index problem. No integrality follows merely from the fact that the CohFT exists for all genera. In particular, at \(\alpha=12n\) the displayed number is \(n/2\).

At genus one, every proposed normalized form \(f\in H^0(\overline{\mathcal M}_{1,1},\Lambda^{12n})\) lives in the same Hodge line; its choice does not change this CohFT. Hence a violating formal character such as \(j^n+6\), with odd \(n\), is not rejected by any of these Chern-class tests. This sentence does **not** assert that \(f\) extends to all-genus partition sections.

## A positive integral seed with a fractional genus-three amplitude

Here is an explicit model showing that coherent contraction of one fixed algebra in every genus does not repair inverse-metric denominators. It is stronger than choosing an isolated correlator: every amplitude below is generated by the same multiplication, unit, counit, and coevaluation.

Let

\[
A=\mathbb Q^6=\bigoplus_{i=1}^6\mathbb Q e_i,
\qquad e_i e_j=\delta_{ij}e_i,
\qquad 1=\sum_i e_i.
\]

Define the counit \(\varepsilon\) by the positive weights

\[
(\ell_1,\ldots,\ell_6)
=\left(\frac1{20},\frac1{20},\frac1{20},\frac1{20},
\frac2{15},\frac23\right),
\qquad \varepsilon(e_i)=\ell_i.
\]

The invariant pairing is \(B(a,b)=\varepsilon(ab)\). It is nondegenerate and positive definite on \(A\otimes\mathbb R\); after complexification, coordinatewise conjugation gives the positive Hermitian form \(\varepsilon(\overline a b)\). The sphere normalization is

\[
B(1,1)=\varepsilon(1)
=\frac4{20}+\frac2{15}+\frac23=1.
\]

There is an explicit integral algebra order containing the unit:

\[
L=\mathbb Z1\oplus\bigoplus_{i=1}^4\mathbb Z x_i\oplus\mathbb Z y,
\qquad x_i=20e_i,\quad y=15e_5.
\]

Its products satisfy

\[
x_i^2=20x_i,\quad y^2=15y,\quad
x_ix_j=0\ (i\ne j),\quad x_i y=0.
\]

Furthermore,

\[
B(1,x_i)=1,\quad B(1,y)=2,\quad
B(x_i,x_j)=20\delta_{ij},\quad
B(y,y)=30,\quad B(x_i,y)=0.
\]

Thus multiplication, the unit, the counit, and the normalized positive pairing are integral on \(L\). In the displayed basis its Gram determinant is

\[
\det B_L
=20^4\cdot30
\left(1-\frac4{20}-\frac4{30}\right)
=20^5,
\]

so the integral pairing is not perfect.

Define the coevaluation and handle element by

\[
\Delta(e_i)=\ell_i^{-1}e_i\otimes e_i,
\qquad
h=m\Delta(1)=\sum_i\ell_i^{-1}e_i.
\]

The commutative Frobenius identities hold componentwise. They generate an oriented two-dimensional TQFT in every genus. A connected genus-\(g\) surface with inserted elements \(a_1,\ldots,a_r\) has amplitude

\[
Z_{g,r}(a_1,\ldots,a_r)
=\varepsilon(a_1\cdots a_r h^g).
\]

This formula verifies both sewing operations directly. Sewing two insertions with \(B^{-1}=\sum_i\ell_i^{-1}e_i\otimes e_i\) adds one factor of \(h\); sewing two connected components multiplies the componentwise coefficients and contracts one factor of \(\ell_i\). Associativity and the idempotent rule make any order of such operations agree. There are no independently selected higher-genus amplitudes.

For closed surfaces,

\[
Z_g=\varepsilon(h^g)=\sum_i\ell_i^{1-g}.
\]

In particular,

\[
\boxed{
Z_0=1,\qquad
Z_1=6,\qquad
Z_2=89,\qquad
Z_3=\frac{3317}{2}.
}
\]

The half-integer follows from

\[
Z_3=4\cdot20^2+\left(\frac{15}{2}\right)^2
+\left(\frac32\right)^2
=1600+\frac{117}{2}.
\]

The genus-one amplitude is the categorical trace of the identity, hence the integer \(\dim A=6\). The genus-two amplitude is integral as well, and \(Z_1\equiv2\pmod4\), while the next handle power gives a half-integer. This mirrors the shape of the remaining parity issue without identifying the TQFT amplitude with the VOA's critical cubic.

## What this construction settles

The rank-six model disproves the implication

\[
\begin{gathered}
\text{positive normalized nondegenerate pairing, an integral algebra order,}\\
\text{one fixed associative multiplication, coherent sewing in every genus,}\\
\text{and integer closed amplitudes through genus two}
\end{gathered}
\quad\Longrightarrow\quad
Z_3\in\mathbb Z.
\]

The algebra is finite dimensional, so convergence and finite-dimensionality do not remove this failure. Its coevaluation lies over \(\mathbb Q\), exactly where the nonperfect integral pairing allows denominators. Positivity is also insufficient.

The model is **not** a VOA: it has no Virasoro action, no positive-energy grading with a one-dimensional degree-zero space, no complex analytic dependence on a curve, and no character \(j^n+6\). It is also not the rank-one fusion TQFT of a holomorphic VOA. Therefore it rules out only an inference using the displayed general sewing premises; it does not rule out a VOA-specific all-genus identity.

The scalar-handle condition has a further obstruction. If \(h=t1\), then \(\varepsilon(1)=1\) and \(Z_1=\dim A\) force \(t=\dim A\in\mathbb Z\), hence \(Z_g=t^g\). If the algebra's underlying space were literally \(V_n\) and multiplication by its handle were the actual critical operator \(A_n=(nD/12)I\), this would give

\[
\frac{nD}{12}=D.
\]

For \(D>0\), such an identification therefore forces \(n=12\). It is too strong to hold universally. Allowing \(\varepsilon(1)=s\) instead gives \(D=\varepsilon(h)=ts\), so matching \(t=nD/12\) requires \(s=12/n\). This relaxation returns the arithmetic issue through the sphere normalization; scalarity by itself no longer yields integrality. The constructed handle is not scalar, and the distinction between an arbitrary contraction and the VOA critical operator must remain explicit.

The two limitations point to the same requirement. The rank-one coinvariant CohFT forgets \(D\), whereas the positive Frobenius model retains honest coherent multiplication but still permits scalar denominators. A successful general argument must retain extra structure that connects the actual graded VOA OPE to an integral scalar or index. Passing only to fusion ranks, Hodge Chern classes, or an arbitrary positive Frobenius sewing theory does not provide that connection. The existence problem for coherent holomorphic Teichmüller partition sections remains open on this branch.

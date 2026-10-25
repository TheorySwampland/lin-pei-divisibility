# Current sewing and the elliptic divisor

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full for the continuation from `6eb1618`. This note gives an actual OPE constraint that is absent from the [positive spectral deformation](positive-spectral-deformation.md), and a finite higher-genus way to detect the missing constraint. A level-one \(E_8\) current factor forces an elliptic zero of the character. More generally, its multiplicity bounds that zero's order. Current-only sewing coefficients through an explicit finite genus determine the multiplicity, even when the conformal weight at which the formal character changes is arbitrarily large.

The result excludes retaining the stabilized endpoint's current products or specified sewing data while making the formal deformation. It does not exclude a hypothetical realization with different current products. No new VOA family check or general higher-genus integrality assertion is involved.

## The actual current algebra

Let \(V\) be in the target class, with central charge \(24n\), character \(P_V(j)\), and \(d=\dim V_1\). Use the current pairing

\[
\kappa(a,b)\mathbf1=a_1b,
\qquad [a,b]=a_0b.
\tag{1}
\]

The weight-one algebra is reductive, and its simple ideals generate positive integral-level affine VOAs. In particular,

\[
V_1=\mathfrak z\oplus\bigoplus_t\mathfrak g_t^{\oplus m_t},
\qquad
\kappa|_{\mathfrak g_t}=k_t(\ ,\ )_t,
\qquad k_t\in\mathbb Z_{>0},
\tag{2}
\]

where the normalized form has long roots of length two, and the index \(t\) distinguishes the pair \((\mathfrak g_t,k_t)\). These conclusions require no unitarity assumption. The precise source is [Dong–Mason, Theorem 3.1 and Corollary 4.3](https://arxiv.org/html/math/0601569).

Let

\[
e(V)=m_{(E_8,1)}.
\tag{3}
\]

The generated subalgebra is
\(A=V_{E_8}^{\otimes e(V)}\), with its Sugawara conformal vector. It is regular and holomorphic. Regularity of the positive-definite lattice VOA follows from [Dong–Li–Mason](https://arxiv.org/abs/q-alg/9508018). Its only irreducible module is itself because the \(E_8\) lattice is unimodular.

## Actual multiplication forces an elliptic divisor

Put \(C=\operatorname{Com}(A,V)\). Since every weak \(A\)-module is a sum of copies of \(A\), the evaluation map gives

\[
\boxed{V\cong A\otimes C.}
\tag{4}
\]

Here the statement includes the vertex product and the conformal vector. To see the distinction from a character factorization, decompose \(V\) as an \(A\)-module and take its vacuum multiplicity space. This space is precisely the simultaneous kernel of the nonnegative \(A\)-modes, hence the commutant. The unique \(A\)-intertwining type \(\binom A{A\ A}\) makes the product factor through the ordinary product of \(A\) and a product on that multiplicity space. Equivalently, the map \(a\otimes u\mapsto a_{-1}u\) is the usual commuting-subalgebra map and is an isomorphism on the displayed module decomposition. The Sugawara vector and its difference from \(\omega_V\) give the two conformal vectors.

The multiplicity space has nonnegative integral grading and finite-dimensional grades: its \(A\)-weight is zero, so its conformal weight equals its original \(V\)-weight. Its graded dimensions are bounded by those of \(V\). Thus its character converges and is holomorphic on the upper half-plane. This observation alone is enough below; no independent coset-rationality theorem is needed.

The lattice character yields

\[
P_V(j(\tau))
=\left(\frac{E_4(\tau)}{\eta(\tau)^8}\right)^{e(V)}Z_C(\tau).
\tag{5}
\]

At \(\rho=e^{2\pi i/3}\), \(E_4\) has a simple zero, \(\eta\) has none, and \(j=E_4^3/\Delta\) has a zero of order three. Consequently

\[
\boxed{
3\operatorname{ord}_{j=0}P_V\ge e(V),
\qquad
j^{\lceil e(V)/3\rceil}\mid P_V(j).
}
\tag{6}
\]

The divisibility in (6) is in \(\mathbb Z[j]\), since \(P_V\) has integral coefficients. In particular,

\[
\boxed{
e(V)>0\Longrightarrow P_V(0)=0
\Longrightarrow 24\mid\dim V_n.
}
\tag{7}
\]

The second implication uses the already established integral-polynomial identity \([q^0]P(j)\equiv P(0)\pmod{24}\). A single level-one \(E_8\) factor suffices; it is unnecessary to assume a complete central-charge-24 factor at the outset. Its complementary character contributes the additional elliptic vanishing required by the scalar modular transformation law.

## The current sewing invariant

We next express the multiplicity in (3) through actual closed sewing data. This will remove an explicit current-algebra identification from the hypothesis of the comparison.

For a simple complex Lie algebra \(\mathfrak g\), choose generators \(t^a\) orthonormal for its normalized form, acting in the adjoint representation, and define

\[
Q_{\mathfrak g}=\sum_a t^a\otimes t^a
\quad\text{on }\mathfrak g\otimes\mathfrak g,
\qquad
\xi_\ell(\mathfrak g,k)
=\frac{\operatorname{Tr}(Q_{\mathfrak g}^{\ell})}
{\dim\mathfrak g\;k^{\ell}}.
\tag{8}
\]

For a tuple \(\boldsymbol\ell=(\ell_1,\ldots,\ell_r)\) with every \(\ell_i\ge2\), define

\[
I_{\boldsymbol\ell}(V)
=\sum_t m_t\dim\mathfrak g_t
\prod_{i=1}^r\xi_{\ell_i}(\mathfrak g_t,k_t),
\qquad I_\varnothing(V)=d.
\tag{9}
\]

These are basis-independent contractions of actual current zero-mode traces with inverse copies of \(\kappa\). They need not be integers. For their sewing interpretation, take one central torus and \(r\) outer tori, joining outer torus \(i\) to the central one by \(\ell_i\) nodes. Select weight one on every node and weight one in every torus trace, and extract the current zero modes by contour residues. The resulting contraction, expressed with \(\kappa\) on the edges, is (9). If the invariant state form is normalized by \(B(\mathbf1,\mathbf1)=1\), then \(B|_{V_1}=-\kappa\); converting each inverse-form edge to this convention contributes the known sign \((-1)^{\sum_i\ell_i}\). This universal sign has no effect on comparing two endpoints. The graph has genus

\[
g=1+\sum_i\ell_i.
\tag{10}
\]

This is the current degeneration construction in [Gaberdiel–Volpato, §5.1, equations (5.3)–(5.10)](https://arxiv.org/html/0903.4107). Each inner or outer current trace lies wholly in one simple summand, which gives the product in (9). Abelian currents act trivially on \(V_1\), so they contribute only to \(I_\varnothing\). The construction is an identity of finite coefficient contractions; it does not require an integral sewing model or positivity of the full VOA form.

## Ten Casimir coordinates suffice

**Lemma.** The ten numbers

\[
x(\mathfrak g,k)
=\bigl(\xi_2(\mathfrak g,k),\ldots,\xi_{11}(\mathfrak g,k)\bigr)
\tag{11}
\]

distinguish all pairs consisting of a simple complex Lie algebra and a positive level. None equals the zero vector.

**Proof.** The adjoint-square Casimir spectrum has at most five distinct nonzero eigenvalues. It has a unique positive eigenvalue, namely \(2\), and its nonzero eigenvalue set distinguishes the simple Lie algebra. These facts, with the usual identifications among low-rank types, are recorded explicitly in [Gaberdiel–Volpato, §5.2.2, Table 6](https://arxiv.org/html/0903.4107).

Suppose two pairs have equal (11). Their normalized spectral measures are

\[
\nu_{\mathfrak g,k}
=\frac1{\dim\mathfrak g}
\sum_{\lambda\ne0}
\dim\ker(Q_{\mathfrak g}-\lambda)\,
\delta_{\lambda/k}.
\tag{12}
\]

Their difference is supported on at most ten distinct nonzero numbers \(u_1,\ldots,u_b\). Equality of (11) gives

\[
\sum_{a=1}^b c_a u_a^\ell=0,
\qquad \ell=2,\ldots,11.
\tag{13}
\]

The first \(b\) equations are an invertible Vandermonde system after multiplying column \(a\) by \(u_a^2\). Hence all \(c_a\) vanish. The two nonzero spectral supports agree. Their unique positive values \(2/k\) identify \(k\), and the remaining support identifies \(\mathfrak g\). Finally \(\xi_2>0\), because the normalized Casimir eigenvalues are real and some are nonzero. This proves the lemma. The omission of the zero eigenvalue is deliberate: no zeroth moment is required to distinguish the simple types. \(\square\)

The finite range in (11) follows from the support bound; no upper bound on the possible affine level is used.

## A uniform finite genus bound

Associate to \(V\) the finite measure on \(\mathbb R^{10}\)

\[
\mu_V=(\dim\mathfrak z)\delta_0
+\sum_t m_t\dim\mathfrak g_t\,
\delta_{x(\mathfrak g_t,k_t)}.
\tag{14}
\]

Equation (9) is exactly its multivariate moment formula, including the mass \(d\) for the empty tuple. Put

\[
R=\lfloor d/3\rfloor,
\qquad G(d)=22R+1.
\tag{15}
\]

There are at most \(R\) nonabelian simple summands, since each has dimension at least three. Thus the union of the supports of \(\mu_V\) and \(\mu_W\), for two VOAs with the same \(d\), has at most \(2R+1\) points; the possible zero atom is common.

**Finite sewing determination theorem.** If \(V\) and \(W\) have the same \(d\), and

\[
I_{\ell_1,\ldots,\ell_r}(V)
=I_{\ell_1,\ldots,\ell_r}(W)
\quad
\text{for }0\le r\le2R,
\quad2\le\ell_i\le11,
\tag{16}
\]

then their reductive current algebras, with the positive levels on every simple ideal, are isomorphic. In particular \(e(V)=e(W)\). Every coefficient needed in (16) occurs in genus at most \(G(d)\).

**Proof.** Let the distinct points in the union of the two supports be \(x_1,\ldots,x_b\), with \(b\le2R+1\). For every \(a\ne b'\), choose a coordinate on which \(x_a\) and \(x_{b'}\) differ. Multiplying the corresponding normalized linear factors constructs a polynomial \(p_a\) of ordinary degree at most \(b-1\) with

\[
p_a(x_a)=1,
\qquad p_a(x_{b'})=0\quad(b'\ne a).
\tag{17}
\]

The moments in (16) include every monomial of ordinary degree at most \(2R\). They therefore give
\(\int p_a\,d\mu_V=\int p_a\,d\mu_W\), proving equality of the mass at every atom. The lemma identifies the simple type and level at each nonzero atom, and division by \(\dim\mathfrak g_t\) recovers its multiplicity. The zero mass recovers the center dimension. A monomial of degree at most \(2R\) has weighted degree at most \(11(2R)\), with coordinate \(\xi_\ell\) assigned weight \(\ell\). Equation (10) proves the bound in (15). \(\square\)

This deliberately generous bound depends only on the current dimension, not on the central charge, a level denominator, or a prior list of candidate affine algebras. It identifies the complex current pairing on the center only up to isometry, which is all that a nondegenerate symmetric form of fixed dimension determines. No charge lattice or higher-weight representation content is recovered.

Combining (6) and the theorem gives a finite higher-sewing version of the divisor constraint: the mass of \(\mu_V\) at the level-one \(E_8\) point, divided by \(248\), is at most \(3\operatorname{ord}_{j=0}P_V\).

## Application to the positive deformation

Use the actual paired base, original pairing endpoint \(W\), and integer \(M\) of the [deformation note](positive-spectral-deformation.md). Take \(N=n+M>1\), and write

\[
W^{\mathrm{st}}=W\otimes V_{E_8}^{\otimes3M},
\qquad
Z_{W^{\mathrm{st}}}=j^M P_W(j),
\qquad
\widetilde P(j)=j^M P_W(j)+s.
\tag{18}
\]

The proposed character changes only the critical grade \(N\). In particular its current dimension equals that of \(W^{\mathrm{st}}\):

\[
d=\dim W_1+744M.
\tag{19}
\]

Nevertheless any eligible VOA \(\widetilde W\) with this proposed character would satisfy

\[
\widetilde P(0)=s>0,
\qquad e(\widetilde W)=0,
\qquad e(W^{\mathrm{st}})\ge3M.
\tag{20}
\]

The actual divisor theorem proves the middle equality. Thus every level-one \(E_8\) simple factor must disappear from the current OPE of a putative realization. This cannot be achieved by merely adding the advertised critical states to the stabilized VOA and retaining its current products.

There is also a finite closed-sewing witness. By (16), some tuple with \(r\le2\lfloor d/3\rfloor\) and \(2\le\ell_i\le11\) must satisfy

\[
\boxed{
I_{\ell_1,\ldots,\ell_r}(\widetilde W)
\ne I_{\ell_1,\ldots,\ell_r}(W^{\mathrm{st}}).
}
\tag{21}
\]

Its graph uses only weight-one internal states and weight-one torus trace coefficients, in genus at most \(G(d)\). Thus the high-grade character addition cannot be invisible to all low-weight higher-sewing contractions. This conclusion does not presume an identification between the two current spaces, an inclusion of one VOA into the other, or an integral invariant form.

The same statement holds endpoint by endpoint for the entire formal pairing tower. The actual stabilized \(k\)-copy endpoint contains \(V_{E_8}^{\otimes3Mk}\), whereas its formal replacement has value \(s^{c(\pi)}>0\) at \(j=0\). Its first changed conformal grade is at least \(N>1\), so the current dimensions still agree. Every possible actual replacement must eliminate all level-one \(E_8\) factors and alter at least one of the finite current sewing contractions above.

## Scope of the new obstruction

Equations (6), (16), and (21) are genuine consequences of actual multiplication and sewing. They supply an elliptic divisor and a finite witness that the positive genus-one deformation does not preserve the relevant higher data.

The added information is essential. The formal character matrix does not prescribe any current products or any of the invariants (9), and a representation category does not determine them. A hypothetical realization is free to have another reductive current algebra of the same dimension. The present argument neither excludes that possibility nor forces an \(E_8\) factor for an arbitrary eligible VOA. It therefore does not prove universal Lin–Pei divisibility or turn the formal deformation into a counterexample.

The useful target for a further comparison is now explicit: an actual endpoint construction that transports the finite current moments, or otherwise transports the mass at \(x(E_8,1)\), also transports the elliptic divisor. Genus-one permutation identities alone supply no such transport.

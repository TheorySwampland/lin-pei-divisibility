# Higher trace

Two results emerge from extending the conformal-projection route beyond first moments.

* An actual grading-preserving homomorphism from a standard Ashihara–Miyamoto Jordan VOA of rank at least two into a strongly rational VOA forces its deformation parameter to be an integer. The proof uses the incompatible growth rates of their characters, and requires no unitarity.
* At central charge 48 with \(V_1=0\), the next weight-two trace formula has an explicit weight-four primary correction. This correction is nonzero in an actual holomorphic VOA, so universal weight-four trace vanishing cannot be substituted for the missing arithmetic.

Both assertions passed a focused independent review. They do not prove the full Lin–Pei target. The first has an additional embedding hypothesis; the second identifies an obstruction to a proposed universal trace simplification.

## Integral Jordan parameter

Let \(\mathcal J=\operatorname{Sym}_k(\mathbb C)\), \(k\geq2\), and let \(V_{\mathcal J,r}\) be the standard Jordan VOA of central charge \(kr\) constructed by Ashihara–Miyamoto. Suppose there is a grading-preserving unital vertex-algebra homomorphism

\[
\phi:V_{\mathcal J,r}\longrightarrow V,
\tag{1}
\]

where \(V\) is strongly rational. The conformal vector of the source need not equal the ambient conformal vector; grading preservation is required. Then

\[
\boxed{r\in\mathbb Z.}
\tag{2}
\]

The construction is in [Ashihara–Miyamoto, Deformation of central charges, vertex operator algebras whose Griess algebras are Jordan algebras](https://arxiv.org/abs/0806.4308). [Niibori–Sagaki](https://arxiv.org/abs/0901.0841) prove that \(V_{\mathcal J,r}\) is simple exactly when \(r\notin\mathbb Z\). The required polynomial description and an independent proof of noninteger simplicity appear in §2 of [Zhao, Simplicities of VOAs associated to Jordan algebras of type \(B\) and character formulas for simple quotients](https://arxiv.org/html/1612.06048).

Here is a direct growth proof of (2). For \(r\notin\mathbb Z\), the source is simple, so its unital map (1) is injective. Its underlying vector space is the induced module

\[
M_r=U(\mathcal L_-)\mathbf1,
\]

where \(\mathcal L_-\) is abelian and has independent quadratic oscillator generators. Already one fixed oscillator color gives independent polynomial generators indexed by pairs \(1\leq a\leq b\), of weight \(a+b\). Hence, for real \(0<q<1\),

\[
\operatorname{ch}V_{\mathcal J,r}(q)
\geq
\prod_{N\geq2}(1-q^N)^{-\lfloor N/2\rfloor},
\tag{3}
\]

where \(\operatorname{ch}\) denotes the unshifted graded dimension. With \(q=e^{-t}\), the inequality \(-\log(1-x)\geq x\) gives

\[
\begin{aligned}
\log\operatorname{ch}V_{\mathcal J,r}(e^{-t})
&\geq\sum_{N\geq2}\lfloor N/2\rfloor e^{-tN}\\
&=\frac{e^{-2t}}{(1-e^{-t})^2(1+e^{-t})}
\sim\frac1{2t^2}.
\end{aligned}
\tag{4}
\]

By contrast, the finite vector of strongly rational VOA characters transforms under \(S\). Their convergent expansions at the opposite cusp have finitely many lowest exponents. Consequently

\[
\log\operatorname{ch}V(e^{-t})=O(t^{-1})
\qquad(t\downarrow0).
\tag{5}
\]

This upper bound does not require nonnegative lowest weights for every irreducible module: the finite set of lowest weights still gives a finite exponential bound. The modularity input is the usual rational, \(C_2\)-cofinite character theorem, as recorded in [Dong–Mason, Rational Vertex Operator Algebras and the Effective Central Charge](https://arxiv.org/html/math/0201318).

A grading-preserving injection makes the ambient character dominate the source coefficientwise, contradicting (4) and (5). Therefore \(r\) is integral.

This gives a mechanism by which higher VOA relations exclude continuously deformable local algebra data. It does not assert that an arbitrary Jordan subalgebra of a Griess algebra extends to the standard homomorphism (1). Such an extension requires control of products beyond the Griess multiplication. Nor does (2) imply that arbitrary primitive idempotents have integral spectra on the distinguished grade.

If the source conformal vector maps to the full ambient conformal vector and \(c=24n\), then \(kr=24n\) and (2) makes \(r\) a positive integer dividing \(24n\). This is a conditional restriction on a standard Jordan realization, not a classification of every VOA with a Jordan weight-two algebra.

## Modular freedom

For the remaining sections assume

\[
c=48,\qquad V_1=0,\qquad d=\dim V_2,
\]

and normalize the invariant bilinear form by \(B(\mathbf1,\mathbf1)=1\). For a homogeneous state \(a\), write

\[
Z(a,\tau)=\operatorname{Tr}_V o(a)q^{L(0)-2}.
\]

If \(u\in V_2\) is primary, \(Z(u,\tau)\) is a scalar modular form of weight two. Its potentially polar coefficients come from \(V_0\) and \(V_1\); both vanish. It is therefore holomorphic, and

\[
Z(u,\tau)=0.
\tag{6}
\]

Odd-weight primary one-point functions also vanish, by the action of \(-I\). In contrast, a primary \(p\in V_4\) has

\[
\boxed{Z(p,\tau)=\operatorname{Tr}_{V_2}o(p)\,E_4(\tau),}
\tag{7}
\]

because it has no polar terms and the space of holomorphic weight-four forms is \(\mathbb C E_4\). Its constant coefficient need not vanish.

The distinction persists at arbitrary central charge \(24n\). Once a primary insertion has even weight \(s\geq4\), adding a multiple of the normalized Eisenstein series \(E_s\) changes its constant coefficient without changing its principal part. This is a limitation of one-point modularity with fixed polar data, not a claim that every such modified function is realizable by a VOA.

## Quadratic correction

Let \(u,v\in V_2\) be primary. Let \(p(u,v)\) be the weight-four primary component of \(u_{-1}v\), after subtracting its vacuum Virasoro component and descendants of lower primary vectors. Then

\[
\boxed{
\operatorname{Tr}_{V_2}o(p(u,v))
=\operatorname{Tr}_{V_2}(u_1v_1)
+\frac{d+1440}{786}B(u,v).
}
\tag{8}
\]

Thus the complete primary one-point identity is

\[
Z(p(u,v),\tau)=
\left(\operatorname{Tr}_{V_2}(u_1v_1)
+\frac{d+1440}{786}B(u,v)\right)E_4(\tau).
\tag{9}
\]

The familiar Norton-style quadratic trace formula would set the left side to zero. The class-\(\mathcal S^4\) or conformal-design assumptions supporting that step are additional hypotheses; compare [Matsuo, Norton's trace formulae for the Griess algebra of a vertex operator algebra with larger symmetry](https://arxiv.org/html/math/0007169), Theorem 2.1, and [Höhn, Conformal designs based on vertex operator algebras](https://arxiv.org/html/math/0701626), §2.

### Projection calculation

For a general central charge \(c\), the vacuum Gram matrix at level four in the ordered basis \(L(-4)\mathbf1,L(-2)^2\mathbf1\) is

\[
G_4=
\begin{pmatrix}
5c&3c\\
3c&c(c+8)/2
\end{pmatrix}.
\tag{10}
\]

The primary commutator

\[
[L(m),u_j]=(m+1-j)u_{m+j}
\]

gives \(L(4)(u_{-1}v)=6B(u,v)\mathbf1\) and \(L(2)^2(u_{-1}v)=8B(u,v)\mathbf1\). Solving (10) therefore gives the vacuum projection

\[
B(u,v)\left(
\frac6{5c+22}L(-4)\mathbf1+
\frac{44}{c(5c+22)}L(-2)^2\mathbf1
\right).
\tag{11}
\]

At \(c=48\), the vacuum level-four form and the required descendant forms of primary weights two and three are nondegenerate. In particular, the weight-two-primary level-two Gram matrix is

\[
\begin{pmatrix}32&12\\12&40\end{pmatrix},
\]

with determinant 1136. This justifies the low-weight primary decomposition used in (8); no global semisimplicity assertion for the full Virasoro restriction is needed.

On \(V_2\), normal ordering gives

\[
\operatorname{Tr}o(u_{-1}v)
=\operatorname{Tr}(u_1v_1)+2B(u,v)
+\operatorname{Tr}(v_2u_0).
\tag{12}
\]

Since \(v_2V_2\subseteq V_1=0\), the last term is a commutator trace computed using

\[
[v_2,u_0]=(v_0u)_2+2(v_1u)_1.
\]

The difference \(v_0u-\tfrac12L(-1)(v_1u)\) is primary of weight three. Its zero-mode trace vanishes, so

\[
\operatorname{Tr}(v_2u_0)
=\operatorname{Tr}o(v_1u)
=\frac d6 B(u,v).
\tag{13}
\]

The final equality is the established weight-two trace identity, using \(B(\omega,v_1u)=2B(u,v)\).

The two descendant traces on \(V_2\) are

\[
\operatorname{Tr}o(L(-4)\mathbf1)=6d,\qquad
\operatorname{Tr}o(L(-2)^2\mathbf1)=8d+c.
\tag{14}
\]

Descendants of the lower primary vectors contribute zero trace, by (6), odd-weight vanishing, and the Virasoro trace recursion. Subtracting (11), with (12)–(14), gives (8). At a general central charge, under the same lower-primary trace-vanishing hypothesis, the corresponding zero-correction coefficient on \(B(u,v)\) is

\[
\frac{4(44-c)d-10c^2}{c(5c+22)}.
\tag{15}
\]

At \(c=48\), this is \(-(d+1440)/786\), explaining the sign in (8).

## Actual nonzero correction

Use the actual rank-48 lattice inversion orbifold \(W\) constructed in [conformal-embedding.md](conformal-embedding.md). It has \(W_1=0\), \(d=1176\), and

\[
W_2=\operatorname{Sym}^2(\mathbb C^{48}).
\]

Write \(u=q(A)\), \(v=q(B)\), with symmetric matrices \(A,B\) of trace zero. These states are primary, and

\[
B(u,v)=\frac12\operatorname{tr}(AB).
\]

The multiplication operator is \(X\mapsto AX+XA\), so

\[
\operatorname{Tr}_{W_2}(u_1v_1)
=50\operatorname{tr}(AB)+\operatorname{tr}(A)\operatorname{tr}(B)
=100B(u,v).
\]

Consequently

\[
\boxed{Z(p(u,v),\tau)=\frac{13536}{131}B(u,v)E_4(\tau).}
\tag{16}
\]

For \(A=B=\operatorname{diag}(1,-1,0,\ldots,0)\), one has \(B(u,u)=1\). This explicitly realizes a nonzero correction in the exact VOA class of the problem.

There is also a broader conditional consequence. If a charge-48 VOA with \(V_1=0\) is unitary and \(d>1\), choose a nonzero real primary \(u\in V_2\) in its compact real form. Then \(B(u,u)>0\) and \(u_1\) is self-adjoint, so \(\operatorname{Tr}_{V_2}u_1^2\geq0\). Formula (8) gives a strictly positive correction. Therefore its weight-two space is not a conformal 4-design. This corollary uses unitarity explicitly; none is assumed for the unrestricted target class.

## Remaining arithmetic

The growth theorem is a genuine integrality mechanism using infinitely many graded pieces, and it excludes noninteger standard Jordan deformations from strongly rational ambient VOAs. Extending it to arbitrary Griess idempotents would require a justified representation or embedding theorem that is not supplied by the weight-two product alone.

The quadratic trace calculation shows exactly what the next modular identity retains: an additional bilinear form valued in the coefficient of \(E_4\). The form is nonzero in an actual example, so it cannot be deleted on universal grounds. No integral structure or spectral quantization for this correction has been established here. The full divisibility problem remains unresolved.

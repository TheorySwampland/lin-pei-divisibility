# Higher-genus Witt boundary for balanced order nine

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern this bounded continuation of the frozen [cube-companion theorem](order-nine-cube-companion.md). The Markdown style skill is applied. The actual companion gives an integral divided theta difference in every genus. Nevertheless, the scalar obtained by retaining only the highest power of \(\Delta\) in every elliptic factor meets the unrestricted integral Witt-image condition automatically in every genus. The witness establishing this limitation is an actual even unimodular lattice theta series. This does not exclude useful mixed restrictions or harmonic theta data, and does not construct an actual counterexample.

## Actual divided theta family

Retain all balanced hypotheses and notation. In particular, \(L\) and its actual companion \(L_{\mathrm a}\) have rank \(24n\), with compatible order-nine actions whose cube-fixed lattices are the same embedded \(F\). Put

\[
\mathcal H_g
=\frac{\Theta_L^{(g)}-\Theta_{L_{\mathrm a}}^{(g)}}9
\qquad(g\ge1),
\qquad f_{\mathrm a}=\Theta_{L_{\mathrm a}},
\qquad h=\mathcal H_1.
\tag{1}
\]

For a positive semidefinite half-integral matrix \(T\), the coefficient of \(\Theta_L^{(g)}\) counts ordered \(g\)-tuples with Gram matrix \(2T\). The simultaneous order-nine action preserves that matrix. A tuple has orbit smaller than nine exactly when the cube fixes every entry, equivalently when it lies in \(F^g\). All remaining orbits have nine elements. The same argument applies to \(L_{\mathrm a}\), and the contributions of \(F^g\) agree exactly. Consequently

\[
\mathcal H_g\in
M_{12n}\bigl(\operatorname{Sp}_{2g}(\mathbb Z)\bigr)_{\mathbb Z}
\qquad\text{for every }g\ge1.
\tag{2}
\]

Here the subscript means integrality of every Siegel Fourier coefficient. This is genuine lattice Fourier integrality, without a claim about analytic sewing coordinates.

The constant term of \(h\) is zero, so \(h\) is an elliptic cusp form. For \(g>1\), equation (2) generally does not define a Siegel cusp form. The Siegel operator and block restriction instead give

\[
\begin{aligned}
\Phi(\mathcal H_g)&=\mathcal H_{g-1},\\
W_{a,b}(\mathcal H_{a+b})
&=\mathcal H_a\otimes\Theta_{L_{\mathrm a}}^{(b)}
+\Theta_{L_{\mathrm a}}^{(a)}\otimes\mathcal H_b
+9\mathcal H_a\otimes\mathcal H_b.
\end{aligned}
\tag{3}
\]

For the first line, set \(\mathcal H_0=0\). Both identities follow directly from the tuple sum and the exact product formula for a block-diagonal period matrix. In particular,

\[
W_{1,1}(\mathcal H_2)
=h\otimes f_{\mathrm a}+f_{\mathrm a}\otimes h+9h\otimes h.
\tag{4}
\]

The ordinary Witt restriction therefore has additional information beyond the elliptic difference, although its highest-\(\Delta\) specialization will lose the needed arithmetic.

## Integral scalar image

Let \(R=\mathbb Z_{(3)}\). Use the integral elliptic basis

\[
e_i=E_4^{\,3(n-i)}\Delta^i,\qquad 0\le i\le n,
\tag{5}
\]

whose Fourier expansions begin at distinct powers \(q^i\), with leading coefficient one. Let \(\lambda_n:M_{12n}(\operatorname{SL}_2(\mathbb Z))_R\to R\) extract the coefficient of \(e_n=\Delta^n\). Equivalently, it sets \(E_4=0\) and reads the remaining scalar after removing \(\Delta^n\).

Write \(W_g\) for restriction to \(g\) one-dimensional diagonal blocks. Define the one-dimensional image

\[
I_{g,n}
=\left\{(\lambda_n^{\otimes g})W_g(G):
G\in M_{12n}\bigl(\operatorname{Sp}_{2g}(\mathbb Z)\bigr)_R\right\}
\subset R.
\tag{6}
\]

This is an \(R\)-submodule. The value lies in \(R\): diagonal restriction has integral Fourier coefficients, since each coefficient is a finite sum over positive semidefinite indices with specified diagonal, and successive subtraction in the tensor basis (5) preserves integrality.

Write

\[
p_{\mathrm a}=P_{L_{\mathrm a}}(0),\qquad
\eta=\lambda_n(h)=\frac{P_L(0)-P_{L_{\mathrm a}}(0)}9.
\tag{7}
\]

The actual companion theorem gives \(p_{\mathrm a}\in27\mathbb Z\). In the target branch \(3\nmid n\), the outstanding condition is \(\eta\in3\mathbb Z\). Taking the complete restriction in (1) gives

\[
(\lambda_n^{\otimes g})W_g(\mathcal H_g)
=S_g(p_{\mathrm a},\eta)
:=\frac{(p_{\mathrm a}+9\eta)^g-p_{\mathrm a}^g}{9}.
\tag{8}
\]

Thus one possible higher-genus argument would try to infer \(3\mid\eta\) from membership of (8) in the image (6).

## Actual lattice witness

For every positive \(n\), take the actual even unimodular lattice

\[
D_{24n}^+
=D_{24n}\cup\bigl(s+D_{24n}\bigr),
\qquad s=(1/2)^{24n}.
\tag{9}
\]

The root lattice has determinant four and the adjoining coset has index two. Its vectors pair integrally with \(D_{24n}\), while \(s^2=6n\) is even, proving the asserted evenness and unimodularity directly.

Let \(\vartheta_2,\vartheta_3,\vartheta_4\) be the usual theta constants, with lattice exponent \(q^{x^2/2}\). Parity projection on \(D_{24n}\) gives \((\vartheta_3^{24n}+\vartheta_4^{24n})/2\). In the half-integer coset, the parity-weighted one-dimensional sum vanishes by pairing the integers \(m\) and \(-m-1\). Hence its theta contribution is \(\vartheta_2^{24n}/2\), and

\[
\Theta_{D_{24n}^+}
=\frac{\vartheta_2^{24n}+\vartheta_3^{24n}+\vartheta_4^{24n}}2.
\tag{10}
\]

Put \(a=\vartheta_2^4\), \(b=\vartheta_4^4\), and \(c=\vartheta_3^4=a+b\). The normalizations

\[
E_4=a^2+ab+b^2,\qquad
\Delta=\frac{(abc)^2}{256}
\tag{11}
\]

are recorded, with the same theta constants, in [Xu, equations (1.3)–(1.5) and (2.1)–(2.5)](https://arxiv.org/html/math/0003200#S1). The source's nome is \(e^{\pi i\tau}\); the modular forms and the identity (11) agree with the usual \(q=e^{2\pi i\tau}\) convention here.

To perform the algebraic specialization \(E_4=0\), take \(b=\omega a\), where \(\omega^2+\omega+1=0\). Then \(c=-\omega^2a\), so all three \(6n\)-th powers in (10) equal \(a^{6n}\), while \(\Delta=a^6/256\). Therefore

\[
\boxed{P_{D_{24n}^+}(0)=3\cdot2^{8n-1}.}
\tag{12}
\]

This is an exact all-\(n\) identity, not a coefficient extrapolation. In particular, the value has three-adic valuation one regardless of \(n\).

The actual genus-\(g\) theta series of (9) has integral Fourier coefficients and complete restriction \(\Theta_{D_{24n}^+}^{\otimes g}\). Thus its image under (6) is the \(g\)-th power of (12). Since the power of two is a unit in \(R\),

\[
\boxed{3^gR\subset I_{g,n}\qquad(g,n\ge1).}
\tag{13}
\]

No claim that (9) admits the balanced order-nine action is needed: it is a witness in the unrestricted integral Siegel space appearing in the proposed image test. Restricting that image to more specific arithmetic or geometric data would be an additional hypothesis.

## Limitation in every genus

For every \(\eta\in R\) and \(p_{\mathrm a}\in27R\), binomial expansion gives

\[
S_g(p_{\mathrm a},\eta)
=\sum_{k=1}^g\binom gk
p_{\mathrm a}^{\,g-k}9^{k-1}\eta^k
\in3^{2g-2}R.
\tag{14}
\]

Indeed, each summand has valuation at least
\(3(g-k)+2(k-1)=3g-k-2\ge2g-2\).
For \(g\ge2\), one has \(2g-2\ge g\). Combining (13)–(14) proves

\[
\boxed{S_g(p_{\mathrm a},\eta)\in I_{g,n}
\quad\text{for every }\eta\in R,\ p_{\mathrm a}\in27R,\ g\ge2.}
\tag{15}
\]

At genus one the image is already all of \(R\), by the integral form \(\Delta^n\), so that test is also automatic. In particular \(\eta=1\) passes every separate scalar image condition, including their conjunction over all genera.

This is a rigorous limitation of the **complete highest-\(\Delta\) Witt-image test**. It uses actual integral theta forms to bound the image; increasing the genus cannot repair this particular loss of divisibility. It does not construct a compatible all-genus modular family with arbitrary \(\eta\), and does not show that the full mixed Witt restriction, positive-rank Fourier data, or harmonic theta identities are insufficient.

The separate [full genus-two image theorem](order-nine-genus-two-witt-image.md) treats all mixed Witt coefficients in genus two. For the actual companion it proves that the full image and Siegel boundary allow an integral modular perturbation with a nonzero divided target modulo three. Its boundary model is not asserted to be a lattice or to extend compatibly to higher genus.

The actual diagonal neighbor \(M_R\) in the [neighbor theorem](order-nine-balanced-neighbor.md) has \(P_{M_R}(0)=0\) in the target branch, but its cube-fixed lattice differs from \(F\). Therefore the orbit proof of (2) cannot be transferred to \((\Theta_L^{(g)}-\Theta_{M_R}^{(g)})/9\). Its zero polynomial constant supplies no missing integral divided family here.

## Review

The author checked the exact tuple-orbit argument, both degeneration identities, the integral triangular basis, the parity derivation of (10), the normalization in the primary source, and every valuation in (14), then read the entire saved note. The [independent whole-note review](../msg/2026-10-07-beta-higher-genus-witt-review.md) passes every equation and the stated scope. The supervising arithmetic reader also read all fifteen equations and reopened the primary theta normalization, returning PASS without correction. No frozen theorem, certificate, status, or result file was edited.

# D16 Boolean cusp moment

Author: Lacia, duality scan. Date: 2026-10-07. The full [entry](../ENTRY.md) governs this continuation. The Markdown style skill is applied. This note uses the frozen [integral coset and cusp lemma](../work/order-eight-even-component-degree.md) and [D16 critical gate](geometry-d16-pair-cusp-gate-2026-10-06.md). No component decomposition of the lattice is assumed.

The singular critical coefficient has zero linear moment on every nondegenerate plus-type sixteen-dimensional subspace of the finite quadratic space. This supplies the missing D16 parity for arbitrary actual \(J\). The argument retains the simultaneous signed theta data across all finite labels; the scalar cusp conditions for a single aggregate were insufficient. The complete proof passed the author, geometry lead, and independent whole-proof reviews, including a separate Boolean degree audit.

## Statement

Let \(J\) be a positive definite even unimodular lattice of rank \(24m\), with \(m\ge3\), and let \(E\subset J/2J\) be nondegenerate of plus type and dimension sixteen. Use

\[
q(a)=a^2/2\pmod2,\qquad b(a,a')=(a,a')\pmod2,
\qquad \theta_a=\sum_{x\in a+2J}q_\tau^{x^2/2},
\qquad q_\tau=e^{2\pi i\tau}.
\tag{1}
\]

Here a label in \(E\) means its full class in \(J/2J\), with complementary component zero. For \(a\ne0\), \(\beta_a=\theta_a/2\) has integral coefficients in the homogeneous basis \(C^{6m-j}B^j\) from the frozen lemma. Define

\[
\lambda(a)=[C^{2m+2}B^{4m-2}]\beta_a\pmod2
\qquad (a\ne0,\ q(a)=0).
\tag{2}
\]

The claim is

\[
\boxed{\sum_{\substack{a\in E\setminus\{0\}\\q(a)=0}}
\lambda(a)a=0\quad\text{in }E.}
\tag{3}
\]

Equivalently, every linear functional \(\ell:E\to\mathbb F_2\) has zero moment against these singular critical coefficients. In particular, for the distinguished singular vector \(v\) of the D16 gate, \(\ell(a)=b(v,a)\) gives \(b_{S,4m-2}\equiv0\pmod2\).

## Simultaneous signed cusp coefficient

For this argument define \(\beta_0=\theta_0/2\) as well. Its constant coefficient is \(1/2\); the positive homogeneous basis coefficients are integral because the frozen saturation lemma gives \(\theta_0\equiv C^{6m}\pmod2\). Put

\[
\begin{gathered}
K_0=C^2-64B^2,\qquad C'=C(\tau/4),\quad B'=B(\tau/4),\\
W=C'-8B',\qquad V=C'+24B',\qquad
z=\frac{B'(C'+8B')}{W^2}.
\end{gathered}
\tag{4}
\]

The subscript in \(K_0\) names the fixed weight-four form; the functions \(K_t(a)\) below are different objects. The cusp transformations, including their powers of two, are

\[
C|_2S=-V/8,\qquad B|_2S=-W/64,\qquad
K_0|_4S=B'(C'+8B').
\tag{5}
\]

Poisson summation gives, for every \(a\in E\),

\[
\mathcal R_a=2^{24m+1}(\beta_a|_{12m}S)
=\sum_{y\in J}(-1)^{(a,y)}q'^{\,y^2/2},\qquad
\frac{\mathcal R_a}{W^{6m}}=\sum_{t\ge0}K_t(a)z^t,
\quad q'=e^{2\pi i\tau/4}.
\tag{6}
\]

The signature phase is one. Since \(W\equiv1\pmod8\) and \(z=q'+O(q'^2)\) has integral compositional inverse, all \(K_t(a)\) are integers, \(K_0(a)=1\), and \(K_t(a)\) is even for \(t>0\). This last assertion follows from antipodal pairing in \(\mathcal R_a\) and from \(W^{-6m}\equiv1\pmod2\).

Choose a hyperbolic basis of \(E\), and identify its elements with \(x=(x_1,\ldots,x_{16})\in\{0,1\}^{16}\). Every integer-valued function on this cube has a unique multilinear polynomial over \(\mathbb Z\); its coefficients are integer finite differences. A character in (6) is exactly

\[
(-1)^{(a,y)}=\prod_{i:(e_i,y)=1}(1-2x_i).
\tag{7}
\]

For a fixed coefficient index \(t\), only finitely many antipodal pairs contribute. Multiplication by \(W^{-6m}\) and integral change from \(q'\) to \(z\) are integer linear operations independent of \(a\). Each nonzero pair has coefficient twice its character, while the contribution of \(y=0\) is independent of \(a\). Therefore the multilinear coefficient of every nonconstant degree-\(j\) monomial in \(K_t\) is divisible by \(2^{j+1}\). For \(t>0\), its constant coefficient is even. In notation used below,

\[
v_2\bigl([x_A]K_t\bigr)\ge |A|+1
\qquad(t>0,\ A\subseteq\{1,\ldots,16\}),
\tag{8}
\]

where the empty-set case uses the evenness just proved and \(v_2(0)=+\infty\). This is a relation among actual signed theta coefficients, with no assumed uniformity of coset theta series.

## Even and odd cusp relation

For a singular label, use the integral triangular basis

\[
\beta_a=\sum_{j=0}^{3m}c_j(a)B^{2j}K_0^{3m-j},
\qquad
K_t(a)=2^{12(t-m)+1}c_{3m-t}(a).
\tag{9}
\]

Here \(c_0(a)=0\) for \(a\ne0\), and \(c_0(0)=1/2\). Every \(c_j(a)\) with \(j>0\) is integral. For the zero label this also follows directly from \(C^{6m}=(K_0+64B^2)^{3m}\): the sole half-integral initial basis coefficient contributes integrally to every positive \(j\). Formula (9) holds through \(t=3m\), with the possible half-integral original coefficient only at \(t=3m\). In particular,

\[
K_m(a)=2c_{2m}(a),\qquad
K_{m+1}(a)=2^{13}c_{2m-1}(a)
\qquad(q(a)=0).
\tag{10}
\]

Both original indices are positive because \(m\ge3\). For nonzero singular \(a\), the transition from \(K_0\) to \(C,B\) has all off-diagonal coefficients divisible by \(64\), and hence

\[
\lambda(a)\equiv c_{2m-1}(a)\pmod2.
\tag{11}
\]

For an anisotropic label, the corresponding integral expansion is

\[
\begin{gathered}
\beta_a=\sum_{j=0}^{3m-1}c_j^{\mathrm o}(a)
CB^{2j+1}K_0^{3m-1-j},\\
P_a(z):=\frac{\mathcal R_a}{VW^{6m-1}}
=\sum_{t=0}^{3m-1}d_t(a)z^t,\qquad
d_t(a)=2^{12(t-m)+4}c_{3m-1-t}^{\mathrm o}(a).
\end{gathered}
\tag{12}
\]

Integral unit division and coordinate inversion prove that all \(d_t\) are integral, including at the indices whose displayed powers of two are negative. Also

\[
\sum_{t\ge0}K_t(a)z^t=r(z)P_a(z),\qquad
r(z)=V/W=(1+64z)^{1/2}\in1+32z\mathbb Z[[z]].
\tag{13}
\]

Indeed \(V^2-W^2=64B'(C'+8B')\), and both units have constant one. Integrality and the factor \(32\) in the square-root series follow, for example, from its coefficients \((-1)^{j-1}2^{4j+1}\operatorname{Cat}_{j-1}\) for \(j\ge1\). At index \(m\), equations (12)–(13) show

\[
16\mid K_m(a)\qquad(q(a)=1).
\tag{14}
\]

## Uniform factor eight

Antipodal pairing gives \(\mathcal R_a\equiv\mathcal R_0\pmod4\) for every label: each pair contributes \(2\chi\equiv2\pmod4\). Unit division and coordinate inversion preserve this congruence, so \(K_m(a)\pmod4\) is independent of \(a\). An anisotropic label exists, and (14) therefore implies \(4\mid K_m(a)\) everywhere.

All multilinear coefficients of \(K_m\) are now divisible by four, by their finite-difference formula. Combining this with (8), the function \(K_m/4\pmod2\) has degree at most one. By (14), it vanishes on every anisotropic vector. Those vectors affinely span \(E\): in a hyperbolic basis, \(e_1+f_1\) and its translates by \(e_i,f_i\), \(i\ge2\), are anisotropic; using \(e_2+f_2\) instead gives anisotropic pairs with differences \(e_1,f_1\). Thus every linear basis direction occurs as a difference of anisotropic vectors. An affine function vanishing on that set is zero. Consequently

\[
\boxed{8\mid K_m(a)\text{ for all }a\in E,\qquad
v_2([x_A]K_m)\ge\max(3,|A|+1).}
\tag{15}
\]

The coefficient assertion again uses finite differences for the uniform factor eight and (8) for the degree bound. In particular, the singular coefficient \(c_{2m}\) is divisible by four. This auxiliary improvement is needed below.

## Corrected critical function

Let \(Q(x)\) be the honest integer-valued function with values zero and one representing \(q(a)\), rather than an integer quadratic polynomial. In the chosen hyperbolic coordinates,

\[
Q(x)=\frac{1-\prod_{i=1}^8(1-2x_{2i-1}x_{2i})}{2},\qquad
Q(0)=0,\qquad
v_2([x_A]Q)\ge\lceil |A|/2\rceil-1\quad(A\ne\varnothing).
\tag{16}
\]

The product formula is the parity of the eight pair products. A term using \(h\) pair products has degree \(2h\) and coefficient \((-2)^{h-1}\), proving the bound. In particular, \(Q\) has terms of degree sixteen over \(\mathbb Z\); treating it as having degree two before division by a power of two would be invalid.

Define the integer function

\[
F=K_{m+1}-Q\bigl(32K_m-1536K_{m-1}\bigr).
\tag{17}
\]

On singular labels, (10) gives \(F=2^{13}c_{2m-1}\). On anisotropic labels, use

\[
r(z)^{-1}=(1+64z)^{-1/2}
=\sum_{j\ge0}u_jz^j,\qquad
u_j=(-1)^j\binom{2j}{j}16^j,
\quad u_1=-32,\quad u_2=1536.
\tag{18}
\]

For every \(j\ge3\), \(2^{14}\mid u_j\): at \(j=3\), \(u_3=-81920\) has valuation fourteen; for \(j\ge4\), the explicit factor \(16^j\) already has valuation at least sixteen. Taking coefficient \(m+1\) in \(P_a=r^{-1}\sum_tK_t(a)z^t\) gives

\[
F(a)=d_{m+1}(a)-\sum_{j=3}^{m+1}u_jK_{m+1-j}(a)
\in2^{14}\mathbb Z\qquad(q(a)=1),
\tag{19}
\]

because \(d_{m+1}=2^{16}c^{\mathrm o}_{2m-2}\). Thus \(F\) is divisible by \(2^{13}\) at every point, and

\[
f:=F/2^{13}\pmod2
=\begin{cases}
c_{2m-1}(a)\pmod2,&q(a)=0,\\
0,&q(a)=1.
\end{cases}
\tag{20}
\]

All coefficients of the multilinear integer polynomial for \(F\) are divisible by \(2^{13}\), again by finite differences. Hence the quotient in (20) is also a well-defined multilinear polynomial modulo two.

## Degree bound and moment

It remains to show that this polynomial has degree at most fourteen. Consider a monomial of degree \(J_0\ge15\) in (17). The \(K_{m+1}\) contribution is divisible by \(2^{J_0+1}\), hence by \(2^{14}\), by (8). For either product involving \(Q\), let \(a_0\ge1\) and \(b_0\ge0\) be the degrees of the contributing monomials in \(Q\) and \(K_t\). Boolean reduction replaces repeated variables by a single variable, so \(a_0+b_0\ge J_0\ge15\). Equations (15)–(16) give

\[
\begin{aligned}
v_2\bigl(\text{a contribution from }32QK_m\bigr)
&\ge4+\lceil a_0/2\rceil+\max(3,b_0+1)\ge14,\\
v_2\bigl(\text{a contribution from }1536QK_{m-1}\bigr)
&\ge9+\lceil a_0/2\rceil+b_0\ge17.
\end{aligned}
\tag{21}
\]

For the first last inequality, when \(b_0\le2\) one has \(a_0\ge13\), giving at least \(4+7+3=14\); when \(3\le b_0\le14\), use \(a_0\ge15-b_0\), whose resulting lower bound is smallest at \(b_0=3\), where it is fourteen; and \(b_0\ge15\) is immediate. For the second, \(\lceil a_0/2\rceil+b_0\ge\lceil(a_0+b_0)/2\rceil\ge8\). The positive index \(m-1\) permits (8), including its constant coefficient. Summing contributions cannot decrease these valuation bounds.

Every coefficient of \(F\) in degree fifteen or sixteen is therefore divisible by \(2^{14}\). After division by \(2^{13}\), these coefficients vanish modulo two. This proves \(\deg f\le14\).

For any linear \(\ell:E\to\mathbb F_2\), the Boolean polynomial \(\ell f\) has degree at most fifteen. The sum of such a polynomial over \(\mathbb F_2^{16}\) is zero: each monomial misses at least one variable and therefore has an even number of ones on the cube. By (11) and (20), anisotropic terms vanish and the zero label contributes zero because \(\ell(0)=0\). Thus

\[
0=\sum_{a\in E}\ell(a)f(a)
=\sum_{\substack{a\in E\setminus\{0\}\\q(a)=0}}
\ell(a)\lambda(a).
\tag{22}
\]

All linear functionals annihilate the vector in (3), proving (3).

## Actual D16 consequence

In the frozen D16 pair setup, \(E=E_1\) and \(S=\{a:q(a)=0,\ b(v,a)=1\}\). Equation (22) gives \(b_{S,4m-2}\equiv0\pmod2\). The root coefficient \(b_{R,4m-1}\) is already even by the frozen gate. Its exact identity

\[
\mathcal D/8\equiv b_{R,4m-1}+b_{S,4m-2}\pmod2
\tag{23}
\]

therefore proves \(16\mid\mathcal D\). The established ordinary residue and completed-companion return then give

\[
\boxed{12\mid\dim(V_L^{\operatorname{orb}(g)})_n}
\tag{24}
\]

under all the original ordinary even defect-one hypotheses and the actual paired isometry \((P_F,\sigma)\cong(D_{16}^+\perp D_{16}^+,\mathrm{swap})\). The actual hypotheses ensure that \(m=n-4\) is odd and at least three. Neither a decomposition of \(J\) nor a further restriction on its coupling is used. The Boolean moment itself does not require a fourvolution; that structure enters only through the frozen actual-orbifold reduction.

## Review

The author derived the complete integer Boolean coefficient bounds and both cusp corrections before writing this note, then read the entire saved proof, including all twenty-four numbered formulas: **PASS**. The [independent whole-proof review](review-d16-boolean-cusp-moment-2026-10-07.md), [separate Boolean degree audit](d16-boolean-degree-independent-audit-2026-10-07.md), and [geometry lead's complete source review](geometry-d16-boolean-author-review-2026-10-07.md) all pass without a mathematical correction. The author read all three saved reviews in full. Only the introductory and review-status wording changed after these gates; the mathematical proof is frozen. The [actual D16 theorem](../work/order-eight-even-d16-pair.md) contains the reviewed long-lived assembly. No numerical sample, truncation experiment, or rerun of a frozen check was used; no earlier canonical or frozen file was changed.

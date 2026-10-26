# Annular Wightman trace and the source return

Research date: 2026-10-27. The [entry](../ENTRY.md) was reread in full for batch 42. The [nuclear Wightman completion](nonunitary-nuclear-index.md), [relative cyclic source](integral-derived-sewing.md) and [finite eta character](net-relative-pairing.md) are accepted inputs. No unitarity is assumed.

The actual Wightman completion supports a continuous holomorphic circular-annulus action, faithful energy projections and a nondegenerate continuous bilinear pairing. Annular restriction of every fixed vacuum-word source is a nuclear map. More strongly, an explicit return through two word sources and a smoothing operator on their parameter circles gives a genuine nuclear state endomorphism, a unique cyclic trace and a field-dependent Fredholm determinant. Its formal minor coefficients are integral whenever the supplied field labels and pairing are integral. These constructions use the actual products and retain their source maps.

They do not identify the resulting return with the selected identity or provide its twelfth root. There is also a topology-specific limit: the full annulus is not a Grothendieck nuclear endomorphism of this completion. That limit does not affect the sourcewise nuclear construction or the separate graded character trace below.

## The state domain

Choose the countable homogeneous quasiprimary set in the preceding construction to contain a basis of every quasiprimary grade, as well as the vacuum. Thus every state field is a finite linear combination of derivatives of fields from this set. Its modes and fixed smooth smearings act continuously on the resulting Wightman domain \(\mathcal D\) and its complete nuclear completion

\[
E=\widehat{\mathcal D}.
\tag{1}
\]

For a homogeneous field word \(w=(s_1,\ldots,s_k)\), let

\[
Q_w(f_1\otimes\cdots\otimes f_k)
=Y(s_1,f_1)\cdots Y(s_k,f_k)\mathbf1.
\tag{2}
\]

The topology of \(\mathcal D\) is the final locally convex topology of these maps from the **uncompleted** projective tensor powers of \(C^\infty(S^1)\). Completeness of \(E\) then gives the continuous extension

\[
\widehat Q_w:\mathcal T_k=C^\infty((S^1)^k)\longrightarrow E.
\tag{3}
\]

These are the actual vacuum-word maps, not arbitrary maps chosen to reproduce a character. The underlying field construction, topology and covariance are those of [Carpi–Raymond–Tanimoto–Tener, arXiv:2409.08454v2, Definition 2.5, Lemmas 2.8 and 3.10, and Theorem 3.11](https://arxiv.org/html/2409.08454v2). The new deductions below use their topology rather than a Hilbert completion.

## Continuous annulus and faithful grading

Write \(U_\theta=e^{i\theta L_0}\) for rotations on \(\mathcal D\). For a continuous seminorm \(p\), set

\[
p^\circ(x)=\sup_{\theta\in S^1}p(U_\theta x).
\tag{4}
\]

**Lemma.** The seminorm \(p^\circ\) is continuous. Rotations extend to an equicontinuous, strongly continuous action on \(E\).

**Proof.** On each source (2), continuity bounds \(pQ_w\) by a constant times one projective Sobolev seminorm. Rotation simultaneously translates the test functions; their Sobolev norms are unchanged. Hence the same bound holds for \(p^\circ Q_w\). The final topology proves continuity of (4). Equicontinuity and strong continuity extend to the completion by density. ∎

Integration in the complete locally convex space defines

\[
P_m=\frac1{2\pi}\int_0^{2\pi}e^{-im\theta}U_\theta\,d\theta,
\qquad p(P_mx)\leq p^\circ(x).
\tag{5}
\]

The estimate is uniform in \(m\). Density of \(V\) and closedness of each finite-dimensional grade give \(P_mE=V_m\) for \(m\geq0\); negative projections vanish. Consequently

\[
\boxed{\quad T_q=\sum_{m\geq0}q^mP_m:E\longrightarrow E,
\qquad |q|<1,\quad}
\tag{6}
\]

converges uniformly on bounded sets. More precisely, if \(|q|\leq r<1\) and \(D\subset E\) is bounded, then

\[
\sup_{x\in D}p\left(\left(T_q-\sum_{m=0}^{M}q^mP_m\right)x\right)
\leq\frac{r^{M+1}}{1-r}\sup_{x\in D}p^\circ(x).
\tag{7}
\]

Thus (6) is a holomorphic family in \(\mathcal L_b(E)\), the topology of uniform convergence on bounded sets, and \(T_qT_r=T_{qr}\). It is exactly \(q^{L_0}\) on the original VOA. Annulus stability has been proved on this domain; it is not inferred solely from real Möbius continuity.

The Fejér operators

\[
F_N=\sum_{m=0}^{N}\left(1-\frac m{N+1}\right)P_m
\tag{8}
\]

are equicontinuous and converge strongly to the identity. This follows either from the circle approximate identity or from convergence on the dense finite-energy space and equicontinuity. In particular,

\[
E\longrightarrow\prod_{m\geq0}V_m,
\qquad x\longmapsto(P_mx)_m
\tag{9}
\]

is injective.

The continuous extension of the invariant symmetric form \(B\) is therefore nondegenerate on \(E\). If \(x\ne0\), choose \(P_mx\ne0\) and \(v\in V_m\) with \(B(P_mx,v)\ne0\); continuity and grading orthogonality give \(B(x,v)=B(P_mx,v)\). Also

\[
B(T_qx,y)=B(x,T_qy).
\tag{10}
\]

No topological inverse to the map \(x\mapsto B(x,-)\) follows.

## Nuclear restriction of a field word

**Theorem.** For every fixed word \(w\),

\[
\boxed{\quad T_q\widehat Q_w:\mathcal T_k\longrightarrow E
\quad\text{is nuclear for }|q|<1.\quad}
\tag{11}
\]

It has a nuclear expansion locally uniform and holomorphic in \(q\). Postcomposition with any fixed continuous field word remains nuclear.

**Proof.** Write \(h_i=\operatorname{wt}(s_i)\), \(H=\sum_i h_i\), and choose locality exponents so that

\[
P(z)=\prod_{i<j}(z_i-z_j)^{N_{ij}},
\qquad
G(z)=P(z)Y(s_1,z_1)\cdots Y(s_k,z_k)\mathbf1
=\sum_{\alpha\in\mathbb N^k}u_\alpha z^\alpha.
\tag{12}
\]

The coefficients lie in \(V\). Clearing locality lets each field be commuted to the vacuum, so the resulting series has no negative power of any \(z_i\). Put \(b=H-\deg P\). Conformal homogeneity gives

\[
u_\alpha\in V_{|\alpha|+b};
\qquad u_\alpha=0\quad\text{if }|\alpha|+b<0.
\tag{13}
\]

For every continuous seminorm \(p\) on \(E\), continuity of (2) on trigonometric monomials gives constants \(C_p,M_p\) with

\[
p(u_\alpha)\leq C_p(1+|\alpha|)^{M_p}.
\tag{14}
\]

Indeed, multiplying by the fixed polynomial \(P\) makes each \(u_\alpha\) a fixed finite sum of word-mode coefficients. A projective Sobolev seminorm of their monomial test functions grows polynomially in \(\alpha\).

The radially ordered Laurent expansion \(\iota(P^{-1})\) defines a finite-order distribution on the parameter torus. To see this directly, expand each factor as \(z_i^{-N_{ij}}(1-z_j/z_i)^{-N_{ij}}\). Its coefficients are polynomial binomial factors indexed by nonnegative edge variables on the acyclic graph \(i<j\). For a fixed Fourier exponent every such variable is bounded by a constant plus the size of that exponent, using the flow across the cuts \(\{1,\ldots,r\}\). Both the number and size of contributions are polynomially bounded. This is the Fourier criterion for a finite-order distribution.

Using constant-term pairing with smooth test functions, define

\[
\ell_\alpha(F)
=\operatorname{CT}_{z_1,\ldots,z_k}
\left(F(z)z_1^{h_1}\cdots z_k^{h_k}z^\alpha\iota(P^{-1})\right).
\tag{15}
\]

There are \(C,N\), independent of \(\alpha\), such that

\[
|\ell_\alpha(F)|\leq C(1+|\alpha|)^N\|F\|_{C^N}.
\tag{16}
\]

The shifted modes used for smearing are \(s_r=s_{(r+h-1)}\), so the factor \(z_1^{h_1}\cdots z_k^{h_k}\) in (15) is required. On trigonometric polynomials, coefficient extraction gives the exact identity

\[
T_q\widehat Q_w(F)
=\sum_{\alpha\in\mathbb N^k}q^{|\alpha|+b}u_\alpha\ell_\alpha(F).
\tag{17}
\]

Choose \(|q|<a<1\). The vectors \(a^{|\alpha|}u_\alpha\) form a bounded subset of \(E\) by (14), and the functionals \((1+|\alpha|)^{-N}\ell_\alpha\) are equicontinuous by (16). The remaining coefficients

\[
q^{|\alpha|+b}a^{-|\alpha|}(1+|\alpha|)^N
\tag{18}
\]

are absolutely summable. Terms with negative output grade vanish by (13), so the same construction is locally uniform at \(q=0\). Equations (17)–(18) are a nuclear representation. Density and continuity extend (17) to \(\mathcal T_k\). ∎

The controlling input seminorm depends on the word. This dependence is retained when words are composed or related by actual OPE identities.

## A nuclear pairing and a concrete return

Let \(E'_b\) be the strong continuous dual, and let \(A\in\mathcal L(E)\) be a continuous field word, possibly including annuli. Define

\[
J_A:E\longrightarrow E'_b,
\qquad J_A(x)=B(Ax,-),\qquad J=J_1.
\tag{19}
\]

**Lemma.** The map \(J_A\) is nuclear.

**Proof.** Joint continuity gives \(|B(Ax,y)|\leq p(x)r(y)\) for continuous seminorms. Thus (19) factors continuously through the Banach dual \((E_r)'\) of the completion for \(r\). Since \(E\) is nuclear, its continuous map to that Banach space is nuclear. The inclusion \((E_r)'\to E'_b\) is continuous: for bounded \(D\subset E\), its strong-dual seminorm is bounded by \(\sup_D r\) times the Banach norm. Composition proves the claim. This is the Banach-target characterization of nuclear spaces, as in [Grothendieck, exposé 69, §2.1, Theorem 3](https://numdam.org/item/SB_1951-1954__2__193_0.pdf). ∎

This is a typed nuclear map to the dual, not a state endomorphism. An explicit return is available on every pair of word sources. Use words \(w,v\) of the same length \(k\), padding by vacuum labels if necessary. For \(a\in\mathbb Z^k\), let \(e_a(z)=z^a\) and \(|a|=\sum_i|a_i|\). For \(0<\rho<1\), define the opposite-circle Poisson regularizer

\[
H_\rho^{\mathrm{op}}:\mathcal T_k'\longrightarrow\mathcal T_k,
\qquad
H_\rho^{\mathrm{op}}(\lambda)
=\sum_{a\in\mathbb Z^k}\rho^{|a|}\lambda(e_a)e_a.
\tag{20}
\]

The dual has its strong distribution topology. The same sign in the two occurrences of \(e_a\) is intentional: this is ordinary Poisson smoothing followed by reversal of the source circle. It pairs states of the same physical energy. It is an explicit regularizer on the test-function circles, not an identification of that regularizer with a VOA annulus; the physical annulus is \(T_q\).

The map (20) is nuclear. Split each \(\rho^{|a|}\) into three factors. The test functions \(\rho^{|a|/3}e_a\) form a bounded set in \(\mathcal T_k\), so the corresponding evaluations are equicontinuous on \(\mathcal T_k'\); the output vectors with the same factor are bounded; and \(\sum_a\rho^{|a|/3}<\infty\).

Transposition of (3) is continuous on strong duals. Hence

\[
R_{w,v}(\rho)
=\widehat Q_w H_\rho^{\mathrm{op}}\widehat Q_v':E'_b\longrightarrow E
\tag{21}
\]

is an actual nuclear return through the specified source, and

\[
\boxed{\quad
N_{w,v}(q,\rho)
=T_q R_{w,v}(\rho)J:E\longrightarrow E
\quad}
\tag{22}
\]

is a nuclear endomorphism. No inverse to \(J\) is used.

Set \(u_a=\widehat Q_w(e_a)\), \(v_a=\widehat Q_v(e_a)\). These are actual finite mode-word states. The complete operator formula is

\[
N_{w,v}(q,\rho)x
=\sum_{a\in\mathbb Z^k}\rho^{|a|}B(x,v_a)T_qu_a.
\tag{23}
\]

Both states have energy \(m(a)=-\sum_i a_i\), and vanish if this is negative. Equations (21)–(23) are source-dependent. They do not assert \(R_{w,v}(\rho)J=T_q\).

## Unique trace and the actual Fredholm operator

The Fejér approximants (8) imply uniqueness of the nuclear trace on \(E\). For a nuclear representation \(N=\sum_j\lambda_j f_j\otimes x_j\), with \(\sum_j|\lambda_j|<\infty\), equicontinuous \(f_j\) and bounded \(x_j\), one has

\[
\operatorname{Tr}_E N
=\sum_j\lambda_j f_j(x_j)
=\lim_{M\to\infty}\operatorname{Tr}(F_MN).
\tag{24}
\]

Equicontinuity bounds the summands uniformly and permits passage to the limit. The last expression depends only on the operator, proving uniqueness. The same nuclear expansion gives

\[
\operatorname{Tr}_E(AN)=\operatorname{Tr}_E(NA)
\quad(A\in\mathcal L(E),\ N\text{ nuclear}).
\tag{25}
\]

These are also the trace criteria in [Litvinov, arXiv:1108.1721v1, §4.2, Theorem 1 and §4.3, Corollary 4](https://arxiv.org/html/1108.1721v1). In particular the source return has the actual OPE trace

\[
\boxed{\quad
\operatorname{Tr}_E N_{w,v}(q,\rho)
=\sum_a\rho^{|a|}q^{m(a)}B(u_a,v_a).
\quad}
\tag{26}
\]

This is absolutely convergent. Joint continuity of \(B\) and continuity of the two word maps bound its unweighted contractions polynomially in \(a\); the \(\rho\)-factor is summable against every such polynomial. A further actual field insertion \(A\) replaces the contraction by \(B(AT_qu_a,v_a)\). Products of two returns retain the full middle contractions

\[
\sum_{a,b}\rho^{|a|}\sigma^{|b|}
B(T_rx_b,v_a)B(AT_qu_a,y_b),
\tag{27}
\]

where \(x_b,y_b\) are the states from the second pair of word sources. The double sum is absolutely convergent by the same seminorm bounds. Its cyclic permutations agree by (25). No intermediate state projection has been inserted in (27).

There is a concrete Hilbert realization of this field-dependent trace. Define continuous maps

\[
\begin{aligned}
U:\ell^2(\mathbb Z^k)&\longrightarrow E,
&Uc&=\sum_a\rho^{|a|/2}c_aT_qu_a,\\
V:E&\longrightarrow\ell^2(\mathbb Z^k),
&(Vx)_a&=\rho^{|a|/2}B(x,v_a).
\end{aligned}
\tag{28}
\]

Polynomial seminorm growth proves continuity of \(U\) by Cauchy–Schwarz. Joint continuity of \(B\) bounds \(\|Vx\|_2\) by one continuous seminorm of \(x\). Then \(N=UV\), while \(K=VU\) has matrix

\[
K_{a,b}=\rho^{(|a|+|b|)/2}B(T_qu_b,v_a).
\tag{29}
\]

Its entries are absolutely summable over \(a,b\), so \(K\) is trace class on \(\ell^2\). Thus

\[
\mathfrak D_{w,v}(z;q,\rho)=\det_{\ell^2}(1-zK)
\tag{30}
\]

is an ordinary Fredholm determinant of actual OPE contractions. Invertibility on the state domain is equivalent to Hilbert invertibility, using

\[
(1-zUV)^{-1}=1+zU(1-zVU)^{-1}V
\tag{31}
\]

and its converse. The traces of \(K^r\) equal the canonical traces of \(N^r\), by their absolutely convergent contraction sums. Consequently (30) depends only on the actual state endomorphism \(N\): two such source factorizations of the same operator have the same logarithmic determinant near zero and hence the same entire determinant.

Finite sums, products, and multiplication by continuous field words have the same construction using a finite direct sum of the Hilbert source spaces. They form a genuine nuclear ideal with a unique cyclic trace. The actual OPE relations are respected because every map is a composition of the original word maps and pairing; a true continuous source relation remains a relation after these operations. No missing native sewing relation is imposed by this assertion.

## Integral minor coefficient

The return has a direct algebraic normalization whenever a coefficient model is supplied. Suppose the word labels lie in an integral model \(M\) over a characteristic-zero DVR \(R\), its modes preserve \(M\), and \(B(M,M)\subset R\). No perfect pairing is assumed. Then \(u_a,v_a\in M_{m(a)}\), and the full coefficient of the returned state operator is

\[
N_{w,v}(q,\rho)|_{V_m}
=q^m\sum_{m(a)=m}\rho^{|a|}u_aB(v_a,-).
\tag{32}
\]

Every fixed coefficient in \(q,\rho\) is a finite actual OPE expression over \(R\).

The analytic Fredholm determinant (30) has the corresponding formal minor expansion

\[
\boxed{\quad
\mathfrak D_{w,v}(z;q,\rho)
=\sum_{I\subset\mathbb Z^k\,\mathrm{finite}}
(-z)^{|I|}\rho^{\sum_{a\in I}|a|}
q^{\sum_{a\in I}m(a)}
\det\bigl(B(u_b,v_a)\bigr)_{a,b\in I}.
\quad}
\tag{33}
\]

Indices whose states vanish may be omitted. Hence all physical energies in (33) are nonnegative. For every fixed \(\rho\)-degree, only finitely many indices can occur, so (33) is coefficientwise finite and belongs to \(R[[q,\rho,z]]\). The half-powers in (29) have canceled between rows and columns. This supplies an actual integral determinant operation at two and three without an inverse Gram matrix. Its analytic complex evaluation agrees with the Fredholm expansion by absolute convergence.

Integrality of (33) does not imply a twelfth root in the same ring. Nor is the sum in (32) the identity on \(M_m\). Identifying it with a prescribed selected coevaluation requires an actual return comparison; replacing it by the identity would discard precisely that source dependence.

## The character trace ideal and the selected source

The full annulus also belongs to a separate graded trace ideal of continuous actual operators. Let \(\mathcal U\subset\mathcal L(E)\) be the algebra of finite words in actual modes, and \(\mathcal K=V\otimes V'\) the grade-finitary ideal. Define

\[
\mathcal I_{\mathrm{ann}}
=\mathcal K+\operatorname{span}_{\mathbb C}
\{AT_q:A\in\mathcal U,\ 0<|q|<1\},
\qquad
\mathcal A_{\mathrm{ann}}=\mathcal U+\mathcal I_{\mathrm{ann}}.
\tag{34}
\]

For a homogeneous mode word \(A_s\) of energy shift \(s\), actual covariance gives

\[
T_qA_s=q^sA_sT_q.
\tag{35}
\]

Therefore (34) is a two-sided ideal in the displayed algebra, with its actual composition. For example,

\[
(AT_q)(B_sT_r)=q^sAB_sT_{qr}.
\tag{36}
\]

For \(A\in\mathcal U\), the series

\[
\tau_q(A)=\sum_{m\geq0}q^m
\operatorname{Tr}_{V_m}(P_mAP_m)
\tag{37}
\]

converges absolutely for \(|q|<1\). The precise input is [Huang, arXiv:math/0303049v4, Theorem 4.1](https://arxiv.org/html/math/0303049v4#S4): the multiple series of genus-one traces of geometrically modified intertwining operators is absolutely convergent on nested annuli. Here all labels and modules are the actual VOA. The geometric modification is invertible and triangular on each finite state-weight truncation, so ordinary vertex operators are finite linear combinations of these modified insertions with explicit coordinate powers. Extract the specified finite list of mode coefficients on nested circles \(1>r_1>\cdots>r_k>|q|\). Absolute multiple convergence permits coefficient extraction and gives (37), locally uniformly on every smaller \(q\)-disk. This uses neither a Schatten estimate nor an invariant positive form.

For \(T\in\mathcal I_{\mathrm{ann}}\), define

\[
\tau(T)=\sum_m\operatorname{Tr}_{V_m}(P_mTP_m).
\tag{38}
\]

The series is absolutely convergent and depends only on the actual operator, rather than its presentation in (34). Rectangular finite-dimensional trace gives

\[
\tau_q(A_sB_{-s})=q^s\tau_q(B_{-s}A_s).
\tag{39}
\]

Combining (35)–(39) proves the ordinary ideal trace identity

\[
\boxed{\quad \tau(XY)=\tau(YX),
\qquad X\in\mathcal A_{\mathrm{ann}},\ Y\in\mathcal I_{\mathrm{ann}}.\quad}
\tag{40}
\]

This is an algebraic ideal of continuous operators with holomorphic annular trace families. No continuity of \(\tau\) on all of \(\mathcal L_b(E)\), and no assertion that all operators in (34) are Grothendieck nuclear, is made. In particular \(\tau(T_q)=\sum_m d_mq^m=q^nZ_V(q)\).

The selected projection \(P_n\) is now an actual continuous finite-rank operator in \(\mathcal K\), and

\[
\tau(nP_n)=nd_n,
\qquad \tau(nP_nT_q)=nq^nd_n.
\tag{41}
\]

The integer-coefficient Chern chains defining \(\Xi_n\) in the [integral cyclic source](integral-derived-sewing.md) act on \(E\), and their inclusion into the relative cyclic complex of (34) preserves the actual products and cyclic differential. It realizes their complex image with the unchanged value (41). Multiplication by \(T_q\) alone is not asserted to be a cyclic chain map; the actual nonzero-mode boundary is the twisted relation \(A_sB_{-s}-q^sB_{-s}A_s\) from (39).

This includes the full modes and their upper-grade tails. It does not remove the previously computed source defects or create an integral primitive. Passing to a complex continuous-operator algebra is not a proof that the original class vanishes modulo twelve.

## The limit of a global return on this topology

The sourcewise nuclear results above coexist with a precise global limitation.

**Proposition.** For \(0<|q|<1\), the continuous operator \(T_q:E\to E\) is not Grothendieck nuclear. Consequently no continuous map \(R:E'_b\to E\) satisfies \(RJ=T_q\).

**Proof.** For a fixed homogeneous word \(w\) of length \(k\), let \(W_w(m)\) be the span of its vacuum mode words in grade \(m\). The actual commutator argument in Carpi–Raymond–Tanimoto–Tener, Lemma 3.2, gives the quantitative bound

\[
\dim W_w(m)\leq C_w(1+m)^{k-1}.
\tag{42}
\]

Indeed, a first energy mode below \(-m\) annihilates the suffix by positive energy. First modes from \(-m\) to zero contribute at most the sum of the shorter-word dimensions over grades \(0,\ldots,m\). A positive first mode commutes to the vacuum and gives finitely many fixed singular-product words of length \(k-1\). Induction starts from the one-field bound one. The merged fields need not be quasiprimary.

Enumerate all generator words \(w_1,w_2,\ldots\). Each finite sum of their spaces has polynomial grade growth. The accepted modular heat asymptotic excludes a polynomial bound on \(d_m\). Thus one can choose strictly increasing \(m_j\), functionals \(\lambda_j\in V_{m_j}^*\) annihilating \(\sum_{i\leq j}W_{w_i}(m_j)\), and \(v_j\in V_{m_j}\) with \(\lambda_j(v_j)=1\).

Let \(\varphi=\bigoplus_{j\geq1}\mathbb C\) have its locally convex direct-sum topology. The maps

\[
\pi:\mathcal D\to\varphi,
\quad \pi(x)=(\lambda_j(x))_j,
\qquad
\iota:\varphi\to\mathcal D,
\quad \iota(e_j)=v_j
\tag{43}
\]

are continuous and satisfy \(\pi\iota=1\). For each fixed source \(Q_{w_i}\), all coordinates \(j\geq i\) vanish; this proves continuity of \(\pi\) from the final topology and also proves that it is \(\varphi\)-valued. The section is continuous because every linear map from \(\varphi\) to a locally convex space is continuous. Completeness of \(\varphi\) extends the retraction to \(E\). Hence

\[
\pi T_q\iota(e_j)=q^{m_j}e_j.
\tag{44}
\]

Every bounded subset of \(\varphi\) lies in a finite-dimensional coordinate subspace. A nuclear map into \(\varphi\) has its defining output sequence in one bounded disk, so its range is finite-dimensional. The diagonal map (44) has infinite rank. Since nuclearity is preserved under continuous composition, \(T_q\) cannot be nuclear. The last assertion follows from nuclearity of \(J\) in (19). ∎

This concerns the precise completed Wightman topology. It is not the preceding arbitrary-Hilbert counterexample, and it is not a prohibition on the concrete returns (21), on the trace ideal (34), or on a construction with another state or dual topology. It explains why nuclearity after each word source cannot be silently promoted to one global nuclear annulus.

## The remaining selected comparison

The new analytic construction transports actual word products through a nuclear return, supplies cyclic trace and an ordinary Fredholm determinant, and preserves integral minor formulas when an integral model is supplied. It gives genuine operator and determinant functoriality beyond scalar sewing convergence.

The selected arithmetic step is still additional. One must compare these word-source returns with the original selected coevaluation and its full source relations, at the original integral normalization, or construct an equivalent OPE-compatible trivialization of the eta character. Formula (32) is the actual return that must be used; replacing it by the identity or inverting its Gram matrix without controlling the original coefficient lattice does not supply the comparison. The [selected determinant](nonunitary-nuclear-index.md#the-energy-determinant-and-its-critical-root) still requires a root through its critical zero, whose obstruction is \(nd_n/12\bmod\mathbb Z\). Neither the integral determinant (33) nor the complex trace (40) makes that root automatic.

No such root or integral source cancellation has been constructed. The universal Lin–Pei proposition remains unresolved.

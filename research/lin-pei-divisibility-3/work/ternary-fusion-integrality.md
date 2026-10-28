# Spectral integrality of the complete ternary source

Research date: 2026-10-28. The full [entry](../ENTRY.md) was reread for this batch. The exact fused state gives a general current-embedding constraint: an integral toral current of norm \(2m\) forces \(12\mid m\dim V_n\). This uses an actual integer-spectrum operation and its complete lower-grade current contact, without placing the fused state or its original current duals in an integral seed. In particular, a simple affine current factor at level prime to three forces the ternary assertion. The current-free case and the case where every integral toral norm is divisible by three remain.

The construction and deductions below are author derivations awaiting independent review. They retain the original cover marking, all three crossed intertwiners, and the finite bound \(k+\ell\le36n\). They do not assume unitarity, integral individual twisted modules, or a new normalization of the vacuum.

## Fixed complete return

Put

\[
D=\dim V_n,\qquad a=P_V(0),\qquad
W=V^{\otimes3},\qquad N=3n,\qquad
\Omega=\omega_1+\omega_2+\omega_3.
\]

The [actual state calculation](ternary-torsion-trace-relation.md#the-actual-fused-state) gives

\[
b=3^{6n}v_2
=\frac a9\left(2\Omega-\sum_{i<j}K_{ij}^{\kappa}\right),
\qquad
\kappa(x,y)\mathbf1=x_1y=-B(x,y)\mathbf1.
\tag{1}
\]

Each \(K_{ij}^{\kappa}\) uses the original current dual pairing. Its membership in a primal integral state lattice is not assumed. The full selected return is

\[
\mathcal J_n=\operatorname{Tr}_{W_N}o(b)-16na\Sigma_N^W,
\qquad
\Sigma_N^W=\sum_{s=1}^N\sigma_1(s)\dim W_{N-s}.
\tag{2}
\]

The [bounded kernel](ternary-jacobi-source.md) has \(w\le3n\), \(|r|\le6n\), and \(k+\ell\le36n\). Equation (1) is the exact Ward resummation of that kernel. The separate sheet contact remains \(B(\omega_i,b)=8na/3\). The original tangent scale \(q_j=2u^3Y\), of valuation \(3/4\), and the cap factor \(C_n=3^{-6n}\) remain as fixed in [the cover normalization](ternary-cover-normalization.md).

## A finite integral current operation

Let \(h\in V_1\) be semisimple with integral \(h_0\)-eigenvalues, and write

\[
\kappa(h,h)=2m.
\tag{3}
\]

For a holomorphic strongly rational VOA, \(m\in\mathbb Z\). This is [Krauel–Mason, arXiv:1103.0994v1, Theorem 2 and Proposition 2.1](https://arxiv.org/abs/1103.0994): the actual current trace is a scalar Jacobi function, and Li transport identifies its shifted vacuum weight with \(m\). The result uses strong regularity, not a positive Hermitian structure. At central charge \(24n\) its scalar modular character is trivial.

Define the actual finite spectral operation

\[
A_{h,n}=\binom{h_0}{2}\big|_{V_n}
=\frac{h_0^2-h_0}{2}\big|_{V_n}.
\tag{4}
\]

Every eigenvalue is \(r(r-1)/2\in\mathbb Z\). Therefore \(A_{h,n}\) satisfies a monic polynomial in \(\mathbb Z[X]\), obtained by taking the product over its finite set of integer eigenvalues, and its trace is an integer. This is an integral spectral statement about an actual operator; it requires no assertion that \(h\), a Sugawara denominator, or \(b\) belongs to a chosen seed.

**Proposition.** With

\[
\Sigma_n^V=\sum_{s=1}^{n}\sigma_1(s)\dim V_{n-s},
\]

one has the complete finite identity

\[
\boxed{
\operatorname{Tr}_{V_n}A_{h,n}+2m\Sigma_n^V
=\frac{mD}{12}\in\mathbb Z.
}
\tag{5}
\]

**Proof.** Set \(s_h=h_{-1}h\in V_2\). The complete normal-ordered zero mode is

\[
o(s_h)=h_0^2+2\sum_{r>0}h_{-r}h_r.
\tag{6}
\]

Every trace on a fixed grade is finite. Cyclicity between \(V_n\) and \(V_{n-r}\), together with \([h_r,h_{-r}]=2mr\), gives

\[
\operatorname{Tr}_{V_n}(h_{-r}h_r)
=2mr\sum_{j\ge1}\dim V_{n-jr}.
\tag{7}
\]

The normalized invariant form and \(L_2s_h=2m\mathbf1\) give \(B(\omega,s_h)=2m\). The actual critical trace-state identity therefore yields

\[
\operatorname{Tr}_{V_n}h_0^2+4m\Sigma_n^V
=\frac{mD}{6}.
\tag{8}
\]

Finally \(h_0\) is skew-adjoint for the original invariant form, so its trace on every grade is zero. Divide (8) by two and use (4). This proves (5). No term of the positive-mode return has been omitted. \(\square\)

The spectral monic relation in (4) is independent input to (5), unlike merely restating the selected trace as \(mD/12\). When \(m>0\), the contact can also be realized by adjoining the finite actual spaces \(V_{n-s}^{\oplus2m\sigma_1(s)}\) and the identity operator on them. The resulting finite operator has integer eigenvalues and trace \(mD/12\).

## General current-embedding restriction

Let \(\mathfrak g\subset V_1\) be a simple current ideal with affine level \(k\). [Dong–Mason, arXiv:math/0601569v1, Theorem 3.1 and Corollary 4.3](https://arxiv.org/html/math/0601569v1#S3) proves that \(k\in\mathbb Z_{>0}\), that the generated affine VOA is \(L_k(\mathfrak g)\), and that \(V\) is integrable for this affine algebra. Choose a long-root coroot \(h\), normalized so its finite Lie algebra norm is two. Then \(h_0\) has integral eigenvalues and \(\kappa(h,h)=2k\). Equation (5) proves

\[
\boxed{12\mid kD.}
\tag{9}
\]

Thus any affine simple factor with \(3\nmid k\) forces \(3\mid D\), hence \(3\mid nD\). More generally, any toral integral current with \(3\nmid m\) has this consequence, including a current in an abelian summand when its charge condition is satisfied. The argument uses a single general embedding mechanism; it does not enumerate VOA families.

In the arithmetic situation of the original ternary source, \(a\equiv D\pmod{24}\). Therefore (9), or its toral version (5), implies three-integrality of (2) whenever the available current norm is prime to three. This concludes the selected complete return in that scope even though the state (1) can still have nonintegral coefficients and the original dual current Casimir has not been made primal.

One can keep the comparison at the level of the complete scalar. Put \(\mathcal I_{h,n}=\operatorname{Tr}A_{h,n}+2m\Sigma_n^V\), \(t=(a-D)/24\in\mathbb Z\), and \(\mathcal B_3=\operatorname{CT}(E_2Z_V^3)\in\mathbb Z\). The exact complete Ward formula then gives

\[
\mathcal J_n
=8n\left(\frac{\mathcal I_{h,n}}m+2t\right)\mathcal B_3.
\]

When \(3\nmid m\), every factor on the right is integral at three. This compares the original completed return to the independently integral finite spectral trace (5); it does not claim a chain isomorphism between its auxiliary current carrier and the genus-four cover source.

Conversely, a hypothetical ternary violation with \(3\nmid nD\) must have \(3\mid m\) for every semisimple integral toral current of norm \(2m\). In particular every affine simple level must be divisible by three. This is a realizability restriction on the actual current embedding, not a proof that such a violating VOA exists or that the remaining branch is impossible.

For a fixed Cartan subalgebra, write

\[
\Lambda_V=\{h:h_0\text{ has integral eigenvalues on }V\},
\qquad
q(h)=\kappa(h,h)/2.
\tag{10}
\]

The current condition is stronger than checking only affine levels: if \(3\nmid D\), then \(q(\Lambda_V)\subset3\mathbb Z\), and polarization gives \(\kappa(\Lambda_V,\Lambda_V)\subset3\mathbb Z\). Which fractional coweights belong to \(\Lambda_V\) depends on the actual representations occurring in \(V\), so this statement retains the global current embedding. No assertion about an arbitrary root or weight lattice replacing \(\Lambda_V\) is made.

There is also a precise limit to reducing the cleared energy denominator of a long-root current. Its Heisenberg conformal vector is

\[
e_h=\frac1{4k}h_{-1}^2\mathbf1,\qquad c_h=1.
\]

A root current \(x\) with \(h_0x=2x\) is a Heisenberg highest vector of energy \(1/k\). The nonzero state \(h_{-1}^{n-1}x\in V_n\) has \(L_0^{e_h}\)-eigenvalue \(n-1+1/k\). Its nonvanishing follows by successively applying \(h_1\), whose commutator with \(h_{-1}\) is \(2k\). Thus the exact critical spectrum already retains the three-primary denominator of \(k\). The [partial-energy theorem](mirror-critical-residue.md#partial-energy-trace) does not remove that denominator merely by restricting to the critical grade.

### Actual inner orbifold transfer

The [undoubled orbifold calculation](undoubled-residue-transfer.md#inner-current-preservation) gives another consequence of the same finite operator. Work in its exact scope of an ordinary Li-twisted module and an actual eligible type-zero cyclic extension. For an inner automorphism of order three,

\[
g=\exp(2\pi ih_0/3),
\]

type zero implies \(m=3s\). Let \(u\) be the dimension of either nontrivial \(g\)-eigenspace in \(V_n\). They have equal dimension because the original form pairs charge \(r\) with charge \(-r\). Reducing the actual charge-square trace modulo three gives

\[
u\equiv\operatorname{Tr}_{V_n}\binom{h_0}{2}
\equiv sD\pmod3.
\]

Indeed (5) implies \(4\operatorname{Tr}\binom{h_0}{2}=sD-24s\Sigma_n^V\), and \(4\equiv1\pmod3\). The actual cusp relation \(D_{\mathrm{orb}}\equiv3D-8u\pmod{24}\) therefore proves

\[
\boxed{D_{\mathrm{orb}}\equiv sD\pmod3.}
\]

This is a source-independent arithmetic input to the complete ternary residue, not a supposition that \(b\) is integral. Together with the opposite-prime transfer, it preserves Lin–Pei along these actual inner type-zero order-three orbifolds whenever the original VOA satisfies it. The companion branch also obtains preservation for inner type-zero involutions from the parity of the same operator (4). No construction or positivity condition outside that branch's stated orbifold scope is inferred here.

## The fused state as commuting relative energy

The exact state (1) supplies more information than its trace. Use the orthogonal reductive decomposition

\[
V_1=\mathfrak z\perp\bigperp_s\mathfrak g_s,
\]

with affine levels \(k_s>0\), dual Coxeter numbers \(h_s^\vee\), and dimensions \(d_s\). Let \(e_{\mathfrak z}\) be the Heisenberg conformal vector and \(e_s\) the affine Sugawara conformal vector. Put

\[
e_C=\omega-e_{\mathfrak z}-\sum_s e_s.
\]

The relevant conformal vectors commute. This statement follows from their actual current OPEs; rationality of the commutant generated by \(e_C\) is not needed. In \(W\), let \(e_s^\Delta\) denote the Sugawara vector of the diagonal affine algebra at level \(3k_s\), and define

\[
e_s^{\mathrm{rel}}=\sum_{i=1}^3 e_s^{(i)}-e_s^\Delta.
\]

Use the analogous diagonal Heisenberg definition for \(e_{\mathfrak z}^{\mathrm{rel}}\), and put \(e_C^{\mathrm{tot}}=\sum_i e_C^{(i)}\).

The Sugawara normalization is

\[
e_s=\frac1{2(k_s+h_s^\vee)}
\sum_\alpha u_{\alpha,-1}u^\alpha,
\]

where \(u_\alpha,u^\alpha\) are dual for the normalized finite Lie algebra form, whereas the original Casimir in (1) is dual for \(k_s\) times that form. For this normalization see, for example, [Linshaw–Song, arXiv:2109.09050, §2.1, equations (2.8)–(2.9)](https://arxiv.org/abs/2109.09050). Expanding the diagonal quadratic state therefore gives

\[
\sum_{i<j}K_{ij}^{\kappa,s}
=\frac{3k_s+h_s^\vee}{k_s}e_s^\Delta
-\frac{k_s+h_s^\vee}{k_s}\sum_i e_s^{(i)}.
\tag{11}
\]

Consequently the actual full fused state is

\[
\boxed{
b=\frac a9\left[
2e_C^{\mathrm{tot}}
+3e_{\mathfrak z}^{\mathrm{rel}}
+\sum_s\left(3+\frac{h_s^\vee}{k_s}\right)e_s^{\mathrm{rel}}
\right].
}
\tag{12}
\]

The nonunit coefficients in (11)–(12) have not been removed. In particular, this is a decomposition over the original field, not a new integral choice of current duals. The central charge of the \(s\)-th relative vector is

\[
c_s^{\mathrm{rel}}
=\frac{3k_sd_s}{k_s+h_s^\vee}
-\frac{3k_sd_s}{3k_s+h_s^\vee}
=\frac{6k_s^2d_s}{(k_s+h_s^\vee)(3k_s+h_s^\vee)}.
\tag{13}
\]

The weighted central charges in (12) sum to \(144n\); pairing with \(\Omega\) recovers the fixed \(8na\) contact. This is a check on the original normalization, not a new integrality argument.

### An actual nonintegral critical eigenvalue

Fix a simple ideal \(\mathfrak g_k\) and \(x\ne0\) in it. The relative current

\[
v=x^{(1)}-x^{(2)}
\]

is killed by every positive diagonal affine mode. Its diagonal zero-mode representation is the adjoint representation. The diagonal Sugawara energy is \(h^\vee/(3k+h^\vee)\), so \(v\) is a primary for the relative Virasoro algebra with

\[
r_{\mathrm{rel}}=\frac{3k}{3k+h^\vee}>0.
\tag{14}
\]

Let \(L_m^{\mathrm{rel}}\) be its Virasoro modes. For \(M=3n-1\ge2\), the vector

\[
v_n=L_{-M}^{\mathrm{rel}}v\in W_{3n}
\]

is nonzero: applying \(L_M^{\mathrm{rel}}\) gives

\[
\left(2Mr_{\mathrm{rel}}
+\frac{c_{\mathrm{rel}}}{12}(M^3-M)\right)v,
\]

whose rational coefficient is positive by (13)–(14). This algebraic nonvanishing proof uses no Hermitian form. All the other commuting components of (12) act by zero on this vector. Therefore

\[
\boxed{
o(b)v_n=
\frac a9\left(9n+\frac{h^\vee}{k}(3n-1)\right)v_n.
}
\tag{15}
\]

Equation (15) rules out a universal integral critical action for \(b\). For one concrete test, take the holomorphic lattice VOA of the \(A_1^{24}\) Niemeier lattice. The lattice is obtained from the extended binary Golay code; [Tener, arXiv:1810.08168v2, Example 7.2](https://arxiv.org/abs/1810.08168v2) records this actual construction and its \(L_1(A_1)^{\otimes24}\) conformal subalgebra. It has 24 Heisenberg states and 48 root states in degree one, so

\[
n=1,\quad D=72,\quad a=72-744=-672,
\quad k=1,\quad h^\vee=2.
\]

For one of its current ideals, (15) gives

\[
o(b)v_1=-\frac{2912}{3}v_1.
\tag{16}
\]

Thus \(o(b)|_{W_3}\) does not satisfy any monic polynomial over a DVR at three, despite the integrality of its complete selected trace. This is one necessary test of the proposed stronger operator premise, not a family survey. The complete trace can cancel nonintegral spectral contributions across distinct eigenvectors and current factors.

## Complete fusion does not make every return integral

The focused [fusion spectral calculation](ternary-fusion-spectral-source.md) retains the actual three intertwiners \(R,M,L\) and the original opposite caps. In the current-free case the intermediate ground path \(k=\ell=0\) at outer grades two and three has anomaly-normalized return

\[
\mathcal R_w=3^{6n}L_wMR_w
\]

with nonzero eigenvalue

\[
\rho_{\mathrm{ground}}=\frac{16na}{81}.
\tag{17}
\]

For the Moonshine VOA, \(n=1\), \(a=-744\), and outer grade three is the actual critical grade. Its eigenvalue is \(-3968/27\), whereas the final fused operator is the integral scalar \(-496\). Hence a finite integral algebra containing all retained ground returns cannot be a universal source for the desired monic relation.

The same note keeps the complete positive-charge weight of this path in the bounded kernel:

\[
\beta_{3,0}
=\sum_{r=1}^6r^2[y^{r+6}]
(1-y^2)^{8/3}(1-y)^{16/3}
=-\frac{804448}{3^{14}}.
\tag{18}
\]

Its weighted contribution is still nonintegral. Cancellation must involve different actual return blocks. Packaging the three arrows into a cyclic block likewise gives

\[
Z_w=
\begin{pmatrix}
0&0&3^{6n}L_w\\
R_w&0&0\\
0&M&0
\end{pmatrix},
\qquad
\det(t-Z_w)=t^{\dim U_0[w]-1}(t^3-\rho_{\mathrm{ground}}).
\tag{19}
\]

For the indicated Moonshine block, all three nonzero eigenvalues have three-adic valuation \(-1\). Direct-summing analogous blocks with all the actual finite weights has cube trace \(3\mathcal J_n\). It both retains the division by three in the ordinary trace and fails the proposed integral spectral premise. These negative statements concern the explicitly constructed actual operations, not every possible future spectral realization of the completed trace.

## Remaining complete operation

The exact current-free specialization is \(b=(2a/9)\Omega\), so \(o(b)|_{W_{3n}}=(2na/3)I\). A monic integral equation for this scalar would prove the ternary assertion, but the absence of integral currents leaves (4) unavailable. The focused [fusion spectral source](ternary-fusion-spectral-source.md#exact-strength-of-the-final-critical-spectrum) proves that this particular monic condition is equivalent to the selected ternary trace integrality, whereas the tested finite algebras of retained paths impose the false stronger conditions above.

The positive conclusion is (5), and hence three-integrality of the original complete ternary return whenever the actual toral norm ideal is nonzero modulo three. Equations (15)–(19) exclude two stronger replacements: integrality of the full final critical action and a finite integral order containing the retained crossed returns. In the remaining current-free or three-divisible toral branch, a proof must supply a genuinely integral operation only after the full kernel cancellation, or a boundary that kills its canonical torsion trace. Neither is obtained here.

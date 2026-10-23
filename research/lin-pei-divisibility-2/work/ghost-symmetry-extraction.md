# Ghost symmetry extraction

## Scope

The finite charge insertion in [critical ghost reduction](critical-ghost-reduction.md) can be realized using genuine finite-order ghost automorphisms. It can even be realized in the group algebra of a pairing-preserving group of exponent \(5\), with no denominator at \(2\) or \(3\). This is a positive construction, not an obstruction to the Fourier rewrite.

The stronger requirements fail in a precise way. The selected auxiliary trace cannot be a scalar modular function for the full modular group. Its complete twisted character vector factors through the original scalar character and admits the existing formal character witness. The actual symmetry construction also retains the nilpotent weight-zero algebra of the large ghost system. These statements do not rule out a new theorem using further OPE or sewing information from a genuine holomorphic VOA.

Use

\[
k=12(n-1),\qquad n\geq2,\qquad
D_V(q)=\sum_{m\geq0}d_mq^m,\qquad
\chi_V=q^{-n}D_V,
\qquad \phi(q)=\prod_{m\geq1}(1-q^m).
\]

The critical matter theory is \(V\otimes H_{1,1}\otimes F^{\otimes k}\), where \(F\) is the \(bc(1,0)\) system. At momentum weight \(h=1-n\), an auxiliary insertion of unshifted supercharacter \(A(q)\) has relative BRST Euler trace \([q^n]D_VA\).

## Finite isometry group

For \(\mathbf a\in(\mathbb Z/M)^k\), define

\[
g_{\mathbf a}
=\zeta_M^{\sum_i a_iJ_0^i},
\qquad
g_{\mathbf a}(c^i)=\zeta_M^{a_i}c^i,
\qquad
g_{\mathbf a}(b^i)=\zeta_M^{-a_i}b^i.
\]

These are conformal vertex superalgebra automorphisms, commute with the BRST differential, and induce automorphisms of its product and bracket. Their linear combinations are chain maps; linear combination does not preserve the automorphism property.

For the standard ghost pairing,

\[
g_{\mathbf a}^{\dagger}
=\zeta_M^{\sum_i a_i}g_{-\mathbf a},
\qquad
\langle g_{\mathbf a}u,g_{\mathbf a}v\rangle
=\zeta_M^{\sum_i a_i}\langle u,v\rangle.
\tag{1}
\]

Thus the full finite charge torus acts by similitudes. Its determinant-one subgroup

\[
H_M=\{\mathbf a\in(\mathbb Z/M)^k:\ \sum_i a_i=0\}
\]

acts by isometries. The characters of \(H_M\) identify charge vectors modulo common shifts:

\[
[\mathbf r]=[\mathbf s]
\quad\Longleftrightarrow\quad
\mathbf s-\mathbf r\equiv t\mathbf1\pmod M.
\tag{2}
\]

The Fourier idempotent for this character is

\[
e_{[\mathbf r]}
=\frac1{M^{k-1}}
\sum_{a_1,\ldots,a_{k-1}\bmod M}
\zeta_M^{-\sum_{i<k}a_i(r_i-r_k)}
g_{(a_1,\ldots,a_{k-1},-\sum_{i<k}a_i)}.
\tag{3}
\]

It satisfies

\[
e_{[\mathbf r]}^\dagger=e_{[-\mathbf r]}
=e_{[\mathbf1-\mathbf r]}.
\tag{4}
\]

The adjoint is bilinear, so it does not conjugate the scalar Fourier coefficients. The formulas retain the background-charge reversal \(\mathbf r\mapsto\mathbf1-\mathbf r\). The one-copy adjoint is recorded in [Narayan, equations (20)–(22)](https://arxiv.org/pdf/1602.06505).

## Exact finite extraction

Put

\[
E(\mathbf r)=\sum_i\frac{r_i(r_i-1)}2,
\qquad R(\mathbf r)=\sum_i r_i.
\]

The auxiliary charge sector has supercharacter

\[
\frac{(-1)^{R(\mathbf r)}q^{E(\mathbf r)}}{\phi(q)^k}.
\tag{5}
\]

The original representatives \((-1^j,0^{k-j})\) do not descend unchanged to \(H_M\): adding \(\mathbf1\) produces an energy-zero representative with the same \(H_M\)-character. Instead use

\[
\rho_j=(2^j,1^{k/2-2j},0^{k/2+j}),
\qquad 0\leq j\leq n.
\tag{6}
\]

The exponents indicate multiplicities of entries. They are nonnegative, and

\[
E(\rho_j)=j,\qquad R(\rho_j)=k/2=6(n-1)\equiv0\pmod2,
\]

\[
E(\rho_j+t\mathbf1)=j+\frac{k}{2}t^2.
\tag{7}
\]

Since \(k/2>n\), no nonzero common integer shift remains in the energy range at most \(n\).

Here is an explicit modulus that turns this into an exact finite Fourier statement. Let

\[
a=\left\lfloor\frac{\sqrt{1+8n}-1}{2}\right\rfloor,
\qquad M=6a+1.
\]

Every charge vector of energy at most \(n\) has entries in \([-a,a+1]\). If two such vectors have the same \(H_M\)-character, their entrywise differences are congruent and lie in an interval of width \(4a+2<M\). They are therefore an actual common integer shift. Equation (7) proves that \(e_{[\rho_j]}\) selects exactly the charge \(\rho_j\) through energy \(n\).

Write \(\phi(q)^k=\sum_{j\geq0}h_jq^j\). The chain map

\[
U_n=\sum_{j=0}^n h_j e_{[\rho_j]}
\tag{8}
\]

has auxiliary supercharacter \(1+O(q^{n+1})\), so its relative Euler trace is \(d_n\). Its selfadjoint completion \(U_n+U_n^\dagger\) has trace \(2d_n\). The Fourier coefficients belong to \(\mathbb Z[1/M,\zeta_M]\), with \(M\) coprime to \(6\).

The selected maps are integral on charge eigenspaces. They are generally neither projectors nor finite-order automorphisms; for example, \(h_1=-k\). The actual automorphisms used in their Fourier expansions are finite-order isometries.

## Fixed exponent construction

Even growth of the modulus is unnecessary. The group \(H_5\) suffices for all \(n\), after an integral triangular adjustment of the coefficients.

The minimum energies \(r(r-1)/2\) in the five residue classes modulo \(5\) are

\[
(0,0,1,3,1).
\]

For the \(H_5\)-character of \(\rho_j\), the five common residue shifts have minimum energies

\[
j,\qquad k/2+j,\qquad 2k-4j,\qquad 2k+j,\qquad k/2+j.
\tag{9}
\]

Every nonzero-shift minimum exceeds \(n\) when \(0\leq j\leq n\). Define integral series

\[
u(q)=\sum_{r\equiv0\ (5)}(-1)^rq^{r(r-1)/2}
=1-q^{10}-q^{15}+\cdots,
\]

\[
v(q)=\sum_{r\equiv2\ (5)}(-1)^rq^{r(r-1)/2}
=q-q^6-q^{21}+\cdots.
\]

The residue-one series is \(-u\), by \(r\mapsto1-r\). Because \(k/2-2j\) is even, equation (9) gives

\[
\phi(q)^k\operatorname{str}\!\left(e_{[\rho_j]}q^{L_0}\right)
\equiv u(q)^{k-j}v(q)^j
\pmod{q^{n+1}}.
\tag{10}
\]

The right side starts with \(q^j\). Consequently there are unique integers \(c_0,\ldots,c_n\) such that

\[
\sum_{j=0}^n c_j u(q)^{k-j}v(q)^j
\equiv\phi(q)^k\pmod{q^{n+1}}.
\tag{11}
\]

This is just integral triangular inversion, or expansion of \(\phi^k/u^k\) in the integral formal parameter \(v/u=q+\cdots\). Thus

\[
\widetilde U_n=\sum_{j=0}^n c_j e_{[\rho_j]}
\in\mathbb Z[1/5,\zeta_5][H_5]
\tag{12}
\]

extracts \(d_n\), and \(\widetilde U_n+\widetilde U_n^\dagger\) extracts \(2d_n\).

The earlier small-index obstruction also survives in this genuine isometry group. The selfadjoint idempotent

\[
S_n=e_{[\rho_n]}+e_{[-\rho_n]}
\tag{13}
\]

selects exactly two states on the relative mass shell. Each auxiliary charge sector has a unique lowest state of weight \(n\), and all other factors must be their ground states. Both selected states have even auxiliary parity, because their total charges equal \(k/2\). Therefore

\[
\mathcal E_{\alpha,S_n}=2.
\tag{14}
\]

The two character classes are distinct: \(2\rho_n\) is not a constant vector modulo \(5\). The two momentum sectors \(\alpha,-\alpha\) are paired in the usual way. Equation (14) excludes a universal rule \(24\mid n\,\mathcal E_{\alpha,T}\) for all selfadjoint integral insertions arising from finite isometries whenever \(12\nmid n\).

## Vacuum and nilpotent state

The replacement in (6) also shows why a matching constant coefficient is not a recovered vacuum. The ground state of \(\rho_0\) is a product of \(k/2\) distinct \(c_0\)'s:

\[
u_0=c_0^1\cdots c_0^{k/2}|0\rangle,
\qquad (u_0)_{-1}u_0=0.
\]

It is an even weight-zero state, but it is not the identity. Its complementary charge state multiplies with it to the top exterior state

\[
\vartheta=c_0^1\cdots c_0^k|0\rangle,
\qquad \vartheta_{-1}\vartheta=0.
\]

All the characters in (6) are nontrivial on \(H_5\), so \(\widetilde U_n\) annihilates the actual vacuum. Its leading supertrace \(1\) comes from \(u_0\).

The fixed-point algebra itself does preserve the vacuum, but its weight-zero algebra is exactly

\[
\left(F^{\otimes k}\right)^{H_5}_0
=\mathbb C\,1\oplus\mathbb C\,\vartheta
\cong\mathbb C[\vartheta]/(\vartheta^2).
\tag{15}
\]

Indeed, the exterior ground charges lie in \(\{0,1\}^k\), and the only ones trivial on \(H_5\) are the two constant vectors. The inherited pairing pairs \(1\) with \(\vartheta\); the vacuum is isotropic. Thus this actual finite fixed-point construction retains a nonsemisimple weight-zero algebra and is not of CFT type. More generally, every determinant-one charge subgroup fixes both states in (15). This prevents treating the ghost construction as a new holomorphic critical VOA merely because its automorphisms and pairings are genuine.

## Jacobi determinant

Let \(q=e^{2\pi i\tau}\), \(y=e^{2\pi iz}\), with \(\vartheta_1(z|\tau)\) having periods \(1,\tau\). The one-copy product is

\[
F(y,q)=(1-y)\prod_{m\geq1}(1-yq^m)(1-y^{-1}q^m).
\]

Its normalized, centered determinant is

\[
\mathcal D(z,\tau)
=q^{1/12}y^{-1/2}F(y,q)
=-i\frac{\vartheta_1(z|\tau)}{\eta(\tau)}.
\tag{16}
\]

The standard [theta transformation](https://dlmf.nist.gov/20.7.viii) and [eta transformation](https://dlmf.nist.gov/23.18) give

\[
\mathcal D(z/\tau,-1/\tau)
=-i\,e^{\pi iz^2/\tau}\mathcal D(z,\tau),
\qquad
\mathcal D(z,\tau+1)=e^{\pi i/6}\mathcal D(z,\tau),
\]

\[
\mathcal D(z+p\tau+s,\tau)
=(-1)^{p+s}e^{-\pi i(p^2\tau+2pz)}\mathcal D(z,\tau).
\tag{17}
\]

For \(k=12(n-1)\), the gravitational multipliers cancel in the product of \(k\) copies. The Jacobi index matrix remains \(I_k/2\). Restricting to determinant-one holonomies cancels the linear pairing anomaly, not this quadratic index.

As a useful diagonal check, let \(\varphi_{-2,1}=-\vartheta_1^2/\eta^6\) and \(m=k/2=6(n-1)\). Then

\[
\prod_{i=1}^k\mathcal D(z,\tau)
=\Delta^{n-1}\varphi_{-2,1}^{\,m},
\]

\[
\Phi_V(z,\tau)
=\chi_V(\tau)\Delta(\tau)^{n-1}
\varphi_{-2,1}(z,\tau)^{6(n-1)}.
\tag{18}
\]

This is a weight-zero, index-\(6(n-1)\) weakly holomorphic Jacobi form, with leading \(q\)-order \(-1\). Equation (18) is a universal multiplication identity; it holds with \(\chi_V\) replaced by any scalar weakly holomorphic modular function.

## Complete twisted character

All spatial twists must be included, not just temporal torsion points. For \(0\leq\alpha<1\), the twist \(c\mapsto e^{2\pi i\alpha}c\) has ground charge and weight

\[
J_0=\alpha,\qquad h_\alpha=\frac{\alpha(\alpha-1)}2.
\]

The excitation energies are \(m+\alpha\) for \(c\) and \(m+1-\alpha\) for \(b\), \(m\geq0\). These conventions follow from the general twisted ghost character in [Eholzer–Fehér–Honecker, equation (2.18)](https://arxiv.org/pdf/hep-th/9708160).

Use the finite-order centralizer lift that fixes the twisted ground state. Its supertrace is

\[
P_{\alpha,\beta}(\tau)
=q^{h_\alpha+1/12}
F(e^{2\pi i\beta}q^\alpha,q).
\tag{19}
\]

The insertion measures \(J_0-\alpha\), not \(J_0\). A symmetric determinant section is

\[
C_{\alpha,\beta}(\tau)
=e^{\pi i\beta(\alpha-1)}P_{\alpha,\beta}(\tau)
=-i e^{\pi i(\alpha^2\tau+\alpha\beta)}
\frac{\vartheta_1(\alpha\tau+\beta|\tau)}{\eta(\tau)}.
\tag{20}
\]

Direct substitution in (17) gives

\[
C_{\alpha,\beta}(-1/\tau)=-i C_{\beta,-\alpha}(\tau),
\qquad
C_{\alpha,\beta}(\tau+1)=e^{\pi i/6}C_{\alpha,\beta+\alpha}(\tau),
\]

\[
C_{\alpha+p,\beta+s}
=(-1)^{p+s}
e^{\pi i(s\alpha-p\beta-ps)}C_{\alpha,\beta}.
\tag{21}
\]

Taking products supplies all independent twists of \(F^{\otimes k}\). Rational holonomies close in a finite-dimensional modular vector, provided the last phase in (21) is retained when labels are reduced modulo integers. These formulas also include the inverse spatial twists required by the ghost pairing.

There remains a finite charge anomaly even inside the isometry group. For example, take the determinant-one spatial twist

\[
\boldsymbol\alpha=(1/M,1-1/M,0,\ldots,0).
\]

Its auxiliary ground weight is \(-(M-1)/M^2\). Since \(k/12=n-1\) is integral and all oscillator spacings are multiples of \(1/M\), its \(T^M\) multiplier is

\[
\exp\!\left(2\pi iM\left[-\frac{M-1}{M^2}\right]\right)
=e^{2\pi i/M}\ne1.
\tag{22}
\]

Temporal holonomies can be chosen nontrivial on the spectator copies to avoid their zero-mode vanishing. In particular \(H_5\) still has the phase \(\zeta_5\). This does not exclude a specially chosen anomaly-free subgroup or a compensating theory; it shows that determinant one and cancellation of the gravitational multiplier do not eliminate the complete twist data.

## Scalar modular obstruction

For either finite Fourier extraction above, let

\[
A_U(q)=\operatorname{str}(Uq^{L_0})
=1+O(q^{n+1}).
\]

Its normalized auxiliary trace is

\[
\widehat A_U(\tau)
=q^{k/12}A_U(q)
=q^{n-1}\bigl(1+O(q^{n+1})\bigr).
\tag{23}
\]

It is a finite linear combination of the holomorphic untwisted functions (19), so it is holomorphic on the upper half-plane. It is nonzero and vanishes at the cusp.

**Proposition.** For \(n>1\), \(\widehat A_U\) is not a weight-zero scalar modular function for \(\mathrm{SL}_2(\mathbb Z)\), with or without a scalar character.

**Proof.** Its integer \(q\)-powers force the character of \(T\) to be \(1\). The abelianization of the modular group is generated by \(T\), so any scalar character must be trivial. If the function were invariant, it would extend holomorphically to the compact modular curve \(X(1)\). It would therefore be constant, and its vanishing at the cusp would force it to be zero, contradicting (23). \(\square\)

The selfadjoint completion has leading coefficient \(2\) and the same obstruction. Multiplication by \(\chi_V\) cannot repair it: invariance of \(\chi_V\widehat A_U\) would imply invariance of \(\widehat A_U\) wherever \(\chi_V\ne0\), hence everywhere by holomorphic continuation.

This argument uses actual functions, so it does not assume that all twist labels give linearly independent characters. A completion using additional twisted sectors can become scalar only by changing the leading auxiliary behavior in (23), introducing a nonzero constant or a pole at infinity, or leaving the stated holomorphic setting. Merely adjoining all sectors to a vector does not make the original extraction scalar.

## Full vector limitation

The normalized twisted and twined character of \(V\otimes F^{\otimes k}\) is

\[
\mathcal Z^V_{\boldsymbol\alpha,\boldsymbol\beta}(\tau)
=\chi_V(\tau)\prod_iP_{\alpha_i,\beta_i}(\tau),
\tag{24}
\]

or the equivalent phase-adjusted version using \(C\). This is the transverse matter character; the fixed-momentum and reparametrization factors in the BRST calculation are also universal and do not change the factorization through \(\chi_V\). Every modular, elliptic, and label-reduction identity in (16)–(24) is supplied by the auxiliary factor; \(\chi_V\) is a scalar invariant.

Consequently the entire system, with all spatial twists and their phases, also exists formally for every scalar integral modular function \(f\) with the same pole order. In particular the substitution

\[
\chi_V\longmapsto\chi_V+1
\tag{25}
\]

preserves this complete modular covariance, the untwisted vacuum and polar data, and coefficient integrality in the relevant cyclotomic ring. It changes the extracted value from \(d_n\) to \(d_n+1\). The known formal witness \(f=j^n+1\) in [the annulus analysis](net-relative-pairing.md) therefore passes this entire auxiliary Jacobi and twisted-character system as well. No existence of a holomorphic VOA with the deformed character is asserted.

Thus full covariance and integrality of this vector alone cannot imply \(12\mid nd_n\) when \(12\nmid n\). Any purported extra condition must use more than the identities and integrality just listed. Ordinary untwisted nonnegative character coefficients also survive addition of \(1\); supertraces and twined traces are not required to be nonnegative.

There is no hidden denominator at \(2\) or \(3\) in the finite Fourier step. For \(p=2,3\), adjoining \(\zeta_5\) gives an unramified extension of \(\mathbb Z_p\), and \(5^{k-1}\) is a unit. Fourier transformation identifies the group algebra with functions on the character group over that ring. At a determinant-one element with every eigenvalue nontrivial, the auxiliary constant supertrace \(\prod_i(1-\zeta_5^{a_i})\) is a \(p\)-adic unit, because each factor has cyclotomic norm \(5\). Its power-series factor is therefore invertible. Prime-to-\(6\) Fourier integrality itself imposes no extra factor of \(2\) or \(3\).

## Research consequence

The finite symmetry proposal succeeds as an exact realization of the selected trace, including a realization by pairing-preserving automorphisms of exponent \(5\). Its remaining limitation is not the Fourier denominator. The tuned linear combination is not a finite-order symmetry; its normalized trace cannot be scalar modular; the full twisted vector factors through a formally arbitrary scalar character; and the underlying invariant algebra retains the nilpotent ground algebra (15).

A general proof would need an additional structure specific to the tuned insertion, supplied by genuine holomorphy or nondegenerate OPE sewing of \(V\), that is absent from the formal replacement (25) and from the two-state projector (13). This note neither supplies such a theorem nor constructs a counterexample to the original VOA statement.

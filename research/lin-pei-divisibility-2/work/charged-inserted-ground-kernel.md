# Charged inserted ground kernel

Author derivation, 2026-10-27, batch 44, continuing from `6566892`. The [entry](../ENTRY.md) was reread in full, together with the current Next step. This note uses the actual spectra of the magnetic twisted columns and their lowest-space twisted Zhu relations. It reduces the entire first-factor fused trace kernel, including every regular OPE coefficient, to at most five actual return matrices. Its constant matrix is prescribed by the original coevaluation.

This is additional insertion data beyond the signed modular carrier and its Fourier lattice. The resulting tensor formula gives an explicit constraint on a polar coefficient of the original Ward function at the transformed cusp. The [fractional moment](charged-inserted-fractional-moment.md) separately transports the complete source system back to the original constant \(b_{N-1}\). No identification of the polar coefficient with that constant is made.

## Actual electric ground

Keep

\[
h=nm,\qquad N=2h,\qquad
A=\bigoplus_aU_{a,0},\qquad
\gamma|_{U_{a,0}}=\zeta_m^a,
\qquad m>\max(2n,3)\text{ prime}.
\tag{1}
\]

Let \(1\leq j<m\), \(\alpha=j/m\), and use the actual magnetic twisted column

\[
\mathcal A_j=A(\gamma^{-j})\big|_U
=\bigoplus_aU_{a,-j}.
\tag{2}
\]

The convention is that a charge-one field has mode indices in \(\alpha+\mathbb Z\). It lowers conformal weight by \(s\) when its mode index is \(h-1+s\). This fixes the signs in all formulas below.

Define

\[
\ell=
\begin{cases}
1,&V_1\ne0,\\
2,&V_1=0,
\end{cases}
\qquad d_\ell=\dim V_\ell.
\tag{3}
\]

The lowest conformal-weight subspace of \(\mathcal A_j\) is

\[
\boxed{E_j=(U_{0,-j})_\ell,\qquad
\dim E_j=d_\ell.}
\tag{4}
\]

Indeed, in physical \(V^{\otimes m}\), the nontrivial electric eigenspaces at the first positive seed weight are the Fourier copies of \(V_\ell\). The vacuum has electric charge zero. Every constituent with \(a\ne0\) has weight at least \(h-n/m>2\), by the actual cyclic twisted character. Thus no other constituent occurs at (4). When \(V_1=0\), the nonzero conformal vector ensures \(d_2>0\).

For a residue \(r\in\{1,\ldots,m-1\}\), set

\[
\kappa_r=\min\{k\geq-n:k\equiv r\pmod m,
\quad V_{n+k}\ne0\},\qquad
\nu_r=\frac{\kappa_r-r}{m}.
\tag{5}
\]

These parameters retain the actual low seed spectrum. They satisfy

\[
\boxed{\nu_r\in\{-1,0\},\qquad
\chi_j:=-\nu_j-\nu_{m-j}\in\{0,1\}.}
\tag{6}
\]

To see the first assertion, the only possible negative representative is \(r-m\), whereas \(V_{n+r}\ne0\): the Virasoro vector \(L_{-(n+r)}\mathbf1\) is nonzero whenever \(n+r\geq2\), since its pairing with \(L_{n+r}\) has the nonzero central term. The two negative representatives for \(j,m-j\) cannot both be at least \(-n\), because \(m>2n\). For example, the vacuum makes \(\nu_{m-n}=-1\). All other choices in (5) use the actual low-weight spaces rather than a hypothetical gap.

The first charged targets of the original top fields have exact lowest weights

\[
\rho_-=h+\frac{\kappa_j}{m}
\quad\text{on }U_{-1,-j},\qquad
\rho_+=h+\frac{\kappa_{m-j}}m
\quad\text{on }U_{1,-j}.
\tag{7}
\]

The character formulas used here were established in [the actual dihedral character calculation](charged-dihedral-character.md#normalization); no insertion integrality is inferred from them.

## Original fused matrix

Retain the original primary top bases

\[
u_i\in H=(M_1)_h,\qquad
v^k\in(M_{-1})_h,\qquad
B(u_i,v^k)=\delta_{ik}.
\tag{8}
\]

For every ordinary state weight \(s\geq0\), define the matrix

\[
(A_{j,s})_{ki}
=(-1)^h\operatorname{Tr}_{E_j}
o_{\gamma^{-j}}\bigl((u_i)_{2h-s-1}v^k\bigr),
\qquad
A_j(z)=\sum_{s\geq0}A_{j,s}z^s.
\tag{9}
\]

The source state in (9) is neutral, so its degree-preserving action on the twisted module is defined. The normalization gives

\[
\boxed{A_{j,0}=d_\ell I_H.}
\tag{10}
\]

Put \(D=2h-1\) and define the complete singular polynomial

\[
F_j(t)=\sum_{s=0}^{D}
\binom{h+t-1}{D-s}A_{j,s}.
\tag{11}
\]

This uses exactly one of the original dual top inputs in each matrix entry. Its degree is at most \(D\), and

\[
[t^D]F_j(t)=\frac{d_\ell}{D!}I_H.
\tag{12}
\]

For every allowed \(s\in\alpha+\mathbb Z\), the actual twisted commutator gives

\[
\boxed{
(F_j(s))_{ki}
=(-1)^h\operatorname{Tr}_{E_j}
\left[(u_i)_{h-1+s},(v^k)_{h-1-s}\right].}
\tag{13}
\]

This identity is taken on the genuine lowest space (4); it is not an application of the lowest-space Zhu algebra at the original critical tensor grade \(N\).

## Consecutive spectral zero

In the first ordering of (13), \(v^k\) takes \(E_j\) to the charge-minus constituent at weight \(\ell+s\). In the reverse ordering, \(u_i\) takes it to the charge-plus constituent at weight \(\ell-s\). Both products are zero when

\[
\ell+s<\rho_-,\qquad \ell-s<\rho_+.
\tag{14}
\]

Substitute \(s=\alpha+r\) and (7). The exact resulting interval is

\[
\boxed{F_j(\alpha+r)=0
\quad\text{for}\quad
\ell-h-\nu_{m-j}\leq r\leq h+\nu_j-\ell-1.}
\tag{15}
\]

Let

\[
r_0=\ell-h-\nu_{m-j},\qquad
R_j=2h-2\ell-\chi_j,\qquad
d_j=D-R_j=2\ell+\chi_j-1\leq4.
\tag{16}
\]

Thus (15) is a string of \(R_j\) consecutive zeros. Newton interpolation at \(\alpha+r_0\) gives the exact matrix polynomial

\[
\boxed{
F_j(t)=\sum_{a=R_j}^{D}M_{j,a}
\binom{t-\alpha-r_0}{a},\qquad
M_{j,a}=\Delta^aF_j(\alpha+r_0).}
\tag{17}
\]

There are only \(d_j+1=2\ell+\chi_j\leq5\) coefficients. Its highest coefficient is prescribed:

\[
\boxed{M_{j,D}=d_\ell I_H.}
\tag{18}
\]

These zeros and (18) are actual insertion constraints. An arbitrary coefficient vector in the modular representation does not supply the mode products or the first-factor polynomial in (11)–(13).

## Full regular kernel

The lowest-space twisted Zhu relation, in the mode convention fixed after (2), is

\[
o_{\gamma^{-j}}\left(
\operatorname{Res}_z
\frac{(1+z)^{h-1+\alpha}}{z^{a+1}}
Y(u_i,z)v^k\right)\Big|_{E_j}=0
\qquad(a\geq0).
\tag{19}
\]

This is [Dong–Li–Mason, *Twisted representations of vertex operator algebras*, Lemma 2.2(i) and Theorem 5.3](https://arxiv.org/html/q-alg/9509005v1). Their older twist label uses the opposite eigenvalue convention to the later modular-invariance paper; the fractional mode \(\alpha\), and hence the exponent in (19), is the datum used here. Equation (19) includes the regular products, starting at the index \(-1\).

Taking the original trace in (19) says precisely that

\[
P_j(z):=(1+z)^{h-1+\alpha}A_j(z)
\quad\text{is a polynomial of degree at most }D.
\tag{20}
\]

Moreover (11) becomes

\[
F_j(t)=[z^D](1+z)^{t-\alpha}P_j(z).
\tag{21}
\]

Set

\[
Q_j(z)=\sum_{a=R_j}^{D}M_{j,a}z^{D-a}.
\tag{22}
\]

Substituting (17) into (21) gives
\(P_j(z)=(1+z)^{-r_0}Q_j(z)\). This equality is an equality of polynomials: \(-r_0\geq0\), and the degree of the displayed product is at most \(D\). The full kernel is therefore

\[
\boxed{
A_j(z)
=(1+z)^{1-\ell-\alpha+\nu_{m-j}}Q_j(z),
\qquad \deg Q_j\leq d_j\leq4,
\qquad Q_j(0)=d_\ell I_H.}
\tag{23}
\]

The equality is in formal power series at zero. It determines every ordinary regular coefficient \(A_{j,s}\), not only the singular polynomial. In particular, the number of matrix parameters is bounded independently of \(m\), \(n\), and the charged top weight.

## Five actual threshold returns

The coefficients in (23) have explicit original source returns. For \(0\leq r\leq d_j\), put

\[
s_r=\alpha+h+\nu_j-\ell+r,
\qquad
(B_{j,r})_{ki}
=(-1)^h\operatorname{Tr}_{E_j}
(u_i)_{h-1+s_r}(v^k)_{h-1-s_r}.
\tag{24}
\]

Here \(s_r>0\), so the other ordering in (13) kills the lowest space. Thus

\[
B_{j,r}=F_j(s_r).
\tag{25}
\]

The intermediate space is exactly

\[
(U_{-1,-j})_{\,h+\kappa_j/m+r}.
\tag{26}
\]

Under its actual cyclic twisted construction, this is the seed grade \(n+\kappa_j+mr\). The range \(0\leq r\leq d_j\leq4\) is fixed; these are actual fractional-mode paths through the first few charged grades above their threshold, not new coevaluations on those grades.

Writing \(Q_j(z)=\sum_{s=0}^{d_j}Q_{j,s}z^s\), the finite inversion is

\[
\boxed{
Q_{j,s}
=\sum_{r=0}^{d_j-s}
(-1)^{d_j-s-r}
\binom{D-s}{R_j+r}B_{j,r}
\qquad(0\leq s\leq d_j).}
\tag{27}
\]

In particular, the prescribed coevaluation gives the nonhomogeneous matrix relation

\[
\boxed{
\sum_{r=0}^{d_j}(-1)^{d_j-r}
\binom D{R_j+r}B_{j,r}=d_\ell I_H.}
\tag{28}
\]

For a direct verification, (21)–(23) give
\(B_{j,r}=[z^D](1+z)^{R_j+r}Q_j(z)\). This triangular binomial system has the inverse (27). An exact rational author calculation checked 180 new zero and inversion identities in the abstract parameter cases used by this derivation; no VOA-family divisibility scan was performed.

## Coupled tensor ground coefficient

Let \(F_R=A(R)_{\rho_R}\) be the one-dimensional reflection-twisted ground space, with

\[
\rho_R=\frac{3n(m-1)}4.
\tag{29}
\]

Keep the actual reflection \(R\) on the original top inputs. Define two second-factor matrix series, including regular terms,

\[
\begin{aligned}
(B_{Q,s})_{ki}
&=(-1)^h\operatorname{Tr}_{F_R}
o_R\bigl((u_i)_{2h-s-1}Rv^k\bigr),\\
(B_{J,s})_{ki}
&=(-1)^h\operatorname{Tr}_{F_R}
o_R\bigl((Ru_i)_{2h-s-1}Rv^k\bigr),\\
B_P(z)&=\sum_{s\geq0}B_{P,s}z^s,
\qquad P=Q,J.
\end{aligned}
\tag{30}
\]

Every factor is a lowest space. Consequently the degree-preserving trace of a tensor state at their total lowest energy is the product of the two individual degree-preserving traces: any nonzero redistribution would lower one factor below its lowest weight. Expanding the same original tensor coevaluation therefore gives

\[
\boxed{
\sum_{d\geq0}
\operatorname{Tr}_{E_j\otimes F_R}
o_{g_j}(c_{P,d})z^d
=\operatorname{Tr}_H\bigl(A_j(z)B_P(z)\bigr).}
\tag{31}
\]

Here \(c_{P,d}=\sum_I(Px_I)_{4h-d-1}y^I\) is the original ordinary-weight Casimir component. No trace factor is commuted through an extra physical mark.

For the full integer-valued polynomial, put
\(L_{P,j}(t)=\operatorname{Tr}_{E_j\otimes F_R}o_{g_j}(\mathcal C_P(t))\). Equations (23) and (31) give the finite first-factor reduction

\[
\boxed{
L_{P,j}(t)
=\sum_{r=0}^{d_j}
\operatorname{Tr}_H\left(
Q_{j,r}\,[z^{4h-1-r}]
(1+z)^{2h+t-\ell-\alpha+\nu_{m-j}}B_P(z)
\right).}
\tag{32}
\]

Thus the complete charged and neutral tensor ground polynomials share the same at-most-five actual first-factor matrices. Their second-factor kernels remain actual reflection-twisted fused products; they have not been replaced by characters.

For the original Ward component, let \(k=4h-1\). The exact column transport in the fractional-moment note now gives the explicit cusp coefficient

\[
\boxed{
[q^{\ell+\rho_R-N}](x_{1,0}|_kS)
=\frac1m\sum_{j=1}^{m-1}\zeta_m^jL_{Q,j}(0).}
\tag{33}
\]

The omitted zero column has identically zero Ward trace by charge antisymmetry. The exponent in (33) is the actual lowest energy of every remaining column. Equation (32), with (27)–(28), is therefore a finite actual-source condition on the polar data of the original modular function. The constant \([q^0]x_{1,0}=b_{N-1}\) is still the distinct coefficient isolated by the complete moment in the companion note.

## Conductor and scope

Let \(\mathcal O\) be a DVR above two or three. The numbers \(\alpha\), \(\alpha+r_0\), and the exponent in (23) lie in \(\mathbb Z_p\), since \(m\) is a unit. Their binomial coefficients are \(p\)-integral. Thus, if the actual first-ground traces \(A_{j,s}\), \(0\leq s\leq D\), have been cleared by a specified scalar \(c_j\), the following all hold with that same scalar:

\[
\boxed{
c_jM_{j,a},\quad c_jQ_{j,r},\quad c_jB_{j,r},\quad
c_jA_{j,s}\in\operatorname{Mat}_{\dim H}(\mathcal O)
\quad(s\geq0).}
\tag{34}
\]

For (17), translate the original binomial basis by the \(p\)-integral number \(\alpha+r_0\), then take integer finite differences. For (23), expand its \(p\)-integral binomial power. Formula (27) is integral without a change of basis. These operations introduce no square-bracket factorial or new dyadic half. They propagate the stated finite trace conductor to every regular coefficient.

The scalar \(c_j\) must nevertheless retain both the original top-dual cost and any actual cost of its action on the twisted ground \(E_j\). The full magnetic state order alone does not supply that twisted trace premise. The second-factor traces in (30) have their own retained conductor, and the original tensor coevaluation in (31) contains both original top-dual inputs. No perfect pairing or new intermediate inverse Gram is assumed.

The new constraint is the full kernel (23), its at-most-five threshold-return realization (27)–(28), and its actual tensor gluing (32)–(33). It goes beyond a spectral lower bound and keeps all regular products. It does not prove that (33) is nonzero, exclude every possible completion of the formal Eisenstein Ward vector by actual higher source data, or force an extra factor on \(b_{N-1}\). The remaining task is to constrain the retained second-factor kernels and their contraction with these few first-factor matrices, then use the complete original-component moment at its stated conductor.

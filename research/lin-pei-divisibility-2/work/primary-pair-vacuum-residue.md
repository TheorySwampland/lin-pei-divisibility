# Primary-pair vacuum residue

Research date: 2026-10-25. The entry and current next step were read in full. This note gives a coefficientwise dyadic congruence for the actual completed primary-pair trace, including a symmetrized integral pair with a possible half-integral state tensor. It also identifies the conductor at which the two-zero-mode trace can first affect the selected arithmetic obstruction. No unit primary pairing or integral VOA form is asserted universally.

## Actual trace and integral input

Use the notation of the [primary-pair multiplication relation](primary-pair-constant-relation.md). Thus $V$ is eligible, $c=24n$, $Z=P(j)$, and

\[
C=\sum_i u_i\otimes v_i,\qquad
r=\sum_i\langle u_i,v_i\rangle,
\]

where the states are actual weight-four Virasoro primaries. Write

\[
K_d=\sum_i u_i[7-d]v_i,\qquad
T_C=\sum_i\operatorname{Tr}_V o(u_i)o(v_i)q^{L_0-n},
\]

and

\[
\mathcal M_C=F_{K_8}-T_C+\frac{E_2}{12}F_{K_6},
\qquad
\mathcal D_C(j)=\frac{\mathcal M_C}{E_4^2}.
\tag{1}
\]

The actual Zhu trace identity makes $\mathcal D_C$ a polynomial of degree at most $n$. The normalization is the one in [Dong–Mason, equation (3.7)](https://arxiv.org/html/math/0201318#S3), with the Eisenstein series here normalized to have constant coefficient one.

For the integral statements, supply a graded ordinary OPE lattice $\Lambda$ over a DVR $\mathcal O$ of residue characteristic two, containing the vacuum primitively. Its ordinary modes preserve the lattice. Assume first that $C$ belongs to the tensor product of the integral primary lattices. The invariant form and contraction are those of the actual VOA; primitivity of the vacuum makes $r\in\mathcal O$. Valuations are normalized by $v_p(p)=1$.

Symmetry of $C$ is not needed for the following trace congruence. It is needed for the earlier state projection, and will be restored without a trace conductor cost below.

## Coefficientwise dyadic congruence

For the ordinary products

\[
A_m=\sum_i (u_i)_m v_i,
\]

the finite expansion of the bracket return is

\[
K_8=\sum_{m=-1}^7 a_m A_m,
\]

where

\[
(a_{-1},\ldots,a_7)
=\left(1,\frac72,\frac{53}{12},\frac{55}{24},
\frac{251}{720},-\frac3{160},\frac{271}{60480},
-\frac{191}{120960},\frac{2497}{3628800}\right).
\tag{2}
\]

The relevant valuations are

\[
\begin{array}{c|rrrrrrrrr}
m&-1&0&1&2&3&4&5&6&7\\ \hline
v_2(256a_m)&8&7&6&5&4&3&2&1&0.
\end{array}
\tag{3}
\]

Every $F_{A_m}$ is coefficientwise integral. The only possible nonvacuum term in $256F_{K_8}$ modulo four is $A_6\in V_1$. Its trace is exactly zero on every grade: a weight-one zero mode is skew-adjoint for the invariant bilinear form, and characteristic-zero trace is invariant under adjoint. This is the invariant-form identity in [Dong–Mason, equation (2.5)](https://arxiv.org/html/math/0201318#S2); it requires no positive Hermitian form. The remaining term is $A_7=r\mathbf1$, and

\[
256a_7=\frac{2497}{14175}\equiv3\pmod4.
\tag{4}
\]

The ordinary two-zero-mode trace $T_C$ is integral. The finite expansion of $F_{K_6}/12$ has dyadic denominator at most $2^4$, so its contribution after multiplication by $256$ is divisible by $16$. Therefore

\[
256\mathcal M_C\equiv3rP(j(q))\pmod{4\mathcal O((q))}.
\tag{5}
\]

Since $E_4^2\equiv1\pmod{16}$, division by $E_4^2$ preserves (5). The triangular leading terms $j^a=q^{-a}+O(q^{1-a})$ identify polynomial coefficient integrality and congruences from their Fourier expansions. Consequently

\[
\boxed{\quad
256\mathcal D_C(j)-3rP(j)\in4\mathcal O[j].
\quad}
\tag{6}
\]

This is a polynomial congruence, not merely a numerical statement at a CM point. In particular, the putative missing improvement cannot be attributed to an unexamined cancellation with the integral two-zero-mode trace: that trace is already zero at the displayed arithmetic resolution.

## Symmetrization without trace loss

Suppose $u,v$ are integral actual primaries and form

\[
C_{\mathrm{sym}}=\frac12(u\otimes v+v\otimes u).
\tag{7}
\]

The state tensor can have conductor one at two. Nevertheless,

\[
\mathcal M_{C_{\mathrm{sym}}}=\mathcal M_{u\otimes v},
\qquad
\mathcal D_{C_{\mathrm{sym}}}=\mathcal D_{u\otimes v},
\qquad
r_{C_{\mathrm{sym}}}=\langle u,v\rangle.
\tag{8}
\]

Indeed, trace cyclicity gives $\operatorname{Tr}o(u)o(v)=\operatorname{Tr}o(v)o(u)$ grade by grade. Bracket skew symmetry gives

\[
F_{u[k]v}=(-1)^{k+1}F_{v[k]u},
\]

because every positive bracket-translation term has zero one-point trace. Here $L[-1]=L_{-1}+L_0$, and the two ordinary zero-mode contributions cancel on each homogeneous component. All bracket indices entering (1) and its Zhu completion are odd. This proves (8).

Thus (6) applies unchanged to (7), and to sums of such tensors, even when the symmetric state tensor itself is only half-integral. The spare conductor in the earlier nonvacuum-return lemma does not produce an additional dyadic cancellation in the completed pair trace.

## Selected residue and conductor threshold

Since $1728\equiv0\pmod4$, equation (6) gives

\[
256n\mathcal D_C(1728)\equiv3nrP(0)\pmod4.
\tag{9}
\]

Under the integral or symmetrized-integral hypotheses above, the selected bound

\[
v_2(\mathcal D_C(1728))\ge-6-v_2(n)
\tag{10}
\]

is therefore equivalent to $nrP(0)\in4\mathcal O$. If $r$ is a unit, this is exactly the unresolved dyadic target. The coefficientwise result identifies why this equivalence occurs: the two surviving bits are the actual vacuum contraction in the coordinate change.

For a general rational tensor, retain its conductor over a supplied ordinary OPE lattice at the chosen prime $p=2$ or $3$. If $p^sC$ is integral, the ordinary two-zero-mode trace has coefficient valuations at least $-s$. The exact constant-coefficient extractor from the [critical pair operator](critical-pair-zhu-return.md) is

\[
\mathcal D_C(0)
=\operatorname{CT}_q\!\left[
\frac{E_6}{E_4^3}\mathcal M_C\right].
\tag{11}
\]

The kernel has integral coefficients and constant coefficient one. Thus the contribution of $T_C$ to this selected constant still has valuation at least $-s$; the extraction itself introduces no denominator. It can affect the dyadic obstruction $256n\mathcal D_C(0)\bmod4$ only if

\[
s\ge7+v_2(n).
\tag{12}
\]

At three, the required bound is $v_3(\mathcal D_C(1728))\ge-2-v_3(n)$. The analogous resolution $27n\mathcal D_C(0)\bmod3$ can see the two-zero-mode trace only if

\[
s\ge3+v_3(n).
\tag{13}
\]

These are necessary conductor thresholds for that particular trace contribution to the constant coefficient to matter, not sufficient criteria for cancellation. At a larger conductor, the nonconstant polynomial terms evaluated at $1728$ also require their own bounds; the integral-case passage from the constant coefficient to the CM value is not asserted unchanged. The mode-return term and its own conductor remain. In particular, one cannot use a highly divided coevaluation tensor to activate the two-zero-mode trace and then apply the nonvacuum-return bounds for an integral tensor.

## Scope of the obstruction

The new calculation determines every coefficient of the completed pair trace modulo its two surviving dyadic bits, and shows that ordinary half-symmetrization does not change them. It does not prove the desired vanishing. A useful new input must control the actual selected bracket-return operator, or supply a rational tensor with quantitatively controlled multiplication and pairing conductors at the resolution in (12)–(13). Existence of a unit primary contraction, perfection of a primary Gram matrix, and a universal integral OPE lattice remain separate assumptions.

# The negative-flip primary modular block

Research date: 2026-10-28. All four canonical transposition one-point blocks of the actual weight-four primary \(R_p\) admit complete formulas in the original character. Their modular transformations, cusp expansions and twisted-sector phases are explicit. The negative-flip block is a scalar weight-four block for \(\Gamma_0(2)\), not a scalar full-level block.

The actual twisted OPE gives a sharp arithmetic boundary: for odd \(n\), every eigenvalue of the unscaled \(R_p\) on a nonzero finite twisted grade has normalized dyadic valuation \(-6\). Its integral untwisted tensor expression therefore cannot be promoted to integral twisted action. The negative-flip block has a corresponding unavoidable denominator at the other cusp.

The computed canonical block constraints are formally insensitive to the desired parity: replacing an integral modular character \(f\) by \(f+2\) preserves those transformation and coefficient conditions while flipping the selected negative-block parity for odd \(n\). This is a formal block calculation, not a VOA realization or a divisibility counterexample. No new parity relation is obtained from these blocks alone. These are author derivations awaiting independent review.

## Original state and normalization

Let \(V\) be an eligible VOA with
\[
c=24n,\qquad
f(\tau)=Z_V(\tau)=q^{-n}P(q),\qquad
P(q)=\sum_{m\ge0}d_mq^m,\qquad D=d_n.
\]
Put
\[
a=120n+11,\qquad b=60n+11,
\qquad U=L_{-2}^2\mathbf1,\qquad W_4=L_{-4}\mathbf1.
\]
The actual invariant primary is
\[
\boxed{
R_p=30n(U^{(1)}+U^{(2)})
-b(\omega\otimes\omega)
-18n(W_4^{(1)}+W_4^{(2)}).
}
\tag{1}
\]
Its established invariant norm is
\[
B(R_p,R_p)=(12n)^2ab.
\tag{2}
\]
The factor \(12n\) has not been divided out. On the negative flip module
\(\mathscr A=(S\otimes S)^-\cong\Lambda^2S\), the original physical pairing is twice the determinant pairing. Its physical dual retains that factor.

Let \(\sigma\) exchange the two copies. Denote the four unprojected primary traces by
\[
\mathcal A=F_{1,1},\qquad
\mathcal B=F_{1,\sigma},\qquad
\mathcal C=F_{\sigma,1},\qquad
\mathcal D=F_{\sigma,\sigma}.
\]
The first label specifies the twisted sector and the second its centralizer insertion. Every block uses the same original state (1).

Write \(\partial=(2\pi i)^{-1}d/d\tau\). Expressions such as
\((\partial f)(2\tau)\) mean differentiation in the original argument before substitution; they are not \(\partial(f(2\tau))\).

## The untwined block

The accepted actual normal-product identities are
\[
\mathsf Z(U;q)
=\Theta^2P+(2+4S_1)\Theta P+4n(S_3-S_1)P,
\qquad
\mathsf Z(W_4;q)=3\Theta P,
\]
where \(S_j=\sum_{r\ge1}r^jq^r/(1-q^r)\).
The tensor cross-state has ordinary trace \((\Theta P)^2\), because its nonzero mode shifts change the individual tensor grades.

Substituting these complete expressions into (1), restoring \(q^{-2n}\), and retaining the ordinary descendant constants gives
\[
\boxed{
\mathcal A(\tau)
=60n f\,\partial^2f
-b(\partial f)^2
-10nE_2 f\,\partial f
+n^2E_4f^2.
}
\tag{3}
\]
Equivalently the first and third terms combine into
\(60n f(\partial^2f-\frac16E_2\partial f)\).
Thus (3) is a genuine full-level weight-four expression, as required for the untwined trace of the primary on the holomorphic two-copy VOA. This full-level statement does not apply to its negative-flip summand separately.

## The twined block keeps the nonzero exchange returns

The swap trace is different from the ordinary tensor trace. Put \(Q=q^2\) and
\[
H_j(q)=S_j(q)-S_j(Q)
=\sum_{r\ge1}\frac{r^jq^r}{1-q^{2r}}.
\]
The exact swap return is
\[
\begin{aligned}
\operatorname{Tr}_{V\otimes V}
\left(\sigma\,o(\omega\otimes\omega)q^{L_0^{\rm tot}}\right)
={}&(\Theta_Q^2P)(Q)
+4H_1(q)(\Theta_QP)(Q)\\
&+4n(H_3(q)-H_1(q))P(Q).
\end{aligned}
\tag{4}
\]
Indeed a nonzero shift \(r\) exchanges the two physical grades, and rectangular trace cyclicity gives the actual return
\[
\operatorname{Tr}_V(L_rL_{-r}Q^{L_0})
=\frac{1}{1-Q^r}
\left(2r\Theta_Q+2n(r^3-r)\right)P(Q).
\]
Both signs of \(r\) contribute to (4). Replacing the swap trace by the zero-shift term alone would lose the level-two contact.

The same swap gives
\(\operatorname{Tr}(\sigma\,o(U^{(1)}+U^{(2)}))=2\mathsf Z(U;Q)\)
and the analogous \(W_4\) formula. The complete result is
\[
\boxed{
\begin{aligned}
\mathcal B(\tau)
={}&-11(\partial^2f)(2\tau)\\
&+\frac{bE_2(\tau)-aE_2(2\tau)}6\,(\partial f)(2\tau)\\
&+\frac n{60}\bigl(aE_4(2\tau)-bE_4(\tau)\bigr)f(2\tau).
\end{aligned}}
\tag{5}
\]
The displayed rational constants are a reorganized form of integral ordinary mode traces. No integrality at another cusp is inferred from them.

## The actual twisted covering field and its contact

The child [twisted-primary calculation](twisted-primary-block.md) uses the explicit [Barron–Dong–Mason construction](https://arxiv.org/abs/math/9803118). On the underlying \(V\), the twisted conformal operator is
\[
H_\sigma=\frac H2+\frac{3n}{2},\qquad
H_\sigma-2n=\frac{H-n}{2}.
\tag{6}
\]
Let \(w=z^{1/2}\), \(\mathcal T(w)=Y(\omega,w)\), and
\(\Lambda=U-\frac35W_4\). The full covering field simplifies to
\[
\boxed{
Y_\sigma(R_p,z)
=\frac1{16z^2}
\left[
30n\bigl(Y(\Lambda,w)+Y(\Lambda,-w)\bigr)
-b\,\mathcal T(w)\mathcal T(-w)
\right].
}
\tag{7}
\]
The explicit single-sheet Schwarzian terms cancel in this primary combination. The separated-sheet product in (7) still has the complete stress OPE
\[
\mathcal T(w_1)\mathcal T(w_2)
=:\mathcal T(w_1)\mathcal T(w_2):
+\frac{c/2}{(w_1-w_2)^4}
+\frac{2\mathcal T(w_2)}{(w_1-w_2)^2}
+\frac{\partial_{w_2}\mathcal T(w_2)}{w_1-w_2}.
\tag{8}
\]
At \(w_1=w,w_2=-w\), its coefficient of \(w^{-4}\) is
\[
H^2-\frac12H
+2\sum_{k>0}(-1)^kL_{-k}L_k+\frac c{32}I.
\]
The cross-sheet central contact survives the cancellation of the explicit Schwarzians.

With \(P_k=L_{-k}L_k\), the resulting actual zero mode is
\[
\boxed{
\begin{aligned}
o_\sigma(R_p)
={}&-\frac{11}{16}H^2
+\frac{84n+11}{32}H
-\frac{3nb}{64}I\\
&+\frac a8\sum_{k>0,\ k\ {\rm odd}}P_k
-\frac{11}{8}\sum_{k>0,\ k\ {\rm even}}P_k.
\end{aligned}}
\tag{9}
\]
Every return sum is finite on a fixed underlying grade. The full normal-order and OPE derivation is retained in the child note; no integral twisted action is assumed.

## The third and fourth block

Let \(z=\tau/2\). Applying the actual graded return identity to (9) gives
\[
\boxed{
\begin{aligned}
\mathcal C(\tau)
={}&-\frac{11}{16}(\partial^2f)(z)\\
&+\frac{4bE_2(\tau)-aE_2(z)}{96}\,(\partial f)(z)\\
&+\frac n{960}\bigl(aE_4(z)-16bE_4(\tau)\bigr)f(z).
\end{aligned}}
\tag{10}
\]
The derivative in this formula is the covering derivative:
\(\partial_\tau f(\tau/2)=\frac12(\partial f)(\tau/2)\).
This factor is part of the physical cover normalization.

Use the canonical conformal-spin centralizer lift
\[
\gamma=e^{2\pi iH_\sigma}=(-1)^{H+n}.
\tag{11}
\]
Its \(+\) eigenspace consists of the integral twisted conformal weights. The fourth block is exactly
\[
\boxed{\mathcal D(\tau)=\mathcal C(\tau+1).}
\tag{12}
\]
The auxiliary lift \((-1)^H\) fixing the twisted ground state differs by \((-1)^n\); it is not substituted in (12).

Equations (3), (5), (10) and (12) are all four blocks with the original state and phase. The corresponding ordinary permutation characters are
\[
f(\tau)^2,\qquad f(2\tau),\qquad
f(\tau/2),\qquad f((\tau+1)/2).
\]
These character formulas fix the same centralizer normalization.

## Complete modular and cusp comparison

Use the weight-four slash action. The actual [orbifold modular covariance](https://arxiv.org/abs/q-alg/9703016) agrees with the following identities, which can also be checked directly in (3), (5), and (10):
\[
\begin{array}{c|cccc}
&\mathcal A&\mathcal B&\mathcal C&\mathcal D\\ \hline
S&\mathcal A&\mathcal C&\mathcal B&\mathcal D\\
T&\mathcal A&\mathcal B&\mathcal D&\mathcal C.
\end{array}
\tag{13}
\]
For example, the anomalous terms in the \(E_2\) transformation cancel in
\(\mathcal B|_4S=\mathcal C\); this is why both \(E_2(\tau)\) and \(E_2(2\tau)\) are required in (5).

The four actual eigenspace traces are
\[
F_+=\frac{\mathcal A+\mathcal B}{2},\qquad
F_-=\frac{\mathcal A-\mathcal B}{2},\qquad
G_+=\frac{\mathcal C+\mathcal D}{2},\qquad
G_-=\frac{\mathcal C-\mathcal D}{2}.
\tag{14}
\]
Here \(F_-\) is the negative-flip trace used in the preceding batch, and \(G_+\) uses the conformal-spin \(+\) sector.

On the ordered vector \((F_+,F_-,G_+,G_-)\), the complete matrices are
\[
\boxed{
S=\frac12
\begin{pmatrix}
1&1&1&1\\
1&1&-1&-1\\
1&-1&1&-1\\
1&-1&-1&1
\end{pmatrix},
\qquad
T=\operatorname{diag}(1,1,1,-1).
}
\tag{15}
\]
Thus \(F_-\) is a weight-four meromorphic block for \(\Gamma_0(2)\). It is not a scalar full-level block. Its two cusp expansions are represented by
\[
F_-=\frac{\mathcal A-\mathcal B}{2},
\qquad
F_-|_4S=\frac{\mathcal A-\mathcal C}{2}.
\tag{16}
\]
The second cusp has width two; translating it replaces \(\mathcal C\) by \(\mathcal D\).

The vacuum coefficient of \(\mathcal A\) and \(\mathcal B\) is zero. In the swap block the grade-one coefficient also vanishes, because the would-be \(L_1L_{-1}\) vacuum return is zero. The canonical twisted ground term is instead
\[
\boxed{
\mathcal C(\tau)
=-\frac{3nb}{64}q^{-n/2}+\cdots,
\qquad
\mathcal D(\tau)
=(-1)^n\left(-\frac{3nb}{64}\right)q^{-n/2}+\cdots.
}
\tag{17}
\]
For odd \(n\), \(\mathcal A\) has only integral exponents and cannot cancel this half-integral exponent in (16). The cusp-zero expansion of \(F_-\) therefore contains the unavoidable coefficient
\[
\frac{3nb}{128}\,q^{-n/2}.
\tag{18}
\]
This is an actual cusp coefficient of the specified primary block. An all-cusp integral Fourier lattice for the unscaled state would be a false extra premise.

## The twisted obstruction holds on every grade

Multiplying (9) by \(64\) gives an integral actual operator:
\[
64o_\sigma(R_p)
=-44H^2+2(84n+11)H-3nbI
+8a\sum_{k\ {\rm odd}}P_k-88\sum_{k\ {\rm even}}P_k.
\tag{19}
\]
For odd \(n\),
\[
\boxed{64o_\sigma(R_p)\equiv I\pmod{2R}}
\tag{20}
\]
on every original grade \(S_m\). Its eigenvalues are dyadic units, so every eigenvalue of \(o_\sigma(R_p)|_{V_m}\) has normalized valuation \(-6\) when \(V_m\ne0\).

It follows that no full lattice on any such twisted grade is stable under this unscaled primary. This remains true after excluding the twisted vacuum, including on the canonical \(+\) critical sector. An integral model of an orbifold extension may rescale this nonconformal state; it is not required to contain the original product-order state (1) with integral twisted action.

The critical twisted physical grade \(2n\) corresponds to the underlying grade \(m=n\) and belongs to \(G_+\). Formula (19) gives
\[
64o_\sigma(R_p)|_{V_n}\equiv nI\pmod{4R}.
\]
Hence
\[
\boxed{
16\,\operatorname{CT}G_+
=16\,\operatorname{Tr}_{V_n}o_\sigma(R_p)
\equiv\frac{nD}{4}\pmod R.
}
\tag{21}
\]
This is another actual source for the original residual half-class, not an integrality statement.

For completeness, with \(w_k=a\) for odd \(k\) and \(w_k=-11\) for even \(k\), its exact lower-return formula is
\[
\begin{aligned}
64\,\operatorname{Tr}_{V_n}o_\sigma(R_p)
={}&-n(56n+11)D\\
&+16\sum_{k=1}^nw_kk^2
\sum_{\ell=1}^{\lfloor n/k\rfloor}(nk-\ell)d_{n-\ell k}.
\end{aligned}
\tag{22}
\]
Every original Virasoro return is retained before the congruence (21).

The earlier negative-flip comparison is
\[
\operatorname{CT}F_-\equiv\binom D2\pmod2
\quad(n\text{ odd}).
\tag{23}
\]
Comparing (21) and (23) does not supply an independent parity theorem. The genus-two scalar \(\mathcal T_2\) and its actual source remain separate; none is proved by these modular identities.

## What the canonical constraints fail to distinguish

All four formulas are universal Ward expressions in \(f\). Their modular transformations follow for any integral polynomial \(f=H(j)\) with the specified leading term, without further OPE coefficients.

The relevant coefficient bounds are equally explicit. In the raw normalization, (3) and (5) use integer mode-return coefficients, so \(\mathcal A,\mathcal B\) have integral Fourier coefficients. Moreover
\[
q^{2n}\mathcal A\equiv(\Theta P(q))^2,\qquad
q^{2n}\mathcal B\equiv(\Theta_Q^2P)(q^2)\pmod2.
\]
These are equal for an integer dimension series. Thus \(F_\pm\) have integral coefficients formally. Formula (19) and the actual trace-return identity give
\(64\mathcal C,64\mathcal D\) integral; their canonical eigenspace projections just select the underlying parity grades, so the same bound holds for \(64G_\pm\). These statements do not assert integral twisted action.

Now replace
\[
f\longmapsto\widetilde f=f+2.
\tag{24}
\]
This preserves the monic leading character term, integral coefficients and nonnegative coefficients if the original character has them. The canonical permutation character changes in the eigenspace basis are
\[
\Delta\operatorname{ch}F_+=2f+3,\qquad
\Delta\operatorname{ch}F_-=2f+1,\qquad
\Delta\operatorname{ch}G_+=2,\qquad
\Delta\operatorname{ch}G_-=0.
\tag{25}
\]
Here the notation refers only to the ordinary characters of those sectors. These changes preserve their integrality and coefficient nonnegativity. The same modular representation, cusp widths and canonical exponent classes remain.

The primary-block formulas (3), (5), (10), and (12) also preserve all the transformation identities and the displayed denominator bounds. Yet their selected negative coefficient changes by
\[
\boxed{
\Delta\operatorname{CT}F_-
=n^2
+2n^2\operatorname{CT}(E_4f)
-10n\operatorname{CT}(E_2\partial f).
}
\tag{26}
\]
The last two terms are even integers. Therefore (26) is odd for odd \(n\), precisely flipping the desired parity.

Equation (26) follows directly by substituting (24) into the complete formulas, not by presuming a VOA with character \(f+2\). No vertex products, actual twisted intertwiners, or holomorphic VOA realizing \(\widetilde f\) have been constructed. Even its formal Virasoro Ward traces are not a substitute for such a realization. The conclusion is limited and sharp: the canonical character and primary-block conditions calculated here do not by themselves eliminate the forbidden parity.

## Remaining physical input

The state \(R_p\), its norm (2), the canonical twisted field (7), the cross-sheet OPE (8), and all original physical pairing factors are fixed throughout. The formal comparison (24) changes character data; it is not a modification of those products inside an actual VOA.

A further proof would need an additional actual arithmetic state/module or derived-cap relation. It cannot require integral action of the unscaled \(R_p\) on the canonical twisted sector, since (20) disproves that premise on every nonzero twisted grade. It also cannot cancel the factor \(2\alpha_S\) in the retained holomorphic circle witness or the physical antisymmetric factor two.

The full modular and cusp calculation has therefore reached its boundary. It supplies the actual twisted source (21) for the same half-class and an explicit formal test showing that the canonical permutation primary blocks alone do not force its vanishing. No further formal permutation constraint or VOA counterexample is asserted.
